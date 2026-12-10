# An architecture of intelligence responsibilities

[KalRu](../README.md) · [System architecture](architecture.md) · [Framework comparison](research-context.md)

## The architectural question

The founding KalRu design asks how several applications can share useful intelligence without becoming one tightly coupled application or one large prompt. My hypothesis was that reuse should follow responsibility: task expertise, small computations, contextual knowledge, retained experience, feedback, and language inference should be independently designed and coordinated.

That differs from a claim that all intelligence has been implemented. The objective creates a place for each capability; the code and experiments determine how much each one actually does.

## Product intent, expert composition, atomic work

A product knows what operation it wants. Its adapter translates that intent into the runtime's task vocabulary. An expert owns a workflow, and atomic skills carry out named units such as calculation, retrieval, or inference preparation. Here “expert” names a software component, not a learned mixture-of-experts network; “atomic” names a unit of composition, not a universal transaction guarantee.

This hierarchy gives a future product a way to reuse an existing capability without copying the entire application that first needed it. The implementation includes registries, adapters, workflow experts, skill dispatch, extension activation, and execution envelopes. Its current generic execution is ordered composition, with explicit step/error/side-effect behavior.

## Reasoning is a responsibility, not a magic label

A system needs to determine which information and capabilities are relevant before asking a model to produce language. KalRu's reasoning layer assembles context from providers and supplies selection metadata for models/tools. Its strategy paths have different preparation behavior.

Some strategies are deliberately modest: a named preparation mode or prompt marker is not a new decomposition or verification algorithm. The architecture leaves room for stronger reasoning implementations while keeping the actual current behavior inspectable. Evaluating a future reasoner would require a declared task population and controls beyond the existence of the interface.

## Knowledge, memory, and learning answer different questions

**Knowledge** asks which source material is available. **Memory** asks which retained context belongs to this interaction. **Learning** asks what should change after feedback or experience.

The original design separated those channels because their authority and lifecycles differ. Source retrieval should not quietly mutate a person's remembered state. Repeated generated text should not become a confirmed fact. Feedback should remain attributable before it is used to improve a component.

Generic KalRu interfaces store/search knowledge, retrieve memory, and record learning events. Ruru adds a richer product-specific context model and validated update process. That is structured application learning, not automatic weight training or a demonstrated self-improving system.

## Replaceable inference with explicit qualification

The model is a capability provider. The product/expert contract does not need to change its source of truth because an inference host or model family changes. Context, task requirements, and provider policy can guide that choice.

Replaceability has limits: a new model still needs qualification for the required schema, source fidelity, context, resource behavior, and failure semantics. An OpenAI-compatible transport standardizes a request surface; it does not make model outputs behaviorally interchangeable.

The implementation has provider abstraction and selection/capacity policy; vLLM serving has a separate lifecycle. These mechanisms establish an independent inference boundary. They do not demonstrate superior model selection or lower cost against another orchestration stack.

## Deterministic expertise and probabilistic expression

Ruru made the division of authority concrete. Specialized software prepares calculations and encoded domain evidence. Generation receives an eligible projection to express, with validation before accepted completion. Personal context travels through another channel.

This supports two kinds of change: the deterministic method can be inspected without asking a language model to recreate it, and wording/model choice can evolve without granting it authority to change the calculation. Errors can still arise in sources, interpretation, selection, or rendering. Separation makes those errors locatable; it does not make the underlying domain empirically validated.

## Workflows, evaluation, and the application test

An architecture becomes meaningful when its pieces have to work together. Ruru connects computation, personal context, conversation, inference, and delivery across a complete application path. Its specialized product services coexist with the generic adapter/expert path where application invariants need more direct control.

Evaluation and execution records help examine behavior. They include contract/qualification checks and optional model-judgment facilities, with their own limits. A completed trace proves what ran under a contract; it is not an independent intelligence-quality benchmark.

## What the work contributes

The contribution is a working decomposition and a substantial application that exercises it: reusable capability interfaces, separately governed state, replaceable inference, and explicit source authority. It shows how an intelligence-system vision can become concrete software across interface, runtime, computation, context, serving, and operations.

The underlying modular ideas are established, and competing frameworks can implement similar boundaries. KalRu's potential benefit is fit to its domain and product semantics. Broader reuse, productivity, quality, and autonomous improvement remain hypotheses requiring measurement. [Comparative context](research-context.md) proposes an appropriate evaluation rather than assuming those advantages.

## Future development

Stronger reasoning components, richer workflow policies, measured retrieval/learning quality, and additional independently qualified products could develop the architecture. The original ambition that improvements benefit several products is a direction for component reuse and feedback—not a demonstrated general intelligence that transfers learning automatically.

For implementation and release scope, continue with the [architecture](architecture.md), [engineering decisions](engineering-decisions.md), [Ruru application](case-studies/ruru.md), and [status ledger](implementation-status.md).
