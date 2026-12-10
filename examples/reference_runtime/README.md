# Public reference runtime

[Repository overview](../../README.md) · [Runtime source](runtime.py) · [Behavioral tests](../../tests/test_reference_runtime.py)

This example was independently written for the public portfolio. It illustrates selected KalRu architectural principles with a synthetic support queue. It is **not the private runtime, a production extraction, or Ruru's domain implementation**.

## Run it

Use Python 3.11 or newer from the repository root. The standard library is sufficient; there are no dependencies to install.

```sh
python3 -m examples.reference_runtime.run
python3 -m unittest discover -s tests -v
```

The default command creates and removes a temporary SQLite database. To inspect replay across separate invocations, use a disposable synthetic database:

```sh
python3 -m examples.reference_runtime.run --db /tmp/kalru-reference.sqlite3
python3 -m examples.reference_runtime.run --db /tmp/kalru-reference.sqlite3
```

The first logical execution emits started/status/text/completed frames. The result is:

```json
{"facts": {"open_count": 2, "closed_count": 1}, "text": "Open: 2. Closed: 1."}
```

The immediate same-key replay emits only `started` with `replay: true` and `completed` containing the stored result. A second process using the same database also replays. No API credentials, `.env`, database server, model download, network call, or paid resource is used.

## Architecture illustrated

```text
trusted fixture principal → scoped route registry → deterministic count skill
                         → scoped context → provider protocol → result validation
                         → durable completion → semantic SSE frames
```

- `Principal` is supplied by a trusted fixture. Authorization is checked before dispatch. Real applications must authenticate before constructing it.
- `SkillRegistry` registers explicit product/operation routes and rejects duplicate registrations and unknown operations.
- `Facts` remains authoritative. `InferenceProvider` is replaceable; `OfflineProvider` supplies deterministic text and is not an LLM.
- `Store` scopes preferences and requests by product and principal. A short SQLite transaction reserves the logical key before execution. Provider work occurs outside the transaction.
- A payload fingerprint detects conflicting same-key requests. Completed results replay without rendering again; pending and terminal-failed requests are not silently retried.
- Only explicitly safe `RetryableInferenceError` failures are retried, under a small attempt bound. Ambiguous timeouts are terminal failures.
- A complete validated delta can be emitted before persistence, but terminal success follows persistence. A write failure after a delta never becomes `completed`.
- Closing an active generator records `aborted`. Raw provider/database diagnostics do not enter public events.

## Deliberate limits

This is a CLI emitting SSE-encoded frames, not an HTTP service. It has no BFF, credentials, TLS, Redis, Qdrant, Postgres, GPU, real model, background learner, capacity controller, distributed workflow worker, or production monitoring integration. SQLite tests do not qualify those private-system dependencies.

A process crash can leave a reservation pending. There is no automatic stale-reservation recovery or lease expiry in this example; operator resolution is required. Do not delete request records and blindly rerun an ambiguously dispatched external operation. There is no exactly-once provider guarantee or stream-resume protocol.

Structural validation compares returned counts with authoritative counts; it cannot prove arbitrary generated prose is truthful. The offline provider keeps the example reproducible. A real provider adapter must define timeouts, output validation, error classification, privacy, cancellation, and safe retry semantics.

The tests exercise concurrency with separate SQLite connections and an overlapping provider call, plus restart replay, isolation, conflicts, retries, disconnects, invalid structured results, SSE encoding, and completion-write failure. All data and identities are synthetic.
