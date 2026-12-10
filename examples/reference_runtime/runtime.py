"""Offline demonstration of scoped routing, validated facts and durable replay.

This module is new public example code. It is not the KalRu production runtime.
The caller supplies a trusted principal; there is deliberately no HTTP server.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, Iterator, Protocol


class RequestRejected(ValueError):
    """A safe error that may be shown to this example's caller."""


class RetryableInferenceError(RuntimeError):
    """Provider asserts the attempt failed before any external side effect.

    Ambiguous timeouts must NOT be translated to this exception automatically.
    """


@dataclass(frozen=True)
class Principal:
    subject: str
    products: frozenset[str]

    def authorize(self, product: str) -> None:
        if not self.subject or len(self.subject) > 128 or product not in self.products:
            raise RequestRejected("Product access denied")


@dataclass(frozen=True)
class Request:
    product: str
    operation: str
    key: str
    tickets: tuple[str, ...]

    def validate(self) -> None:
        if not isinstance(self.key, str) or not 1 <= len(self.key) <= 128:
            raise RequestRejected("Invalid request key")
        if not self.key.isascii() or not all(c.isalnum() or c in "-_" for c in self.key):
            raise RequestRejected("Invalid request key")
        if not isinstance(self.tickets, tuple) or not 1 <= len(self.tickets) <= 100:
            raise RequestRejected("Expected 1 to 100 synthetic tickets")
        if any(s not in ("open", "closed") for s in self.tickets):
            raise RequestRejected("Unknown ticket state")

    def fingerprint(self) -> str:
        payload = {"operation": self.operation, "tickets": self.tickets}
        return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


@dataclass(frozen=True)
class Facts:
    open_count: int
    closed_count: int


@dataclass(frozen=True)
class Rendered:
    facts: Facts
    text: str


class InferenceProvider(Protocol):
    def render(self, facts: Facts, preference: str) -> Rendered: ...


class OfflineProvider:
    """Deterministic substitute, not a language model or provider benchmark."""

    def render(self, facts: Facts, preference: str) -> Rendered:
        prefix = "Queue summary. " if preference == "detailed" else ""
        return Rendered(facts, f"{prefix}Open: {facts.open_count}. Closed: {facts.closed_count}.")


class SkillRegistry:
    def __init__(self) -> None:
        self._routes: dict[tuple[str, str], Callable[[Request], Facts]] = {}

    def register(self, product: str, operation: str, skill: Callable[[Request], Facts]) -> None:
        route = (product, operation)
        if route in self._routes:
            raise ValueError("Route already registered")
        self._routes[route] = skill

    def resolve(self, request: Request) -> Callable[[Request], Facts]:
        try:
            return self._routes[(request.product, request.operation)]
        except KeyError:
            raise RequestRejected("Unknown product operation") from None


def queue_facts(request: Request) -> Facts:
    return Facts(request.tickets.count("open"), request.tickets.count("closed"))


def default_registry() -> SkillRegistry:
    registry = SkillRegistry()
    registry.register("support", "summarize_queue", queue_facts)
    return registry


