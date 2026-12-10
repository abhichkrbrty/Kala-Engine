# Reliability and failure recovery

[System design](system-design.md) · [Evaluation](evaluation.md)

Reliability here means explicit behavior around partial work. It does not mean an unmeasured uptime guarantee. The implementation includes durable request identity, lifecycle transitions, shared coordination, capacity leases, and safe error projections, with focused tests and historical qualification records.

## Failure policy

| Failure | Implemented or documented response | What is not guaranteed |
| --- | --- | --- |
| Invalid identity or product access | Reject before protected execution | A UI gate alone does not protect backend routes |
| Redis unavailable in deployed Ruru configuration | Fail closed with a retryable safe error before new expensive work | No silent production fallback to per-process limits |
| Same key, same completed request | Replay stored assistant result | No new provider invocation is needed |
| Same key, different body | Reject conflict | A key cannot be reused to mutate an old request |
| Duplicate while executing | Report in-progress under durable reservation | Not an exactly-once external billing protocol |
| Provider unavailable / overload | Bounded admission and safe failure; policy-dependent failover | No dummy success for production Ruru |
| Invalid structured candidate | Fail validation, keep deterministic source authority | Arbitrary generated prose is not thereby semantically proven |
| Response persistence fails | Do not send terminal success | A displayed partial delta is not durable completion |
| Client disconnects | Abort unfinished assistant generation | No transparent byte-position stream resume |
| Worker/process interruption | Recover/expire shared leases and terminalize stale requests | Ambiguous provider calls are not silently resubmitted |
| Personal Map enrichment unavailable | Explicit empty/unavailable enrichment channel | Mandatory profile, consent and durable state remain required |
| Learner fails after response | Record safe failure, preserve completed response | This is not a guaranteed eventual learning queue |

```mermaid
flowchart TD
    A[Logical request lookup] --> B{Existing state?}
    B -->|Completed and matching| C[Replay persisted response]
    B -->|Payload conflict| D[Reject conflict]
    B -->|Active execution| E[Return in-progress]
    B -->|New| F[Reserve durable request]
    F --> G[Admission and execution]
    G --> H{Validated result and durable write?}
    H -->|Yes| I[Emit completed]
    H -->|No| J[Record failed and emit safe failure]
    G --> K[Disconnect or process interruption]
    K --> L[Abort or stale-request recovery policy]
    L --> M[Release / expire capacity lease]
    L --> N[Explicit new send required for terminal failure]
```

## Backpressure and retries

Product rate limits and per-principal in-flight limits restrict expensive work. Backend capacity profiles, health probes, leases, and circuit state are separate from user-level authorization. Saturation should produce a classified rejection or bounded wait according to policy rather than an unbounded application queue.

A provider retry is safe only when its error contract and request semantics allow it. Non-streaming failover is bounded and configurable; the generic streaming implementation follows a different path. A response already partially sent cannot be replaced casually by an unrelated fallback response. Request idempotency and provider failover solve different problems.

## Recovery and rollback

The inspected deployment process keeps previous immutable application artifacts and requires post-change health and persistence checks. PostgreSQL backups and an isolated restore drill belong to the release procedure; the existence of a backup command is not proof that a current backup can restore. Schema compatibility must be checked before rolling an application image back.

Operational surfaces include liveness, dependency health/readiness, persistence and optional vector smoke checks, execution inspection, and redacted events. Full centralized monitoring and alert routing are deployment work, not established merely by these endpoints. Retention enforcement and disaster-recovery objectives remain outside the verified automatic runtime behavior.

The public example tests concurrent duplicates, restart replay, redacted failure, interrupted generators, and completion-write failure. Its SQLite and offline-provider behavior does not qualify Postgres, Redis, or GPU failure recovery.
