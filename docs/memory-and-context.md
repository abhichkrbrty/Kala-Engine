# Memory, persistent context, knowledge, and learning

[System design](system-design.md) · [Ruru case study](case-studies/ruru.md)

The implementation contains several distinct kinds of state. Treating them all as a single vector database would erase important ownership and authority boundaries.

| Channel | Purpose | Verified behavior |
| --- | --- | --- |
| General memory | Scoped retained content | State-store namespace; product/scope/owner filtering; optional semantic index |
| Knowledge | Source-oriented content | Title/content search, tags and source types; optional vector retrieval |
| General learning | Execution/feedback events | Recorded events, filtered search and summaries |
| Session context | Generic interaction state | Session variables and bounded recent messages |
| Ruru conversation | Canonical durable history | Completed product messages per trusted principal and mode |
| Ruru Personal Map | Structured persistent user context | Source class, status, correction, confirmation, forgetting, provenance |
| Deterministic artifacts | Derived domain facts and preparation | Validated artifacts, reuse/lineage and source-bundle references |

```mermaid
flowchart TD
    A[Completed owned user message] --> B[Bounded learner extraction]
    B --> C[Validate ownership, schema and source]
    C --> D[Accept user-stated structured item]
    C --> E[Candidate inference requires separate status]
    C --> F[Reject invalid or disallowed proposal]
    D --> G[Durable Personal Map with provenance]
    E --> G
    G --> H[Confirm / correct / supersede / forget]
    H --> G
    G --> I[Select eligible bounded context for future request]
    J[Completed conversation window] --> K[Separate conversational channel]
    I --> L[Renderer context with authority boundaries]
    K --> L
    M[Deterministic source artifacts] --> L
    L --> N[Generated language does not rewrite source facts]
```

## Authority and correction

A deterministic artifact is authoritative for the calculation it represents under its methodology; it is not an empirical guarantee about the user. A user-stated preference is a user statement. An inferred item is a proposal with a distinct status. A model-generated sentence is not automatically a persistent fact.

Ruru selects eligible, bounded Personal Map context for future execution and keeps internal item references in source bundles. Current user text, completed history, and deterministic sources occupy separate channels. Context fingerprints support lineage without exposing the raw graph in normal responses.

The conversational learner validates bounded proposals from owned completed user messages. Both rule-based and structured-inference extractors exist; the inspected default constructor selects the rule-based extractor. Do not infer that every live request uses model-based extraction. Accepted updates and failures have learner-run records. Learning failure is isolated from an already completed response.

## Retrieval and durability

General memory/knowledge engines can use memory or Postgres state backends and optional vector interfaces. Text search paths currently list and filter records; this is useful functionality, not evidence of large-scale indexed search. Semantic retrieval depends on configured vector infrastructure and product scoping. Qdrant is supported in code but not established in the inspected deployment topology.

Ruru Personal Map selection is a separate product policy. If it is unavailable, the service can provide an explicit empty/unavailable enrichment channel rather than claiming to remember context. This does not authorize fabricating missing deterministic/profile state or bypassing mandatory durable stores.

## Retention and limits

Durable records do not currently have automatic application-wide expiry. Operator export/delete tooling exists, while complete self-service rights remain a launch requirement. Deployment retention, backups, access policy, and restore procedures must account for profiles, conversations, source bundles, learner runs, artifacts, usage, and execution records.

No foundation-model weight update, online training loop, or autonomous self-improvement is established by these memory and learning interfaces.
