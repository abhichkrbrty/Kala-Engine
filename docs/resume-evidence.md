# Resume and interview evidence

[Repository overview](../README.md) · [Implementation evidence](implementation-status.md)

Recommended project title: **KalRu — Modular AI Orchestration & Application Runtime**.

These bullets describe the privately implemented system documented in this showcase. They do not imply that all source is public or that the later complete beta is deployed.

- Architected and implemented a modular Python/FastAPI AI runtime with product adapters, expert workflows, atomic skills, scoped APIs, and independently managed inference and persistence.
- Integrated a React/Next.js reference application through an authenticated server-side BFF, signed user principals, canonical conversations, and semantic SSE response contracts.
- Engineered PostgreSQL-backed request idempotency, durable message lifecycle, structured persistent context, and Redis coordination to support duplicate suppression, isolation, and failure recovery.
- Developed provider-independent LLM integration and separate vLLM serving infrastructure, with deterministic domain boundaries, capacity controls, privacy-aware observability, and contract/integration evaluation coverage.

Use the [architecture](architecture.md), [Ruru case study](case-studies/ruru.md), [decisions](engineering-decisions.md), [reliability](reliability.md), and [runnable reference](../examples/reference_runtime/README.md) as technical interview entry points.

Discuss the boundary between logical idempotency and external exactly-once execution; deterministic artifacts versus generated language; BFF trust and product ownership; profile revision versus conversation identity; failure after a partial delta; application memory versus model training; and the evidence needed to move from component qualification to a complete release.

Career tenure and employer history are outside this repository's evidence scope. Avoid attaching a user count, uptime, accuracy, latency, throughput, AWS footprint, or production release claim that the implementation audit did not establish.
