# Ruru — specialized intelligence with personal continuity

[KalRu](../../README.md) · [Intelligence architecture](../intelligence-architecture.md) · [Implementation record](../implementation-status.md)

<a id="ruru-integrating-an-ai-native-application-end-to-end"></a>

## The application idea

Ruru asks how specialized domain computation, remembered personal context, and generative language can work together as an intelligent application. The objective is a conversation informed by explicit domain evidence and the person's own stated context, rather than a generic chat whose entire knowledge and behavior are delegated to a model.

The reference domain is astrology. This case study concerns the architecture of encoded domain reasoning and application continuity; it does not validate astrological predictions scientifically. Private rules, methodology, and personal source material remain excluded.

## Three sources, three kinds of authority

The first source is specialized computation. The deterministic engine produces calculations and encoded-rule outputs with declared identity and lineage. The second is personal context: what the person actually stated, confirmed, corrected, or asked to retain. The third is language generation, which expresses an eligible source package.

Those sources should cooperate without becoming interchangeable. A remembered goal can shape the relevance of an answer without modifying a calculation. A generated interpretation can suggest a candidate without becoming a user fact. A new conversation can use retained context without pretending that the model was trained on that person.

```mermaid
flowchart TB
    Q[Person's question and current intent] --> A[Eligible response context]
    D[Deterministic domain evidence] --> A
    P[Structured personal context] --> A
    H[Completed interaction history] --> A
    A --> G[Bounded language rendering]
    G --> V[Validation and accepted response]
    V --> X[Application experience]
    X -. completed user statements .-> L[Validated context update]
    L --> P
```

*The loop updates application context. It does not change domain rules or train model weights, and generated prose is not automatically learned as truth.*

## The difficult design problem: an answer needs reasons a person can inspect

The research/development history exposed a gap between technical lineage and an understandable explanation. Mapping a response to internal identifiers was insufficient if a reviewer could not inspect the facts, derived evidence, and rule application behind the claim.

That motivated an explicit explanation design, with bounded projections for ordinary use and deeper review. The important lesson is architectural: explainability should be built into source contracts, not reconstructed from a fluent model explanation after generation. Current projections and deferred review/qualification remain at the scopes recorded in the implementation ledger.

## What became working software

Ruru connects deterministic preparation, personal-context selection, constrained generation, validation, and a complete conversational application. The implementation extends across interface, trusted identity, backend orchestration, durable conversations, structured memory, separate inference, and delivery. Its bounded learner validates proposed updates from completed owned user messages and keeps correction/provenance semantics explicit.

The accomplishment is that the intelligence architecture is exercised by an actual application path. A source boundary can be followed from computation through rendering and persistence; a context correction has application state rather than only prompt wording. Historical integration/qualification and later release gates are distinct evidence layers below.

## Existing approaches and the contribution

Retrieval-augmented and tool-grounded applications already combine external information with generation. Ruru's design priority is the separate authority of deterministic domain artifacts, personal context, and wording, within the broader KalRu architecture. This is an application-specific contribution built from established ideas, not proof that the design is unprecedented.

No comparison establishes better advice, personalization, factuality, or user outcomes than a generic assistant or another framework. Those are potential benefits requiring task-specific/user evaluation. The [framework assessment](../research-context.md) explains where the architecture overlaps with existing systems.

The following sections retain the implementation depth that supports the application idea.

## Application architecture

The web UI is React/Next.js with TypeScript and Tailwind, extending the Vercel AI Chatbot template. Auth.js and database integration provide identity foundations; the Ruru-specific work adds narrow product pages, BFF routes, profile/conversation contracts, SSE handling, Personal Map, and explanation views.

The browser calls same-origin routes. The BFF validates session/access policy, creates a server-authenticated principal assertion, and calls the Python backend using server-only credentials. The backend exposes profile readiness, canonical conversations, messages, map projections, legal/consent state, and explanation projections. The model server is downstream of KalRu rather than a browser-accessible dependency.

[Application integration diagram](../api-design.md) · [Complete architecture](../architecture.md).

## Profile preparation and deterministic intelligence

Profile input is validated and resolved through a server-side location abstraction. Current source includes a concrete production resolver adapter; account provisioning and live smoke remain separate gates. The deterministic package is installed as a build artifact, not called as a public microservice.

Prepared domain artifacts carry identity, validation, and lineage. Repository and integration tests cover reuse and persistence continuity. A changed profile creates a new revision for future execution without rewriting prior conversation history. This keeps reproducible computation separate from model-generated wording.

The dependency's private release and licensing/clearance gates remain open in inspected records. This showcase distributes no package source, calculation data, or dependency binaries.

## Authentication and API integration

A trusted principal is resolved server-side. The product message API accepts text, not a provider, owner, model, or arbitrary conversation UUID. A signature verifies the BFF's identity assertion; scope checks and server-side route guards constrain access. Private data responses use non-cacheable policies.

