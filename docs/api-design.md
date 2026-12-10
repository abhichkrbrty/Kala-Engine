# API design and trust boundaries

[Request lifecycle](request-lifecycle.md) · [Security](security.md)

KalRu exposes a FastAPI platform API and specialized Ruru product routes. The browser communicates with a same-origin Next.js BFF; it does not receive the backend URL, product API credential, principal signing secret, or inference configuration.

```mermaid
flowchart LR
    A[React browser] -->|Same-origin session request| B[Next.js BFF]
    C[Native client: local qualification] -->|Opaque mobile credential| B
    B --> D[Resolve trusted identity and access policy]
    D -->|Server credentials and signed principal| E[KalRu product API]
    E --> F[Profile / conversation / map / explanation services]
    F --> G[PostgreSQL product repositories]
    F --> H[Domain package and inference]
    E --> I[Redacted JSON or semantic SSE]
    I --> B
    B --> A
    B --> C
```

## Representative contract surfaces

These are implementation-derived route shapes, not a hosted public API invitation.

| Surface | Examples | Ownership |
| --- | --- | --- |
| Generic execution | `POST /v1/orchestrate`, `POST /v1/products/{adapter_name}` | Product-scoped API callers |
| Platform state | Memory, knowledge, learning, session and usage routes | Scoped product or admin dependencies |
| Control plane | Execution inspection, extensions, evaluation, configuration, persistence | Admin/internal access, route-dependent |
| Ruru product | `/api/ruru/profile`, `/api/ruru/conversations/{mode}`, `/api/ruru/map`, `/api/ruru/explanations/{messageId}` | Trusted BFF principal |
| Product send | `POST /api/ruru/conversations/{mode}/messages` | Server-resolved conversation, text body |

The platform OpenAPI document marks intended audience as public, product, admin, or internal. Route dependencies and scope checks perform enforcement; documentation tags alone are not access control. No complete private OpenAPI export is published here because it includes internal surfaces outside this showcase's scope.

## Narrow message contract

```json
{"text": "Synthetic example request"}
```

A stable opaque `Idempotency-Key` accompanies one logical send. The server resolves principal and canonical conversation, fingerprints the request, and records lifecycle state. Same-key/same-payload completion replays stored output; different payload conflicts. There is no client-controlled provider, model, principal, arbitrary conversation UUID, or reasoning payload in this product body.

Semantic SSE returns `started`, `status`, `text_delta`, `completed`, and `failed`. Private JSON/SSE responses use no-store/no-cache policies in the BFF. Terminal completion means the assistant message has been persisted. Partial deltas alone do not establish durable success.

## Authentication versions

Committed beta web code includes Auth.js identity and guest/invite continuity. The current local web work adds fail-closed owner authorization and separately revocable mobile sessions. Core guest-transfer support remains implemented even though its current local BFF entry point is disabled. These are different snapshots, not one simultaneously deployed policy.

The server principal signature uses HMAC with constant-time comparison. It binds principal type and identifier, but it is not a freshness token bound to every body or timestamp. TLS, secret handling, trusted ingress, and logical request idempotency remain necessary. Public example code receives a fixture `Principal` directly and does not implement HTTP authentication.

## Contract evolution

Keep canonical identifiers server-owned. Add fields through explicit projections and validate extra input at product boundaries. Preserve semantic event meanings when changing renderers. Test both pre-stream HTTP rejection and post-start terminal failure. Version or explicitly qualify changes to context/methodology identity so cached artifacts are not reused under incompatible assumptions.
