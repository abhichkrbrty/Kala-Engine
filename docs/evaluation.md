# Testing, evaluation, and evidence quality

[Evidence ledger](implementation-status.md) · [Public validation record](publication-audit.md)

The repository deliberately separates executable public checks from inspected private tests and historical qualification. Conflating those categories would overstate what this reconstruction established.

## Private implementation: inspected coverage

| Area | Representative private test selectors | Evidence type |
| --- | --- | --- |
| Dispatch and workflows | `test_orchestrator_engine.py`, `test_expert_workflow.py` | Unit/behavioral definitions |
| Contracts and authentication | `test_auth.py`, `test_auth_integration.py`, `test_openapi.py`, `test_developer_platform.py` | Authorization and API contract definitions |
| Memory and knowledge | `test_memory_learning_state.py`, `test_knowledge_state.py`, `test_vectorstore.py` | Persistence/filtering/retrieval definitions |
| Inference and capacity | `test_inference_providers.py`, `test_inference_capacity.py`, `test_inference_capacity_postgres.py` | Provider policy and real-service-gated persistence tests |
| Ruru lifecycle | `test_ruru_execution.py`, `test_ruru_conversations.py`, `test_ruru_idempotency.py`, `test_ruru_streaming_contract.py` | Request lifecycle, replay, shared reservation and SSE contracts |
| Product context and privacy | `test_ruru_conversational_learner.py`, `test_ruru_personal_map.py`, `test_observability_security.py` | Ownership, learning, projection and safe telemetry definitions |
| Artifact/restart behavior | `test_postgres_integration.py`, render-job and artifact-store tests | Gated integration/recovery definitions |
| Inference packaging | Inference `test_scripts.py`, `test_config.py`, `test_release.py` | CLI, argument safety, image/release configuration |
| Web and native clients | Playwright suites; current web unit/integration tests; mobile M2/M3 records | Browser contracts and separately bounded client qualification |

These suites were read, not executed against private services during this reconstruction. Existing web browser artifacts contain failure contexts, so this repository does not report the current private suites as universally passing. Historical acceptance records may concern different revisions and environments.

## Domain evidence has different strengths

The deterministic package explicitly distinguishes internal regression, repository golden, external reference, methodology assumption, and unqualified behavior. A repository golden proves consistency with that fixture. It does not establish independent correctness, scientific validity, or prediction accuracy.

The runtime evaluation engine, rendering validation, lineage checks, and review artifacts provide software evidence. Private domain rules, prompts, raw review data, and calculation fixtures are excluded. No product accuracy percentage or scientific performance claim is derived from those artifacts.

## Public reference: executed checks

Run from this repository root with Python 3.11 or newer:

```sh
python3 -m unittest discover -s tests -v
python3 -m examples.reference_runtime.run
python3 tools/check_repository.py
```

The behavioral suite verifies authoritative synthetic counts, semantic frame encoding, durable replay after reconnecting to SQLite, conflict rejection, scope isolation, bounded transient retry, ambiguous-failure behavior, concurrent duplicate suppression, disconnect abortion, and completion-write failure. It calls no network services and uses temporary databases.

GitHub Actions runs public tests and repository checks on pushes and pull requests. Diagram validation renders Mermaid in light and dark themes and parses generated SVG. Secret scanning is separate from behavioral testing. [Validation scripts](../tools/README.md).

## What a stronger future qualification would require

New production claims should identify source revision, test environment, model/image revision, inputs, observation window, failure modes, and reproducible outputs. Targeted Postgres/Redis restart tests, real provider failures, browser connection limits, a restore drill, and bounded workload measurements would support stronger deployment claims.

None of the public example results should be reused as latency, quality, capacity, availability, or adoption evidence for the private platform.
