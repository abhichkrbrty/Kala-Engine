# Security and public disclosure boundaries

[Security reporting](../SECURITY.md) · [Publication audit](publication-audit.md)

Security mechanisms were inspected in source and tests. This is not a penetration test, a compliance certification, or a claim that all deployment risks are eliminated.

## Identity and least privilege

The web BFF resolves session identity and signs a server-to-server principal assertion. KalRu uses constant-time signature comparison and scoped API authentication. The browser cannot establish its own trusted identity through a body/query user ID. Product APIs and admin/control-plane APIs have separate access rules.

The principal assertion binds identity fields but has no per-message freshness/expiry contract of its own. It relies on the trusted BFF, protected secrets, network controls and TLS. Idempotency prevents duplicate logical execution; it is not a replacement for transport protection or end-user session security.

The current uncommitted web owner gate fails closed for missing/malformed configuration and denies non-owner access. Mobile sessions are stored as hashes and support explicit revocation. Auth.js browser-cookie lifecycle is separate; individual browser-session revocation is not established by the mobile work. These later local changes are not claimed deployed.

## Sensitive data flow

Profiles, conversation text, structured personal context, derived artifacts, and source bundles are sensitive. Product projections expose narrow fields. Normal operational events should contain bounded identifiers/categories and one-way references, not raw prompts, profile values, provider payloads, source graphs, credentials, or model chain-of-thought.

Redis key construction avoids embedding raw identity or message content in counter keys. The product rejects dummy inference fallback in deployed configuration. BFF responses carrying private JSON or SSE are marked non-cacheable. Ownership and scope must be checked in server entry points even when UI navigation already restricts access.

## Public repository boundary

Only independently written documentation, diagrams, tooling, tests, and synthetic reference code are published here. Excluded material includes private source, prompts, domain rules/calculation algorithms, real profile/user data, internal endpoints, database configuration, environment files, private deployment manifests, raw logs, and account/device screenshots.

The old public diagram was visually reviewed and replaced for architectural accuracy. Existing history is preserved and scanned rather than rewritten. No screenshots are included because the available web assets were template artwork or unverified artifacts, not suitable evidence of a sanitized current product session.

## Known operational work

Dependency clearance, ingress/TLS configuration, secret rotation, backup verification, deployment retention, and self-service data-rights coverage remain release responsibilities. Optional vector retrieval requires its own isolation policy. HMAC assertions, API keys, and safe logging do not by themselves provide a full zero-trust or multi-tenant security certification.

The runnable example accepts an already trusted fixture principal, has no HTTP listener, and uses synthetic data. It intentionally supplies no login bypass, production credential setup, or public-service security claim. Its explicit safe-retry exception must only be used when a provider can assert no external side effect occurred.
