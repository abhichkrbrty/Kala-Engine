"""Run synthetic data without credentials, network access or private packages."""

import argparse
import tempfile
from pathlib import Path

from .runtime import OfflineProvider, Principal, Request, Runtime, Store, encode_sse


def demonstrate(path: Path) -> None:
    store = Store(path)
    try:
        # Fixture identity only. A real HTTP adapter must authenticate first.
        principal = Principal("synthetic-reviewer", frozenset({"support"}))
        store.set_preference(principal, "support", "brief")
        runtime = Runtime(store, OfflineProvider())
        request = Request("support", "summarize_queue", "demo-001", ("open", "closed", "open"))
        for label in ("First execution", "Same-key replay"):
            print(f"# {label}")
            for event in runtime.events(principal, request):
                print(encode_sse(event), end="")
    finally:
        store.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, help="Optional SQLite file for durable synthetic state")
    args = parser.parse_args()
    if args.db is not None:
        demonstrate(args.db)
    else:
        with tempfile.TemporaryDirectory(prefix="kalru-reference-") as directory:
            demonstrate(Path(directory) / "reference.sqlite3")
