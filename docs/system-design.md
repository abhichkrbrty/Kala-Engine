# System design: state, authority, and consistency

[Architecture](architecture.md) · [Request lifecycle](request-lifecycle.md)

The hard boundary in a conversational system is often the transition between an unreliable external call and durable user-visible state. KalRu's Ruru implementation makes this explicit with repositories, ownership constraints, request records, message transitions, and source references.

## Durable entities and invariants

| Entity | Identity / invariant | Why it matters |
| --- | --- | --- |
| Profile and revision | Owned by trusted principal; revision tracks preparation/artifacts | New context does not rewrite previous conversation messages |
| Conversation | One canonical row per principal type, principal ID, and mode | Browser retries and device changes do not create arbitrary parallel histories |
| Message | Server-owned opaque ID; explicit lifecycle state | Failed generations are distinguishable from completed answers |
| Logical request | Principal + conversation/mode + opaque key; payload fingerprint | Same-key replay can be separated from a conflicting new payload |
| Source bundle | Internal reference associated with generated response | Explanation can trace selected sources without returning the raw graph |
| Personal Map item | Structured value, provenance, status and correction history | User statements and candidate inferences have different authority |
| Learner run | Owned source message and run state | Reprocessing a completed message can be suppressed and inspected |
| Capacity lease | Shared backend state, expiry and heartbeat | Worker interruption must not reserve inference capacity forever |

The inspected PostgreSQL schema and repository tests support these constraints. The general state store is namespaced key/value JSON storage; specialized Ruru tables provide stronger domain-specific constraints. Do not assume a generic JSON store automatically provides those product invariants.

## Consistency choices

PostgreSQL uniqueness and transactions establish a durable logical request owner. Redis cannot replace that authority because counter/lock state is ephemeral. Provider execution occurs across a separate network boundary, outside a single database transaction.

Consequently, logical idempotency does not create mathematically exactly-once model execution or exactly-once billing. A process can fail after dispatch but before recording completion. Stale requests are terminalized according to policy rather than silently issuing another potentially billable call. A new explicit send uses a new key.

A completed assistant response is stored before `completed` is sent. Partial text deltas are provisional. If persistence fails after a delta, the client must not infer durable success. History returns completed product projections and excludes failed/aborted assistant records.

## State independence

Runtime replacement should preserve product state when PostgreSQL is selected. In-memory backends support local tests and non-durable operation only. The inspected production validation requires durable Ruru repositories and Redis coordination; it fails closed instead of silently swapping production state into memory.

General session context is separate from canonical Ruru conversations. A profile revision changes future generation context without changing the conversation's identity. Inference configuration is server-owned; it is not a browser-supplied field in the product message contract.

## Limits and pressure points

General memory and knowledge text searches currently list/filter records; those paths should not be mistaken for indexed large-scale search. Vector retrieval is optional and separately configured. High-volume usage/execution records need an operator retention policy. Some job and maintenance interfaces are explicit run operations, not evidence of a continuously scheduled distributed worker fleet.

No new capacity or latency numbers are claimed here. Scale decisions should use measured end-to-end behavior under target workloads, including database contention, provider admission, connection duration, and recovery after process loss. [Evaluation](evaluation.md) describes what counts as such evidence.
