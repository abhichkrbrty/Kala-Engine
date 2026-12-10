"""Behavioral tests for the public example, not private-system qualification."""

import json
import tempfile
import threading
import unittest
from pathlib import Path

from examples.reference_runtime.runtime import (
    Facts, OfflineProvider, Principal, Rendered, Request, RequestRejected,
    RetryableInferenceError, Runtime, SkillRegistry, Store, encode_sse,
)


class CountingProvider(OfflineProvider):
    def __init__(self):
        self.calls = 0

    def render(self, facts, preference):
        self.calls += 1
        return super().render(facts, preference)


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.path = Path(self.directory.name) / "test.sqlite3"
        self.store = Store(self.path)
        self.provider = CountingProvider()
        self.runtime = Runtime(self.store, self.provider)
        self.principal = Principal("synthetic-a", frozenset({"support"}))
        self.request = Request("support", "summarize_queue", "key-1", ("open", "closed", "open"))

    def tearDown(self):
        self.store.close()
        self.directory.cleanup()

    def execute(self, request=None, principal=None):
        return list(self.runtime.events(principal or self.principal, request or self.request))

    def test_result_matches_authoritative_facts_and_sse(self):
        events = self.execute()
        self.assertEqual(events[-1]["result"]["facts"], {"open_count": 2, "closed_count": 1})
        self.assertEqual("".join(e["text"] for e in events if e["type"] == "text_delta"),
                         events[-1]["result"]["text"])
        for event in events:
            frame = encode_sse(event)
            self.assertTrue(frame.endswith("\n\n"))
            self.assertEqual(json.loads(frame.split("\ndata: ")[1]), event)

    def test_durable_replay_after_store_recreation_skips_provider(self):
        original = self.execute()[-1]
        self.store.close()
        self.store = Store(self.path)
        self.runtime = Runtime(self.store, self.provider)
        events = self.execute()
        self.assertEqual([e["type"] for e in events], ["started", "completed"])
        self.assertEqual(events[-1], original)
        self.assertEqual(self.provider.calls, 1)

    def test_same_key_different_payload_conflicts(self):
        self.execute()
        changed = Request("support", "summarize_queue", "key-1", ("closed",))
        with self.assertRaisesRegex(RequestRejected, "conflicts"):
            self.execute(changed)
        self.assertEqual(self.provider.calls, 1)

    def test_principal_isolation_for_memory_and_idempotency(self):
        other = Principal("synthetic-b", frozenset({"support"}))
        self.store.set_preference(self.principal, "support", "detailed")
        first = self.execute()[-1]["result"]["text"]
        second = self.execute(principal=other)[-1]["result"]["text"]
        self.assertTrue(first.startswith("Queue summary."))
        self.assertFalse(second.startswith("Queue summary."))
        self.assertEqual(self.provider.calls, 2)

    def test_product_isolation_even_for_the_same_principal_and_key(self):
        from examples.reference_runtime.runtime import queue_facts
        registry = SkillRegistry()
        for product in ("support", "support-two"):
            registry.register(product, "summarize_queue", queue_facts)
        self.runtime = Runtime(self.store, self.provider, registry)
        principal = Principal("synthetic-a", frozenset({"support", "support-two"}))
        self.store.set_preference(principal, "support", "detailed")
        self.execute(principal=principal)
        other_request = Request("support-two", "summarize_queue", "key-1", ("closed",))
        result = self.execute(other_request, principal)[-1]["result"]
        self.assertEqual(result["facts"], {"open_count": 0, "closed_count": 1})
        self.assertFalse(result["text"].startswith("Queue summary."))
        self.assertEqual(self.provider.calls, 2)

    def test_unauthorized_product_is_rejected_before_provider(self):
        with self.assertRaisesRegex(RequestRejected, "access denied"):
            self.execute(principal=Principal("synthetic-a", frozenset()))
        self.assertEqual(self.provider.calls, 0)

    def test_unknown_operation_fails_before_reservation(self):
        with self.assertRaisesRegex(RequestRejected, "Unknown product"):
            self.execute(Request("support", "unknown", "key-1", ("open",)))
        self.assertEqual(self.store.db.execute("SELECT count(*) FROM requests").fetchone()[0], 0)

    def test_input_bounds_are_enforced(self):
        for key, tickets in [("bad\nkey", ("open",)), ("key", ()),
                             ("key", ("unknown",)), ("key", ("open",) * 101)]:
            with self.subTest(key=key, count=len(tickets)), self.assertRaises(RequestRejected):
                self.execute(Request("support", "summarize_queue", key, tickets))

    def test_mismatched_structured_facts_are_never_completed(self):
        class InvalidProvider:
            def render(self, facts, preference):
                return Rendered(Facts(900, 900), "untrusted")
        self.runtime = Runtime(self.store, InvalidProvider())
        events = self.execute()
        self.assertEqual([e["type"] for e in events], ["started", "status", "failed"])
        with self.assertRaisesRegex(RequestRejected, "Terminal"):
            self.execute()

    def test_retry_is_bounded_and_only_for_explicit_safe_failure(self):
        class TransientProvider(CountingProvider):
            def render(self, facts, preference):
                self.calls += 1
                if self.calls == 1:
                    raise RetryableInferenceError("not dispatched")
                return OfflineProvider().render(facts, preference)
        provider = TransientProvider()
        self.runtime = Runtime(self.store, provider)
        self.assertEqual(self.execute()[-1]["type"], "completed")
        self.assertEqual(provider.calls, 2)

    def test_exhausted_retries_return_one_redacted_failure(self):
        class Unavailable:
            calls = 0
            def render(self, facts, preference):
                self.calls += 1
                raise RetryableInferenceError("PRIVATE_PROVIDER_DIAGNOSTIC")
        provider = Unavailable()
        self.runtime = Runtime(self.store, provider, max_attempts=2)
        events = self.execute()
        self.assertEqual(provider.calls, 2)
        self.assertEqual(sum(e["type"] == "failed" for e in events), 1)
        self.assertNotIn("PRIVATE_PROVIDER_DIAGNOSTIC", json.dumps(events))
        self.assertNotIn("completed", [e["type"] for e in events])

    def test_ambiguous_failure_is_not_retried(self):
        class Ambiguous(CountingProvider):
            def render(self, facts, preference):
                self.calls += 1
                raise TimeoutError("outcome unknown")
        provider = Ambiguous()
        self.runtime = Runtime(self.store, provider)
        self.assertEqual(self.execute()[-1]["type"], "failed")
        self.assertEqual(provider.calls, 1)

    def test_disconnect_aborts_and_does_not_generate(self):
        stream = self.runtime.events(self.principal, self.request)
        self.assertEqual(next(stream)["type"], "started")
        stream.close()
        self.assertEqual(self.provider.calls, 0)
        with self.assertRaisesRegex(RequestRejected, "Terminal"):
            self.execute()

    def test_disconnect_after_delta_does_not_leave_a_completed_request(self):
        stream = self.runtime.events(self.principal, self.request)
        while next(stream)["type"] != "text_delta":
            pass
        stream.close()
        with self.assertRaisesRegex(RequestRejected, "Terminal"):
            self.execute()
        self.assertEqual(self.provider.calls, 1)

    def test_reservation_failure_is_redacted_before_stream_start(self):
        def unavailable(*args):
            raise OSError("PRIVATE_DATABASE_DIAGNOSTIC")
        self.store.reserve = unavailable
        with self.assertRaisesRegex(RuntimeError, "^Request persistence unavailable$"):
            self.execute()
        self.assertEqual(self.provider.calls, 0)

    def test_completion_persistence_failure_never_emits_completed(self):
        finish = self.store.finish
        def fail_completion(principal, request, status, result=None):
            if status == "completed":
                raise OSError("PRIVATE_DATABASE_DIAGNOSTIC")
            return finish(principal, request, status, result)
        self.store.finish = fail_completion
        events = self.execute()
        self.assertEqual(events[-1]["type"], "failed")
        self.assertNotIn("completed", [e["type"] for e in events])
        self.assertNotIn("PRIVATE_DATABASE_DIAGNOSTIC", json.dumps(events))

    def test_two_workers_cannot_dispatch_the_same_logical_request(self):
        # Separate SQLite connections and an actual overlap, not sequential replay.
        entered, release = threading.Event(), threading.Event()
        errors, worker_events = [], []
        class Blocking(CountingProvider):
            def render(self, facts, preference):
                entered.set()
                if not release.wait(5):
                    raise RuntimeError("test barrier timed out")
                return super().render(facts, preference)
        provider = Blocking()
        def worker():
            store = Store(self.path)
            try:
                worker_events.extend(Runtime(store, provider).events(self.principal, self.request))
            except Exception as exc:
                errors.append(exc)
            finally:
                store.close()
        thread = threading.Thread(target=worker)
        thread.start()
        try:
            self.assertTrue(entered.wait(5))
            with self.assertRaisesRegex(RequestRejected, "in progress"):
                self.execute()
        finally:
            release.set()
            thread.join(5)
        self.assertFalse(thread.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(worker_events[-1]["type"], "completed")
        self.assertEqual(provider.calls, 1)
        self.assertEqual(self.provider.calls, 0)

    def test_route_registration_rejects_duplicates(self):
        registry = SkillRegistry()
        registry.register("support", "count", lambda r: Facts(0, 0))
        with self.assertRaisesRegex(ValueError, "already registered"):
            registry.register("support", "count", lambda r: Facts(1, 1))


if __name__ == "__main__":
    unittest.main()
