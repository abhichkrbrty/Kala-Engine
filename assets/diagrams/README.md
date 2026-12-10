# Architecture diagrams

[Repository overview](../../README.md) · [Architecture](../../docs/architecture.md)

All diagrams describe implementation boundaries verified during the source audit. Solid arrows indicate implemented relationships; dotted arrows indicate an optional integration or release procedure. They do not establish that a current deployment is running.

| View | Mermaid source | Rendered in context |
| --- | --- | --- |
| System architecture | [system-architecture.mmd](system-architecture.mmd) | [README](../../README.md) and [architecture](../../docs/architecture.md) |
| Request execution | [request-sequence.mmd](request-sequence.mmd) | [Request lifecycle](../../docs/request-lifecycle.md) |
| Expert routing | [expert-routing.mmd](expert-routing.mmd) | [Orchestration](../../docs/orchestration.md) |
| Memory lifecycle | [memory-lifecycle.mmd](memory-lifecycle.mmd) | [Memory and context](../../docs/memory-and-context.md) |
| Inference | [inference.mmd](inference.mmd) | [Inference](../../docs/inference.md) |
| Application integration | [application-integration.mmd](application-integration.mmd) | [API design](../../docs/api-design.md) |
| Infrastructure topology | [deployment.mmd](deployment.mmd) | [Deployment and evidence limits](../../docs/deployment.md) |
| Recovery | [recovery.mmd](recovery.mmd) | [Reliability](../../docs/reliability.md) |

The overview uses a [compact SVG layout generator](../../tools/build_overview.py) with the same verified boundaries as the detailed Mermaid source. It has committed [light](../architecture/system-light.svg) and [dark](../architecture/system-dark.svg) SVGs with explicit theme colors and no external fonts or linked assets. GitHub's README selects by preferred color scheme; the architecture page uses the self-contained light SVG, which remains legible on either surrounding background. Other views render through GitHub Mermaid fences and were also validated in both themes.

Keep source and corresponding inline Mermaid synchronized. The [manifest](../../tools/diagrams.json) and repository checker verify equivalence. [Rendering instructions](../../tools/README.md).
