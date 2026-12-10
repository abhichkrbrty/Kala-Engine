# KalRu in context: composing intelligence without collapsing its responsibilities

[Project vision](../README.md) · [Architecture](architecture.md) · [Engineering decisions](engineering-decisions.md)

## Original objective and independent design

The founding architecture separated adapters, experts, skills, inference, memory, knowledge, learning, tools, and evaluation. The ambition was reusable intelligence: a capability improved for one application could become useful elsewhere without merging every product's context or entrusting the full system to one language model.

I translated that idea into explicit interfaces. Products express operations through adapters; experts own workflows; skills perform named work; reasoning assembles context and selection metadata; inference delegates to a provider. Memory, knowledge, and learning represent different sources and lifecycles. Ruru then exercised the architecture with deterministic domain computation, personal context, and language rendering.

The independent contribution is this working decomposition and its application-specific authority rules. Component registries, modular workflows, retrieval, and model abstraction are established techniques. Independent implementation is not evidence that the underlying principles are scientifically new.

## Comparison with established frameworks

These comparisons describe documented approaches as reviewed on 10 December 2026. No competing framework was installed or benchmarked for this portfolio review.

| Approach | Relevant established capability | Relationship to KalRu |
| --- | --- | --- |
| [LangChain](https://docs.langchain.com/oss/python/langchain/overview) | Model/tool abstractions and composable agent behavior | Shared interest in replaceable capabilities; KalRu organizes product/expert/skill responsibilities and application authority explicitly |
| [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | Stateful graph execution, persistence, deterministic and model-driven steps, human intervention | Considerable conceptual overlap; KalRu's inspected generic runner is ordered workflow execution, not a general durable graph engine |
| [Semantic Kernel](https://learn.microsoft.com/en-us/semantic-kernel/concepts/kernel) | A kernel composes native functions, AI services, and plugins through managed services | Similar separation of native computation and inference; KalRu gives domain artifacts and personal context specific authority in the Ruru application |
| [AutoGen AgentChat](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/index.html) | Agent/team abstractions over an event-driven core | Useful context for agent coordination; KalRu experts are primarily registered workflow components rather than a claim of autonomous conversational teams |
| [LlamaIndex](https://developers.llamaindex.ai/python/framework/understanding/) | Retrieval, agents, and workflows around external data | Shared grounding concerns; KalRu also distinguishes personal memory, domain computation, and learning records from retrieved knowledge |

These systems can accommodate many of the same boundaries. It would be inaccurate to suggest that they require a language model to own all intelligence, or that KalRu alone supports deterministic work. Choosing a custom architecture offered control over the project's semantics at the cost of maintaining integrations and execution machinery that established ecosystems already provide.

## What is distinctive in this implementation

The meaningful design priority is **authority through composition**. In Ruru, a calculation artifact, a direct user statement, a candidate inference, and generated wording have different permissions to change the system. A language model may express a validated source package without becoming the owner of its calculations. A proposed context update must pass application rules before becoming retained personal state.

The runtime's general path and Ruru's specialized product path remain separate where necessary. This avoids forcing application invariants into a generic agent loop solely for architectural symmetry. Reusable infrastructure supports the product's meaning rather than replacing it.

## Accomplishments and demonstrated properties

Implemented registries, adapters, expert workflows, skills, context providers, model/provider policy, and separate memory/knowledge/learning interfaces establish working extension boundaries. Deterministic operations can finish without inference. Provider transport can change without rewriting a product operation, subject to the replacement model's contract and qualification.

Ruru supplies the strongest integrated example: a domain-backed response is prepared from explicit sources, combined with eligible personal context and completed interaction history, rendered under constraints, validated, and delivered through a durable application lifecycle. Historical self-hosted model qualification and the public reference support narrower implementation claims recorded in the [status ledger](implementation-status.md).

## Comparative results, potential advantages, and limits

No controlled LangChain/LangGraph/Semantic Kernel/AutoGen/LlamaIndex comparison establishes better latency, accuracy, reliability, cost, developer productivity, or scalability. The demonstrated advantages are structural: identifiable extension points, separate authority, and testable source-to-response contracts within this implementation.

Potential benefits include reusing expertise across products, changing inference independently, and examining errors at the responsible layer. The magnitude of those benefits remains unmeasured. Broader reuse could also expose the costs of custom orchestration, serial work, and component maintenance.

“Reasoning” currently includes context preparation and policy metadata; a strategy name does not establish a new reasoning algorithm. Generic learning records feedback; Ruru's learner validates structured context updates. Neither proves autonomous cross-product improvement or foundation-model training. Workflow execution, vector support, historical deployment, and release readiness retain their actual scopes in the detailed documents.

## A useful next comparison

Implement the same small product workflow on KalRu and one established framework using identical models, input populations, domain validation, retry/failure semantics, and measurement boundaries. Compare implementation effort, extension changes, failure recovery, source fidelity, and resource behavior. Such a study would test the architectural tradeoff rather than reward different prompts or missing application requirements.
