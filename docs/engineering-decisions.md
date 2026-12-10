# Engineering decisions and tradeoffs

[Architecture](architecture.md) · [Ruru case study](case-studies/ruru.md)

These decisions are inferred from implemented boundaries and documented operational constraints. They explain observed design; they do not invent a historical ADR process or attribute every upstream framework choice to original project work.

## The decision behind the decisions

The founding goal was to give different intelligence responsibilities their own owners: product intent, expert composition, atomic work, source knowledge, persistent memory, feedback, reasoning preparation, and inference. The decisions below translate that vision into software rather than define the vision through infrastructure choices.

The architecture demonstrates composition and authority boundaries. Their broader productivity/quality benefits remain to be measured against established approaches; the [framework comparison](research-context.md) keeps that distinction explicit. [Intelligence architecture](intelligence-architecture.md) explains the original hypothesis and current implementation scope.

## 1. Keep authoritative computation outside language generation

**Choice:** the deterministic package produces typed artifacts and provenance; rendering consumes validated sources and produces language under a separate contract.

**Reason:** an LLM call is a poor authority for reproducible calculation. A deterministic artifact can be tested, reused, compared by revision/methodology, and inspected when rendering changes. Invalid language output should not mutate source facts.

**Cost:** versioned schemas, lineage, preparation, validation, and cache invalidation are additional engineering work. Structural validation cannot prove every generated sentence is correct. Alternative prompt-only calculation would be simpler but would weaken reproducibility and explainability.

## 2. Use a modular runtime rather than a service for every layer

**Choice:** Python adapters, experts, skills, reasoning, and product services are modules; the domain engine is a package; the GPU server is a separate process/host boundary.

**Reason:** module contracts support testability and ownership without imposing network failure on every internal call. GPU serving has different hardware, deployment and scaling needs, so its service boundary has operational justification.

**Cost:** in-process components share failure/resource domains. The design does not claim arbitrary modules scale independently as microservices. Further extraction should follow measured contention or independent lifecycle requirements.

## 3. Separate orchestration from provider selection

**Choice:** experts and product services delegate through inference contracts and server-owned policies.

**Reason:** product workflows should not encode GPU startup or provider-specific SDK behavior. A substitute provider supports isolated tests. OpenAI-compatible HTTP is a wire contract; it does not imply that OpenAI hosts the qualified workload.

**Cost:** capability differences, structured-output behavior, timeout semantics, and capacity still require explicit qualification. One protocol does not make models interchangeable. Streaming failover cannot be assumed identical to non-streaming failover.

## 4. Persist logical identity before expensive work

**Choice:** Postgres-backed request reservations and payload fingerprints govern replay, with Redis used for rate limits and coordination.

**Reason:** transport retries, reconnects, and concurrent devices can otherwise duplicate model execution and messages. Ephemeral locks alone cannot provide durable replay after process replacement.

**Cost:** more tables, state transitions, stale-request policies, and operator recovery. The system does not claim exactly-once provider execution. Ambiguous execution is terminalized instead of retried without evidence.

## 5. Keep canonical conversation identity server-owned

**Choice:** Ruru resolves one conversation per principal and mode; browser payloads contain text and a logical send key.

**Reason:** identity and conversation authority remain on the trusted server. This reduces client-controlled ownership errors and makes history consistent across clients.

**Cost:** less freedom than arbitrary browser-created chat IDs. Future conversation branching must be designed explicitly rather than introduced through an unvalidated client field.

## 6. Give memory provenance and correction semantics

**Choice:** user statements, candidate inferences, deterministic sources, and conversation history remain separate channels with bounded selection.

**Reason:** generated text should not quietly become permanent truth. Structured context can be confirmed, corrected, superseded, rejected, or forgotten. The learner is validated and source-bound rather than an unconstrained mutation agent.

**Cost:** policy/schema maintenance and explicit unavailable-context behavior. This is learning in application state, not foundation-model training.

## 7. Make streaming semantics honest

**Choice:** semantic SSE communicates progress and terminal lifecycle; a strict renderer may emit one validated delta after generation.

**Reason:** slicing an already completed answer into characters would create an unsupported impression of token streaming. Persistence before terminal completion gives clients a durable success signal.

**Cost:** a long generation can delay visible text; transport duration budgets matter. Chunk streaming and resumption need separate contracts and validation.

## 8. Adopt a template and isolate product-specific work

**Choice:** the web application extends Vercel's AI Chatbot template and uses Auth.js, Drizzle and established React/Next.js infrastructure.

**Reason:** reusable framework foundations reduce undifferentiated UI/auth work. The engineering focus becomes trusted BFF integration, narrow product contracts, lifecycle recovery, and domain/context boundaries.

**Cost:** template routes/assets may remain outside the canonical product path and require security/attribution review. Their presence is not evidence that each template capability is part of Ruru.

## 9. Gate release on evidence beyond passing unit tests

**Choice:** configuration validation, dependency health, persistence smoke, live qualification, and external clearance remain separate release criteria.

**Reason:** unit tests cannot establish target GPU behavior, a successful restore, dependency rights, or an operational public deployment.

**Cost:** engineering implementation can be complete while release remains blocked. This public showcase preserves that distinction and excludes private implementation artifacts from its license.
