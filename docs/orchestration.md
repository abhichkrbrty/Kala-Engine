# Orchestration, experts, and atomic skills

[Architecture](architecture.md) · [Engineering decisions](engineering-decisions.md)

The generic orchestrator resolves a product in an adapter registry, constructs the product execution payload, and invokes the adapter. It is explicit dispatch, not an LLM choosing arbitrary tools. The API layer adds validation, access checks, session compatibility, and an execution coordinator around that dispatch.

## Composition contract

An adapter understands a product operation. An expert owns a task-level workflow. A skill supplies a named unit of execution. The workflow runner resolves each step's input mapping from request payload, context, or prior outputs, executes skills in order, and records step status and duration.

```mermaid
flowchart TD
    A[Validated and authorized platform request] --> B[Product adapter registry]
    B --> C[Adapter operation dispatch]
    C --> D[Expert registry]
    D --> E[Ordered workflow runner]
    E --> F[Atomic skill registry]
    F --> G[Deterministic computation]
    F --> H[Scoped retrieval]
    F --> I[Reasoning context assembly]
    I --> J[Inference boundary]
    G --> K[Workflow outputs and trace]
    H --> K
    J --> K
    K --> L[Explicit side effects and separate trace]
    L --> M[Structured expert response]
    B --> N[Unknown adapter rejected]
```

Workflow failures can stop execution or continue when the step explicitly permits it. Continuing with errors produces a partial result. Side effects have their own trace so state writes are distinguishable from core task computation. This is useful for diagnosing a successful computation followed by failed persistence, but it does not provide an atomic transaction across all side effects.

## Reasoning is a preparation layer

The implemented reasoning engine supports named strategies including direct, analytical, retrieval-augmented, tool-ready, decompose, and verify. It assembles context from registered providers and delegates to inference. Retrieval-augmented preparation includes memory, knowledge, and learning channels.

These names describe request preparation. They are not evidence of autonomous recursive decomposition, independent fact verification, a multi-agent team, or measured improvements in reasoning quality. Tool selection and model selection are inspected policies, not unrestricted dynamic execution.

## Specialized Ruru orchestration

Ruru's product execution service coordinates readiness, request identity, context selection, deterministic preparation, rendering, and durable message transitions. It uses the deterministic package via a controlled integration and invokes platform inference through the renderer. That service is an application runtime integration rather than an artificial adapter hop inserted into every call.

The domain rendering subsystem also contains batch planning, validation, lineage, and render job lifecycle code with worker/coalescing/recovery tests. Proprietary planning rules, prompts, and domain-specific scoring are excluded from this repository.

## Public demonstration

The [reference runtime](../examples/reference_runtime/README.md) uses a small operation/skill registry and a provider protocol. It demonstrates dispatch and execution boundaries without reproducing private workflow classes, schemas, prompts, or rules. Its two-step count/render path is deliberately smaller than the private runtime.
