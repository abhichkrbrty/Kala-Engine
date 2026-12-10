# Public repository validation

[Repository overview](../README.md) · [Audit record](../docs/publication-audit.md)

`check_repository.py` uses only Python's standard library. It verifies repository-relative Markdown/HTML asset links, local heading anchors, diagram/document equivalence, SVG XML and passive-content boundaries, and obvious private paths/endpoints or forbidden files. It inspects tracked and non-ignored untracked public files. External HTTP availability, general secret detection, and human factual/IP review are separate checks.

```sh
python3 tools/check_repository.py
python3 -m unittest discover -s tests -v
```

## Mermaid rendering

Install the pinned tool in a disposable tools directory, not in the application or a private checkout. Node 22 and Chrome/Chromium are sufficient for this validation path. The renderer uses a disposable browser profile and `--no-sandbox` for CI compatibility; render only the trusted diagram sources in this repository.

```sh
PUPPETEER_SKIP_DOWNLOAD=true npm install --prefix /tmp/kalru-render-tools @mermaid-js/mermaid-cli@11.12.0 --no-audit --no-fund --ignore-scripts
MMDC=/tmp/kalru-render-tools/node_modules/.bin/mmdc CHROME_BIN=/path/to/chrome node tools/render_diagrams.mjs
```

Run `python3 tools/build_overview.py` to regenerate the hand-laid-out overview SVGs, or use `--check` to verify they match their layout source. The overview presents the same verified boundaries in a compact layout; its Mermaid counterpart offers a more detailed editable graph. Use the renderer's `--preview` to generate a PNG of that Mermaid graph in the reported temporary directory. Other diagrams remain editable Mermaid fences in the documents. The checker requires each fence to match its `.mmd` source listed in [the manifest](diagrams.json).

## Secret scanning

Use Gitleaks 8.30.1 or a compatible release, downloaded from its official release with its archive checksum verified. The public CI follows that procedure.

```sh
gitleaks git . --log-opts=--all --redact --no-banner
gitleaks dir . --redact --no-banner
```

The directory scan can encounter local generated dependencies if you add them; keep tooling outside this checkout and do not add credentials or private material even to an ignored file here. Reports must remain redacted. A clean scanner result does not establish publication rights or detect every form of personal/confidential data; manual review is still necessary.
