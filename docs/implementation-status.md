# Implementation status and evidence ledger

[Repository overview](../README.md) · [Architecture](architecture.md)

Audit date: **9 December 2026**. Source code, tests, Git history, release configuration, and qualification records were inspected read-only. This page is a bounded engineering assessment, not a new certification of the private system.

## How to read evidence

- **Implemented:** concrete source behavior was inspected.
- **Test-covered:** relevant test definitions were inspected. Presence is not proof that a current suite passed.
- **Recorded qualification:** private engineering records describe an execution or deployment. Those results were not rerun against live services during this reconstruction.
- **Gated / extension:** requires provisioning, approval, further qualification, or additional implementation.
- **Public reference:** independently written example code in this repository; validated separately.

The private implementation was not copied, imported, modified, pushed, or relicensed. Source selectors below are audit references, not public links or distributable source. Private source access is not required to run the public example.

## Canonical repository map

| Evidence ID | Repository role | Inspected revision | Interpretation |
| --- | --- | --- | --- |
| C | `kalru-core` — Python runtime and Ruru product services | `bdb3dd1` | Current platform; August 2026 closed-beta preparation |
| W | `ruru-web` — Next.js UI and trusted BFF | `626dfa2` + working-tree changes | Committed beta foundation; later owner/mobile hardening is local work |
| D | `ruru-astro` — deterministic domain package | `420f20e` | Current calculation/artifact implementation; restricted source |
| I | `ruru-inference` — model-serving infrastructure | `9ec148f` | vLLM image, model pinning and qualification tooling |
| M | `ruru-mobile` — native reference client | `4bfdd21` | Later client work; local/stub and owner-device qualification limits |
| H | historical `Ruru` research repository | `9586a3e` | Earlier research lineage, not the current conversational application |

The older public research repository and broader RuruSystems folders were used for orientation. Historical cross-product diagrams are not evidence that all products are integrated or deployed. C also has local notes that are outside its committed revision; they are treated as historical records, not released code.

## Capability matrix

| Capability | Source and test evidence | Finding and limits |
| --- | --- | --- |
| Product dispatch | C `app/orchestrator/engine.py`, `app/adapters/registry.py`; `test_orchestrator_engine.py` | Implemented registry dispatch and unknown-product rejection; not autonomous multi-agent planning |
| Expert / atomic skill composition | C `app/experts/workflow.py`, expert/skill registries; `test_expert_workflow.py` | Ordered step execution, input mapping, success/partial/error traces and side effects; not a distributed DAG scheduler |
| Product adapters | C adapter bootstrap and product APIs; developer-platform tests | Multiple adapters exist; independent end-to-end qualification of every product is not established |
| Reasoning | C `app/reasoning/engine.py`, context providers; `test_reasoning_engine.py` | Strategy-driven context/prompt preparation and inference delegation; strategy names do not prove reasoning quality |
| Model inference | C inference engine/providers, model and capacity services; `test_inference_providers.py`, `test_inference_capacity_postgres.py` | Provider abstractions, bounded failover policy, health/capacity and lease recovery; stream path differs from non-streaming path |
| GPU packaging | I Dockerfile/entrypoint, release workflow and tests | Pinned vLLM image and immutable model revision requirement; Serverless integration remains planned |
| Persistent context | C memory/knowledge engines, state stores, Ruru context service; `test_memory_learning_state.py`, `test_knowledge_state.py` | Namespaced storage and filtering, bounded product context; optional vector retrieval is not universal on the product path |
| Learning | C learning engine and Ruru learner services; `test_ruru_conversational_learner.py` | Event recording and validated structured memory proposals; no online weight training or self-modifying model claim |
| Durable conversations | C product repositories/services and schemas; conversation/idempotency/Postgres tests | Canonical ownership, lifecycle transitions, uniqueness and replay; not exactly-once provider billing |
| API/authentication | C auth dependencies and Ruru principal verification; W Auth.js and BFF transport; auth/contract tests | Scoped keys and server-signed identity; current W owner-only/mobile work is uncommitted and not asserted deployed |
| Product streaming | C execution/streaming models; W message route; streaming and execution tests | Semantic SSE, persistence before completion; qualified renderer may emit one complete delta; no resume contract |
| Domain integration | C integration/artifact stores and D package; integration and artifact tests | Package-based deterministic calculation and validated artifacts; domain algorithms remain excluded |
| Ruru explanations | C source-bundle/explanation projections and W components; map/explanation tests | Product-safe provenance projections, not raw source graph or model chain-of-thought |
| Observability | C middleware, execution intelligence, observability/health and privacy tests | Request/execution correlation, safe event fields and health surfaces; complete monitoring/alerting rollout not proven |
| Evaluation | C evaluation engine, regression/contract/integration tests; D qualification matrix | Multiple kinds of evidence; golden fixtures do not independently validate domain correctness |
| Workflow jobs | C scheduler and rendering-job service/worker; job/worker/coalescing tests | Explicit job execution and domain render job lifecycle; no claim of a general durable distributed task platform |
| Infrastructure | C Docker/Compose and deployment manifests; I image workflow; release records | Build/deploy paths implemented; current closed-beta end-to-end deployment remains gated |

## Deployment and demonstration findings

Historical July engineering notes record a deployed deterministic backend path, PostgreSQL restart continuity, authentication checks, and live RunPod/vLLM qualification. Later C live-inference and launch-clearance documents accept bounded Ruru engineering qualification. These are historical records; no live endpoint was probed and no paid compute was started in this audit.

The August production-infrastructure document explicitly says **preflight complete; deployment not performed**. Its release checklist leaves hosting, environment, restore, dependency clearance, and final smoke actions open. This is compatible with earlier component deployments: it does not establish that the later complete beta is deployed or currently available.

M records an owner-reported iPhone Expo Go authentication/logout check using the actual BFF with a profile stub, plus a stub-qualified conversation slice. That establishes client integration work, not live native model inference. Existing W Playwright artifacts also include explanation-test failure contexts; this audit does not claim an all-green current private browser suite.

## Evolving and deferred work

- Current source includes location-aware and event-context services beyond older conversation documentation. Treat these as implemented backend paths with tests; native product tabs and broad live feature qualification remain narrower. Historical notes saying location policy is absent are superseded by current source, not silently treated as current truth.
- W currently restricts access to a configured owner and adds mobile session support. Those working-tree changes differ from the committed invite/guest beta design. Core guest-transfer support still exists, while current local W disables its product entry point.
- Qdrant has an implemented optional backend. The inspected deployment profile uses memory vectors; a production Qdrant rollout was not established.
- RunPod Serverless, multi-region operation, generalized workflow distribution, stream reconnection, automatic retention, self-service data rights, and model-weight learning are not established as released capabilities.
- Domain dependency clearance and final private licensing remain external launch gates in inspected records. This public repository contains none of that dependency's code or data.

See [evaluation](evaluation.md) for evidence quality and [publication audit](publication-audit.md) for what was actually run here.