class Store:
    """SQLite substitutes for the private system's Postgres repositories.

    A short write transaction reserves each logical key. Provider execution
    happens outside that transaction, so a duplicate can observe in-progress.
    There is no automatic crash recovery: interrupted reservations stay pending
    until an operator resolves them. Never delete a reservation to retry blindly.
    """

    def __init__(self, path: str | Path) -> None:
        self.db = sqlite3.connect(str(path), timeout=5, isolation_level=None)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS requests (
                product TEXT, subject TEXT, request_key TEXT, fingerprint TEXT NOT NULL,
                status TEXT NOT NULL CHECK(status IN ('pending','completed','failed','aborted')),
                result TEXT, PRIMARY KEY(product, subject, request_key)
            );
            CREATE TABLE IF NOT EXISTS preferences (
                product TEXT, subject TEXT, value TEXT NOT NULL,
                PRIMARY KEY(product, subject)
            );
        """)

    def close(self) -> None:
        self.db.close()

    def set_preference(self, principal: Principal, product: str, value: str) -> None:
        principal.authorize(product)
        if value not in {"brief", "detailed"}:
            raise RequestRejected("Unknown preference")
        self.db.execute(
            "INSERT INTO preferences VALUES (?, ?, ?) "
            "ON CONFLICT(product,subject) DO UPDATE SET value=excluded.value",
            (product, principal.subject, value),
        )

    def preference(self, principal: Principal, product: str) -> str:
        principal.authorize(product)
        row = self.db.execute(
            "SELECT value FROM preferences WHERE product=? AND subject=?",
            (product, principal.subject),
        ).fetchone()
        return row[0] if row else "brief"

    def reserve(self, principal: Principal, request: Request) -> dict | None:
        principal.authorize(request.product)
        request.validate()
        scope = (request.product, principal.subject, request.key)
        self.db.execute("BEGIN IMMEDIATE")
        try:
            row = self.db.execute(
                "SELECT fingerprint,status,result FROM requests "
                "WHERE product=? AND subject=? AND request_key=?", scope,
            ).fetchone()
            if row is None:
                self.db.execute(
                    "INSERT INTO requests VALUES (?, ?, ?, ?, 'pending', NULL)",
                    (*scope, request.fingerprint()),
                )
                result = None
            elif row[0] != request.fingerprint():
                raise RequestRejected("Request key conflicts with existing payload")
            elif row[1] == "completed":
                result = json.loads(row[2])
            elif row[1] == "pending":
                raise RequestRejected("Request in progress")
            else:
                raise RequestRejected("Terminal request; an explicit new send needs a new key")
            self.db.commit()
            return result
        except Exception:
            self.db.rollback()
            raise

    def finish(self, principal: Principal, request: Request, status: str, result: dict | None = None) -> None:
        principal.authorize(request.product)
        if status not in {"completed", "failed", "aborted"}:
            raise ValueError("Invalid terminal status")
        cursor = self.db.execute(
            "UPDATE requests SET status=?,result=? WHERE product=? AND subject=? "
            "AND request_key=? AND status='pending'",
            (status, json.dumps(result) if result is not None else None,
             request.product, principal.subject, request.key),
        )
        if cursor.rowcount != 1:
            raise RuntimeError("Request transition rejected")


class Runtime:
    def __init__(self, store: Store, provider: InferenceProvider,
                 registry: SkillRegistry | None = None, max_attempts: int = 2) -> None:
        if type(max_attempts) is not int or not 1 <= max_attempts <= 3:
            raise ValueError("Expected 1 to 3 inference attempts")
        self.store = store
        self.provider = provider
        self.registry = registry if registry is not None else default_registry()
        self.max_attempts = max_attempts

    def events(self, principal: Principal, request: Request) -> Iterator[dict]:
        principal.authorize(request.product)
        request.validate()
        skill = self.registry.resolve(request)
        try:
            replay = self.store.reserve(principal, request)
        except RequestRejected:
            raise
        except Exception:
            raise RuntimeError("Request persistence unavailable") from None
        if replay is not None:
            yield {"type": "started", "replay": True}
            yield {"type": "completed", "result": replay}
            return
        terminal = False
        try:
            yield {"type": "started", "replay": False}
            facts = skill(request)
            preference = self.store.preference(principal, request.product)
            for attempt in range(self.max_attempts):
                yield {"type": "status", "status": "rendering", "attempt": attempt + 1}
                try:
                    rendered = self.provider.render(facts, preference)
                    break
                except RetryableInferenceError:
                    if attempt + 1 == self.max_attempts:
                        raise
            if (not isinstance(rendered, Rendered) or rendered.facts != facts
                    or not isinstance(rendered.text, str) or not rendered.text.strip()
                    or len(rendered.text) > 2000):
                raise ValueError("Invalid structured rendering")
            result = {"facts": asdict(facts), "text": rendered.text}
            yield {"type": "text_delta", "text": rendered.text}
            self.store.finish(principal, request, "completed", result)
            terminal = True
            yield {"type": "completed", "result": result}
        except GeneratorExit:
            raise
        except Exception:
            # No raw provider, database, prompt or identity details cross this boundary.
            try:
                self.store.finish(principal, request, "failed")
            except Exception:
                raise RuntimeError("Request persistence unavailable") from None
            terminal = True
            yield {"type": "failed", "error": "execution_failed"}
        finally:
            if not terminal:
                try:
                    self.store.finish(principal, request, "aborted")
                except Exception:
                    raise RuntimeError("Request persistence unavailable") from None


def encode_sse(event: dict) -> str:
    kind = event["type"]
    if kind not in {"started", "status", "text_delta", "completed", "failed"}:
        raise ValueError("Unknown event type")
    return f"event: {kind}\ndata: {json.dumps(event, ensure_ascii=True)}\n\n"
