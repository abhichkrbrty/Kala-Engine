# KalRu

**A modular architecture for intelligent software**

How should a system combine specialized expertise, computation, reasoning, knowledge, memory, and learning? I designed KalRu to coordinate those responsibilities without assigning all of them to a single language model.

The architectural idea is a reusable intelligence core. Products express intent through adapters; experts compose atomic skills; context and reasoning preparation draw on separate knowledge, memory, and learning channels; inference supplies replaceable model capabilities. Workflows, evaluation, and execution records make the composition inspectable.

[The intelligence architecture](docs/intelligence-architecture.md) · [Industry comparison](docs/research-context.md) · [Ruru application](docs/case-studies/ruru.md) · [Detailed system design](docs/architecture.md)

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/architecture/intelligence-composition-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/architecture/intelligence-composition-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture/intelligence-composition-dark.svg">
  <img alt="KalRu composes product intent, expert workflows and skills with reasoning, knowledge, memory, learning and independent inference" src="assets/architecture/intelligence-composition-light.svg">
</picture>

*The organizing units are responsibilities, not model brands or infrastructure services. Deterministic sources and generated language keep different authority.*

<a id="author"></a>
<a id="decisions-worth-reviewing"></a>
<a id="engineering-capabilities"></a>
<a id="explore-the-repository"></a>
<a id="follow-one-request"></a>
<a id="run-a-public-demonstration"></a>
<a id="ruru-an-end-to-end-reference-application"></a>
<a id="verified-technology-stack"></a>

## Why I separated the intelligence system

An application can need a calculation, a retained preference, a retrieved source, and a language response in the same interaction. Those inputs have different meanings. A model-generated hypothesis should not silently become a user fact. A source calculation should not change when the language model changes. A workflow should be able to finish deterministically when no generation is needed.

I turned those distinctions into software interfaces. Adapters translate product operations; experts own workflows; skills perform reusable units of work. The reasoning layer prepares context and selection metadata. Memory retains scoped experience/context, knowledge retains source material, and learning records feedback or validates application-specific updates. Inference is one capability inside the architecture.

This makes change local to its responsibility: a provider can change without owning conversation truth, and a context policy can change without rewriting deterministic computation. It also exposes the costs of composition—more contracts, explicit source management, and custom runtime maintenance.

## From a core architecture to a working application

**Ruru** applies the design to specialized conversational intelligence. Its deterministic domain engine prepares bounded evidence and claims. Structured personal context contributes continuity; generative language expresses an eligible source package. The application preserves the distinction among domain artifacts, direct personal statements, candidate interpretations, and wording.

The end-to-end implementation spans a web interface, product identity, computation integration, persistent conversations/context, model serving, validation, and delivery. It demonstrates that the architectural ideas became working software, while its [case study](docs/case-studies/ruru.md) preserves the actual release and qualification boundaries.

**MemMapRu** contributes the related question of persistent, observable memory. The original extension prototype and the KalRu/Ruru application implementation have separate storage/trust boundaries; a shared architectural concern does not imply source migration or a deployed extension integration.

## What this work establishes

- A working hierarchy of product adapters, experts, and atomic skills, with reusable context and inference interfaces.
- Deterministic computation and language generation under separate contracts and authority.
- Distinct memory, knowledge, feedback, and product-learning lifecycles.
- An integrated domain-backed application with structured personal context and a bounded conversational learner.
- Execution/evaluation records and an independently written public reference that make selected behaviors inspectable.

These are architectural and implementation accomplishments. Autonomous cross-product improvement, general cognitive reasoning, and better performance than established frameworks have not been demonstrated.

## Relation to existing approaches

LangChain, LangGraph, Semantic Kernel, AutoGen, and LlamaIndex already supply many relevant building blocks. KalRu shares established modular principles and makes its own product and authority decisions. The [comparative assessment](docs/research-context.md) explains both the overlap and the limits of a custom core; no framework bake-off or superiority metric is implied.

## Implementation and technical depth

The runtime uses Python/FastAPI. PostgreSQL owns durable state, Redis coordinates bounded work, and provider-independent inference connects to separately managed vLLM serving. Trusted application identity, request replay, semantic SSE, and safe failure behavior carry the intelligence architecture into an operating application.

These mechanisms are documented in [system design](docs/system-design.md), [request lifecycle](docs/request-lifecycle.md), [inference](docs/inference.md), [memory/context](docs/memory-and-context.md), [reliability](docs/reliability.md), and [deployment](docs/deployment.md). The [engineering decisions](docs/engineering-decisions.md) explain their tradeoffs.

## Run the public reference

The [reference runtime](examples/reference_runtime/README.md) is independently written educational code with synthetic inputs. It illustrates composition, source validation, scoped context, durable replay, and failure behavior without distributing the private platform.

```sh
python3 -m unittest discover -s tests -v
```

## Scope and current position

This is a public showcase of a larger private implementation, not its complete open-source distribution. [License scope](LICENSE), [security guidance](SECURITY.md), and the [implementation ledger](docs/implementation-status.md) preserve the boundary. Private domain algorithms, prompts, user data, source, and endpoints are excluded.

The generic runner executes ordered workflows rather than a general durable DAG. Reasoning strategies include preparation/policy, and application learning does not update foundation-model weights. Optional vector support, historical infrastructure qualification, and the later complete release have separate evidence scopes. No current public availability, user scale, autonomous learning, or empirical validity of domain predictions is claimed.

**Abhi Chakraborty — Software Engineering, AI Systems and Data Engineering**
[Professional research portfolio](https://github.com/abhichkrbrty/abhichkrbrty)
