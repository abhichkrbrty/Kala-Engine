# KalRu

**Modular AI orchestration and application runtime**

[![Public repository validation](https://github.com/abhichkrbrty/Kala-Engine/actions/workflows/validate.yml/badge.svg)](https://github.com/abhichkrbrty/Kala-Engine/actions/workflows/validate.yml)

KalRu coordinates application requests, deterministic domain intelligence, persistent context, and model inference through explicit software boundaries. It addresses a practical engineering problem: a useful AI product needs reliable identity, state, execution, and recovery around the model call.

[Architecture](docs/architecture.md) · [Ruru case study](docs/case-studies/ruru.md) · [Implementation evidence](docs/implementation-status.md) · [Run the reference demo](examples/reference_runtime/README.md)

> **Public engineering showcase.** The application and platform implementations are privately maintained. This repository contains source-verified architecture documentation and an independently written, executable reference example. It does not distribute the proprietary platform. Audit snapshot: **9 December 2026**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture/system-dark.svg">
  <img alt="KalRu architecture: Ruru browser and trusted BFF connect to product APIs; orchestration coordinates experts, skills, context, and independently hosted inference" src="assets/architecture/system-light.svg">
</picture>

The diagram distinguishes the generic adapter/expert path from the specialized Ruru product service. Domain calculations run in a Python package; GPU inference runs behind an HTTP boundary. These are different integration mechanisms. [Diagram source and reading guide](assets/diagrams/README.md).

## Engineering capabilities

| Capability | Verified implementation | Read more |
| --- | --- | --- |
| Composable execution | Product adapter registry, expert registry, atomic skills, sequential workflows, and separate side-effect traces | [Orchestration](docs/orchestration.md) |
| API and identity boundaries | FastAPI contracts, product-scoped keys, admin separation; Auth.js BFF identity translated to signed server-to-server principals | [API design](docs/api-design.md) |
| Durable application state | PostgreSQL repositories for profiles, canonical conversations, message lifecycle, artifacts, and idempotent logical requests | [System design](docs/system-design.md) |
| Context and learning | Scoped memory/knowledge interfaces and Ruru structured context with provenance, correction, and bounded learner proposals | [Memory and context](docs/memory-and-context.md) |
| Independent inference | Provider contracts, OpenAI-compatible transport, model/capacity policy, and a separate vLLM serving image | [Inference](docs/inference.md) |
| Reliability | Durable duplicate suppression, Redis coordination, bounded admission, failure states, and restart/recovery test coverage | [Reliability](docs/reliability.md) |
| Inspection and evaluation | Execution envelopes, workflow timing, safe operational events, health checks, contract/regression tests, and recorded qualification | [Evaluation](docs/evaluation.md) |

**Status matters.** Source and tests support these mechanisms; they do not establish continuous production availability or unbounded scale. Historical deployment and live-inference qualification records exist. The later closed-beta deployment checklist still has open provisioning and dependency-clearance gates. Optional adapters, Qdrant, and mobile work have narrower evidence than the Ruru backend. [Full status ledger](docs/implementation-status.md).

## Follow one request

1. The browser sends text to a same-origin Ruru Next.js route; the server resolves an authenticated identity.
2. The BFF signs a principal assertion and calls KalRu using server-only credentials. KalRu validates the assertion and product request.
3. The product service resolves the canonical conversation, checks profile/consent readiness, and reserves an idempotency key. PostgreSQL owns the durable reservation; Redis supplies rate limits and coordination.
4. It loads deterministic artifacts, bounded completed history, and eligible persistent context. A private domain package supplies structured intelligence; the model does not calculate authoritative facts.
5. The renderer calls the independent inference boundary and validates its structured result. General platform requests can instead route through adapters, experts, skills, and reasoning context assembly.
6. KalRu persists the assistant response before sending the terminal SSE `completed` event. A completed retry replays stored output; failures and disconnects have explicit lifecycle states.

The qualified Ruru renderer can emit **one validated text delta** after generation. Semantic SSE is implemented; token-level streaming and stream resumption are not implied. [Execution sequence and failure semantics](docs/request-lifecycle.md).

## Ruru: an end-to-end reference application

Ruru demonstrates the platform in a conversational product: React/Next.js UI, an authenticated BFF, Python product services, deterministic domain artifacts, persistent user context, model-generated language, history, and explanation projections. Its engineering value is the integration of those boundaries and their failure behavior.

The web application extends the **Vercel AI Chatbot template**; template UI and authentication foundations are not presented as original framework work. Ruru-specific product contracts and integration form the case study. The newer native client is documented separately with its stub-qualification limits. [Read the case study](docs/case-studies/ruru.md).

## Run a public demonstration

Python **3.11+**, standard library only. No API key, model download, database server, or private package is required.

```sh
python3 -m examples.reference_runtime.run
python3 -m unittest discover -s tests -v
python3 tools/check_repository.py
```

The synthetic support-queue example demonstrates scoped routing, skill registration, deterministic facts, a replaceable inference protocol, SQLite persistence, safe errors, semantic SSE encoding, and same-key replay. Tests cover concurrent duplicate requests, restart durability, isolation, bounded retry, disconnection, and persistence failure.

This is **new public reference code**, not extracted production code, an LLM benchmark, or a runnable Ruru deployment. [Design, expected output, and limits](examples/reference_runtime/README.md).

## Verified technology stack

| Layer | Technologies | Role |
| --- | --- | --- |
| Application | React, Next.js, TypeScript, Tailwind CSS, Auth.js | Product UI, BFF routing, session identity |
| Web persistence and tests | Drizzle ORM, PostgreSQL, Playwright | Account/schema integration and browser contracts |
| Runtime | Python, FastAPI, Pydantic, Uvicorn, httpx | Typed APIs, request execution, provider transport |
| Persistence and coordination | PostgreSQL, SQLAlchemy, asyncpg, Redis | Durable state, repositories, distributed rate limits |
| Optional retrieval | Qdrant client and vector interfaces | Configurable semantic memory/knowledge retrieval; deployment not established |
| Model serving | vLLM, Qwen3, OpenAI-compatible HTTP | Independently packaged and historically qualified GPU inference |
| Delivery | Docker/Compose, GitHub Actions, GHCR; DigitalOcean and RunPod records | Build/release boundaries and recorded deployment/qualification paths |

The stack is verified from manifests and code. A dependency's presence does not establish that every template feature or deployment option is operational. [Deployment evidence](docs/deployment.md).

## Decisions worth reviewing

- **Deterministic facts precede generated language:** facts and provenance remain inspectable when model output changes.
- **Orchestration, state, and serving evolve independently:** product workflows do not require GPU infrastructure code, and durable state survives runtime replacement.
- **Logical request identity survives retries:** a network retry must not silently create another expensive generation.
- **Context has explicit authority:** user statements, inferred memory, deterministic sources, and generated prose have different roles.
- **Failure is a product state:** an unavailable provider or invalid rendering must not masquerade as success.

[Tradeoffs and alternatives](docs/engineering-decisions.md).

## Explore the repository

| For a 5-minute review | For a 15–30-minute technical review |
| --- | --- |
| [Implementation status](docs/implementation-status.md) | [System design and invariants](docs/system-design.md) |
| [Architecture](docs/architecture.md) | [Orchestration and workflow contracts](docs/orchestration.md) |
| [Ruru case study](docs/case-studies/ruru.md) | [Request lifecycle](docs/request-lifecycle.md) and [API design](docs/api-design.md) |
| [Runnable reference](examples/reference_runtime/README.md) | [Inference](docs/inference.md) and [memory/context](docs/memory-and-context.md) |
| [Engineering decisions](docs/engineering-decisions.md) | [Reliability](docs/reliability.md), [evaluation](docs/evaluation.md), [security](docs/security.md), [deployment](docs/deployment.md) |

[Contribution guidance](CONTRIBUTING.md) · [Security reporting](SECURITY.md) · [Public-content license scope](LICENSE) · [Audit and validation record](docs/publication-audit.md)

## Author

**Abhi Chakraborty — Software Engineering, AI Systems and Data Engineering.**

This portfolio emphasizes hands-on architecture, backend and full-stack implementation, AI integration, testing, and operational decision-making. Repository evidence supports the project claims above; career tenure is established by the accompanying resume.
