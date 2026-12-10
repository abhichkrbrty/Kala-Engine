# Deployment boundaries and operational evidence

[Inference](inference.md) · [Reliability](reliability.md)

This document describes inspected implementation and recorded topology. It intentionally excludes hostnames, IP addresses, credentials, private image locations, database URLs, ingress ports, and account configuration. It is not a runnable private deployment recipe.

```mermaid
flowchart TD
    A[Browser] --> B[Web / trusted BFF host]
    B --> C[KalRu CPU application container]
    subgraph CPU[Application infrastructure boundary]
        C --> D[PostgreSQL durable product and runtime state]
        C --> E[Redis limits and coordination]
        C --> F[Installed deterministic package wheel]
    end
    C -->|Authenticated HTTP| G[vLLM GPU container]
    subgraph GPU[Separate inference host]
        G --> H[Pinned model revision]
        H --> I[Runtime model cache volume]
    end
    J[GitHub Actions build and test] --> K[Immutable image artifacts]
    K -.->|Release procedure| C
    K -.->|Release procedure| G
    L[Optional Qdrant backend] -.-> C
```

Solid runtime boundaries are supported by source/configuration. Release arrows are procedures, not evidence that this snapshot is deployed. The web hosting target, CPU host, and GPU host have separate provisioning and lifecycle requirements.

## What is implemented

The CPU repository has Docker/Compose development and production paths, validation scripts, Postgres schema tooling, and health/smoke surfaces. The deterministic package is staged as a wheel into the application build; production does not depend on a sibling checkout or private Git install inside Docker. The CPU image has a non-root runtime contract.

The inference repository defines a thin pinned vLLM image, runtime model cache, validated entrypoint, CI, and manual/version-triggered GHCR publication. The inspected GPU base image retains its root runtime. It does not embed model weights or application business logic.

Configuration separates core state, Ruru product repositories, vector backend, rate limiting, and inference settings. Production Ruru requires durable repositories and shared coordination. Qdrant is optional and absent from the immediate inspected deployment profile. The web manifest and configuration contain Vercel integration; this is a target/integration fact, not proof of a current public deployment.

## What was recorded historically

July core records describe deterministic backend deployment on DigitalOcean, persistence continuity across restarts, authentication checks, and live inference qualification against RunPod-hosted vLLM. Later core records accept bounded Ruru engineering qualification, including conversation and recovery behavior. The inference repository's original README is older and more conservative about initial model qualification.

No server was contacted, inference pod started, account changed, schema migrated, or private deployment modified during this public reconstruction. Current online status is unknown.

## What remains gated

The August closed-beta infrastructure document records preflight completion **without deployment**. The release checklist leaves hosting/account provisioning, secrets, schema reconciliation, dependency clearance, approved policies, final smoke and restore actions open. An earlier component deployment does not mean the later complete application was released.

Private records also retain unresolved domain-dependency licensing/clearance gates and private package licensing decisions. This is reported as an implementation release limitation, not a legal determination. No private package, calculation dependency, model weight, or deployment artifact is distributed in this showcase.

## Operational release criteria

A real release should pin source, application image, deterministic wheel, model revision, and inference image. Validate required configuration and target schema before switching traffic. Verify dependency health, authenticated product smoke, canonical history, persistence continuity, failure projection, and rollback compatibility.

Keep server-to-server credentials out of browsers and builds. Restrict database, Redis, inference, and admin exposure at the network boundary. Retain prior immutable artifacts and verify backups with an isolated restore. Those procedures are supported by runbooks; this audit does not claim they have all been executed for a current release.

The [public reference](../examples/reference_runtime/README.md) is local-only and needs no deployment or paid infrastructure.