There are two snapshots to keep distinct. Committed beta work supports guest/invite identity and continuity; the current local web work restricts access to a configured owner and implements revocable mobile sessions. Core guest transfer remains available in backend code while the current local BFF disables that entry point. The newer access policy is not asserted deployed.

The web account schema uses Drizzle/PostgreSQL. KalRu's product repositories use SQLAlchemy/PostgreSQL. This is a trust and ownership separation, not evidence that account and product data are magically synchronized by the model.

## Conversation ownership and request identity

Each trusted principal and mode resolves to one canonical durable conversation. The server creates user and assistant message records, records lifecycle status, and uses completed history for the product projection. A new profile revision changes future context, not canonical conversation identity.

The client generates one opaque key for each logical send and preserves it on retry. KalRu binds the key to the trusted principal and conversation and fingerprints the payload. A completed matching retry replays the persisted assistant response; a changed payload conflicts; an active request reports in-progress.

Postgres uniqueness is the durable duplicate boundary. Redis supplies distributed rate limits and coordination. This prevents concurrent logical duplication under the implemented reservation policy; it does not make an external provider call exactly-once if a process dies after dispatch.

## Context, rendering, and response delivery

Execution combines deterministic sources, bounded completed history, the current message, and eligible structured Personal Map context. Those channels have explicit authority. A remembered preference is not a domain fact, and generated prose is not an automatic memory update.

The renderer calls KalRu's independent inference boundary using server-owned model/capacity policy. Historical records describe live Qwen3-8B/vLLM qualification on RunPod. The serving repository packages the vLLM process separately from product logic, Postgres, Redis and memory.

The strict renderer validates a complete structured candidate before exposing product text. SSE communicates `started`, `status`, `text_delta`, `completed`, and `failed`; the qualified renderer may emit only one text delta. It is accurate to describe semantic streaming, not universal token-by-token model output. Completion is persisted before the terminal event; the BFF proxies semantic bytes without interpreting domain internals.

A failed/disconnected generation is not returned as a completed answer. Canonical history is the recovery authority. Transparent stream resumption is not implemented.

## Persistent context and learning

Personal Map stores structured user context with source class, lifecycle status, provenance and correction semantics. The application can confirm/correct/reject/forget items through service operations and return a bounded safe projection. Internal source bundles retain selected references for explanation.

The conversational learner processes owned completed user messages, extracts bounded proposals, validates them, and records accepted/rejected outcomes. Its failure is isolated from an already completed response. This is application memory learning; it does not train the language model or modify deterministic truth.

Current code includes mode-specific location/event preparation beyond older static conversation notes. Those paths have source/tests; they should not be described as a fully released native feature set. The status ledger preserves that difference.

## Reliability and observability

Production validation rejects non-durable Ruru stores and dummy fallback. Redis failure prevents new protected expensive work instead of silently using local counters. Inference admission, health/circuit state, and shared capacity leases bound work and support recovery. Invalid rendering or persistence failures produce safe lifecycle failures.

Operational events use request correlation and bounded categories/one-way references. They exclude user context, raw prompts, provider payloads, calculation graphs and private model reasoning from normal telemetry. Product explanation views project selected provenance rather than returning the whole internal graph.

Tests cover ownership, idempotency races, SSE event shape, artifacts, restart persistence, context, privacy, and capacity state. Private tests were inspected, not rerun here. Existing browser failure artifacts mean this reconstruction does not assert a current all-green private suite. The independently written [public tests](../../tests/test_reference_runtime.py) validate analogous runtime principles with synthetic data.

## Newer native integration

A separate Expo/React Native/TypeScript client uses the same BFF boundary. Its records describe secure credential storage, startup/foreground validation, logout revocation, history, semantic SSE parsing, stable send identity and recovery. An owner-reported iPhone Expo Go check used actual BFF authentication with a profile stub; conversation work was qualified against a synthetic backend fixture.

That is useful client integration evidence with clear limits. It is not live native inference, an app-store release, or operational completion of all tabs. The native client is not copied into this public repository.

## Deployment findings and unresolved work

Earlier records describe deterministic backend deployment and live GPU qualification. The later closed-beta infrastructure preflight explicitly says deployment was not performed and leaves provisioning, dependency clearance, final smoke, and restore steps open. No current live availability was verified during this reconstruction.

Automatic retention, complete self-service data rights, stream reconnection, Serverless inference, and broader native features remain deferred or unqualified. No user counts, uptime, scale, latency, or accuracy metrics are claimed.

## Interview discussion prompts

- How does the request reservation prevent two workers from generating the same logical answer, and what happens after an ambiguous timeout?
- Why is a deterministic package boundary appropriate while GPU inference is a network service?
- How do profile revisions and conversation identity evolve independently?
- Why does a semantic `completed` event require durable persistence?
- How can a learner propose useful context without promoting generated language into truth?
- Which evidence would be required before calling the later complete system production-ready?

No product screenshots are published: discovered web images were template assets or unverified artifacts, and no suitable sanitized current application capture was established. Architecture and executable behavior provide the public evidence instead.
