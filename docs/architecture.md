# KalRu architecture: responsibilities before services

[Project](../README.md) · [Intelligence design](intelligence-architecture.md) · [Comparative context](research-context.md) · [Implementation ledger](implementation-status.md)

The architectural objective is to coordinate different kinds of intelligence without erasing their meaning. Product intent, domain expertise, small computations, retained context, source knowledge, feedback, and language inference have different owners and change rules. The runtime composes them through explicit interfaces.

The founding adapter → expert → skill hierarchy organized reuse. Separate memory/knowledge/learning channels kept experience, source material, and change records distinct. Replaceable inference allowed model capability to evolve without acquiring ownership of deterministic calculations or application state. These are established modular principles expressed through this project's priorities and working application.

The diagram below shows how that design maps into software and infrastructure. The deeper [intelligence architecture](intelligence-architecture.md) explains each responsibility; the [framework comparison](research-context.md) distinguishes structural contributions from unmeasured benefits.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/architecture/system-dark.svg">
  <img alt="Implemented KalRu and Ruru paths with deterministic computation, context, state and independently hosted inference" src="../assets/architecture/system-light.svg">
</picture>

*Implementation topology of the intelligence design. Generic execution and specialized Ruru services are related paths, not one mandatory call chain.*

The system is modular application software rather than a requirement to make each responsibility a network service. Deterministic domain logic is a package integration; inference has an independent serving boundary. Reuse and inspectable authority are demonstrated by interfaces and integration. Improvements in product quality, development effort, or performance against other architectures remain unmeasured.

<a id="architecture-and-responsibility-boundaries"></a>

## Layers verified in the implementation

| Boundary | Responsibility | Excluded responsibility |
| --- | --- | --- |
| Product applications | UI, interaction, input and response presentation | Trusting browser-selected principals or shipping backend credentials |
| Trusted BFF | Authenticated session resolution, principal signing, same-origin proxying | Reimplementing deterministic domain calculations |
| API / authentication | Typed validation, product access, admin/internal audience separation | Assuming every authenticated key has every product scope |
| Product adapters | Translate product operations into expert calls | Own GPU deployment or model weights |
| Orchestration | Dispatch registered products and coordinate execution envelopes | Imply that every operation is an autonomous agent |
| Experts | Compose domain/task workflows | Hide a distributed scheduler behind a class name |
| Atomic skills | Execute named units such as retrieval, calculation, or inference preparation | Independently define user identity |
| Reasoning | Assemble bounded context and strategy metadata for inference | Certify that an answer is correct because a strategy is named `verify` |
| Inference | Select/configure provider calls and apply capability/capacity policy | Own canonical conversation truth |
| Memory / context | Retain and retrieve scoped context and provenance | Promote generated prose to authoritative domain facts |
| Knowledge | Store/search source records; optionally index vectors | Establish evidence quality solely through semantic similarity |
| Learning | Record events and validate proposed structured updates | Train foundation-model weights online |
| Workflow execution | Ordered steps, error policy, trace and side-effect result | Claim a general multi-node DAG executor |
| Evaluation | Regression, contract and qualification artifacts | Replace independent validation with repository goldens |
| Observability | Request IDs, safe operational events, execution inspection, health | Log full sensitive prompts or expose private source bundles |
| Infrastructure | CPU runtime, durable stores, coordination, separately hosted GPU | Treat a release checklist as proof of live availability |

## Two related execution paths

The generic platform path is API → orchestrator → product adapter → expert → skills → reasoning/inference as required. Registry-based composition supports products with different operations. Deterministic operations can complete without an LLM.

The canonical Ruru conversation path uses specialized product services for profile readiness, conversation ownership, idempotency, context, domain preparation, rendering, and message lifecycle. It reuses platform inference and deterministic integration boundaries; it does not force all Ruru requests through the generic adapter router. This distinction prevents a clean layered diagram from becoming an inaccurate call graph.

## Control and data planes

Product routes expose narrow state and execution contracts. Administrative/internal routes inspect extensions, executions, persistence, evaluation, health, and configuration. OpenAPI carries audience metadata. Metadata documents intended audience; enforcement still depends on route dependencies and network policy.

PostgreSQL is the durable authority for product state and configured core state. Redis coordinates bounded work and rate limits. Vector indexes are optional retrieval infrastructure, not the authority for identity, conversation ownership, or idempotency. vLLM serves model requests and owns no application database or domain rules.

## Extension boundary

Adapter, expert, skill, inference-provider, state-store, vector-store, and context-provider abstractions are implemented. More adapters or alternate serving hosts are extensions, not evidence of deployed products. The narrower runnable [public example](../examples/reference_runtime/README.md) illustrates these design principles with synthetic data and no private dependencies.
