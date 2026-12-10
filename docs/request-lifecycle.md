# Request execution and response lifecycle

[API design](api-design.md) · [Reliability](reliability.md)

This sequence describes the canonical Ruru product path verified in the backend and web BFF. Identity policy varies between committed beta work and current owner-only local web changes; [the status ledger](implementation-status.md) records that distinction.

```mermaid
sequenceDiagram
    autonumber
    participant U as Browser
    participant B as Trusted Next.js BFF
    participant K as KalRu product API
    participant P as PostgreSQL
    participant R as Redis
    participant D as Deterministic package
    participant I as Renderer / inference
    U->>B: Text and stable logical request key
    B->>B: Validate session and access policy
    B->>K: Server-authenticated signed principal
    K->>K: Validate identity, input, consent and profile
    K->>P: Resolve canonical conversation and request
    alt Completed matching request
        P-->>K: Stored assistant result
        K-->>B: SSE started, completed
    else New logical request
        K->>R: Rate limit and coordination checks
        K->>P: Durable reservation and message records
        K->>P: Load bounded history, artifacts and context
        K->>D: Reuse or prepare deterministic sources
        D-->>K: Validated source artifacts
        K-->>B: SSE started, status
        K->>I: Bounded render input and capacity policy
        I-->>K: Structured candidate
        K->>K: Validate product-safe result
        K-->>B: SSE text_delta
        K->>P: Store source link and complete response
        K-->>B: SSE completed
        K->>P: Best-effort bounded learning updates
    end
    B-->>U: Proxy semantic events without buffering
```

This is a conceptual boundary sequence, not a line-by-line statement order: the service may short-circuit replay, clarification, or readiness before expensive execution. The durable request/message reservation occurs before `started`; no renderer call is required for an idempotent replay.

## Before the stream

The product contract accepts text and an opaque idempotency header, not a client-selected principal, model, provider, or conversation UUID. Invalid identity, mode, input, consent, or profile readiness returns an ordinary HTTP error. A conflicting payload under an existing key is rejected. An in-progress request is not silently executed twice.

The BFF owns upstream credentials. A signed principal asserts the server-resolved identity; it is not a token that the browser can construct. The actual current web owner gate is stricter than the older guest/invite design and remains local work.

## After the stream opens

The semantic event vocabulary is `started`, `status`, `text_delta`, `completed`, and `failed`. `started` identifies an existing assistant generation. Status is application progress, not model chain-of-thought. The qualified strict renderer returns a validated candidate as a whole and can emit one text delta. The interface permits future renderers to supply safe chunks; it does not fabricate token streaming by splitting a completed answer.

A successful assistant transition and internal source link precede terminal completion. Failures after `started` produce a safe `failed` event and no `completed`. A disconnected unfinished stream is aborted; there is no `Last-Event-ID` or stream-resume contract. A client can reload canonical completed history and preserve logical send identity for explicit recovery.

## Durable lifecycle

```text
user message:      accepted → completed
assistant message: streaming → completed | failed | aborted
logical request:   accepted → executing → completed | failed | aborted
```

Stale accepted and executing records have separate recovery policies. They do not authorize ambiguous automatic provider retries. The learner runs after successful response completion and cannot retroactively invalidate a completed answer if a memory proposal fails.
