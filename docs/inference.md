# Provider-independent inference and model serving

[Architecture](architecture.md) · [Deployment](deployment.md)

KalRu separates product execution, reasoning preparation, provider transport, and GPU serving. The inference repository owns the server image and operational probes; it contains no product API, application database, user memory, or proprietary domain logic.

```mermaid
flowchart TD
    A[Expert skill or Ruru renderer] --> B[Inference request and server-owned policy]
    B --> C[Model capability / task selection]
    C --> D[Capacity eligibility and shared leases where required]
    D --> E[Provider contract]
    E --> F[OpenAI-compatible HTTP transport]
    E --> G[Ollama provider]
    E --> H[Dummy provider: local tests only]
    F --> I[Separate vLLM container]
    I --> J[Pinned model revision and runtime model cache]
    I --> K[GPU host: recorded RunPod qualification]
    D --> L[Health / circuit / bounded admission]
    I --> M[Structured result]
    M --> N[Ruru validation and product projection]
```

## Selection and safety

Model routing includes request/expert/product policy resolution and capability checks. Capacity services represent backend eligibility, shared leases, health, and circuit state. Postgres-backed capacity tests cover lease recovery and circuit persistence. These mechanisms bound work; they do not establish a published production concurrency limit.

The non-streaming engine applies a bounded provider chain and error-aware failover. Its streaming method delegates to the selected provider and has separate completion/error handling. Do not assume the non-streaming failover loop applies after stream bytes have already been emitted. Ruru rendering applies stricter model/decoding and structured-result policies than a generic chat request.

Dummy responses are useful for isolated tests. Production Ruru validation rejects dummy fallback so an unavailable live renderer cannot be presented as a successful real answer. Provider timeouts, invalid output, and overload must remain distinguishable operational categories even when product errors are redacted.

## Serving infrastructure

The inspected inference image extends a pinned official vLLM OpenAI server. Its entrypoint validates configuration and builds an argument array rather than evaluating arbitrary shell text. Model weights are downloaded at runtime into a mounted cache. The current repository requires immutable model revisions; image publication uses version/SHA paths.

The inspected image retains its upstream root runtime; non-root GPU operation is not claimed. Network isolation, authentication, TLS termination, and resource policy belong to the deployment boundary. KalRu's CPU application image has a separate non-root runtime contract.

Health, model discovery, generic smoke, and bounded benchmark CLIs exist. Tests exercise command construction and HTTP behavior without requiring a GPU. The infrastructure README initially labels model choice unqualified; later core records describe bounded Qwen3-8B/vLLM RunPod qualification. The latter is historical qualification evidence, not proof that a GPU is currently running or that every model is qualified.

## Deferred extensions

RunPod Serverless and alternate GPU hosts are deployment extensions. No provider-specific SDK belongs inside the reusable core image solely to support those plans. Cold starts, autoscaling, target GPU behavior, and real workload capacity require separate measurements. No fabricated latency, throughput, quality, cost, or uptime metrics are published here.

The public example uses an [offline provider protocol](../examples/reference_runtime/runtime.py), not vLLM or an external LLM. Its tests verify runtime behavior independently of serving infrastructure.
