"""Offline checks for links, anchors, disclosure boundaries and SVG structure."""

from __future__ import annotations

import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def public_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT, check=True, capture_output=True,
    )
    return sorted({ROOT / p.decode() for p in result.stdout.split(b"\0") if p and (ROOT / p.decode()).is_file()})


def check(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in files:
        relative = path.relative_to(ROOT)
        if path.name.startswith(".env") or path.suffix in {".sqlite3", ".pem", ".key", ".pyc"}:
            errors.append(f"Forbidden public file type: {relative}")
        if path.suffix in {".png", ".jpg", ".jpeg", ".webp"}:
            errors.append(f"Raster asset needs a separate disclosure review: {relative}")
        try:
            content = path.read_text()
        except UnicodeDecodeError:
            errors.append(f"Unexpected binary file: {relative}")
            continue
        # The checker's own patterns use split literals to avoid matching themselves.
        forbidden = [r"/" + r"Users/[^\s]+", r"/" + r"home/[^\s]+",
                     r"-----BEGIN " + r"(?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
                     r"https?://" + r"(?:10\.|192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.)"]
        for pattern in forbidden:
            if re.search(pattern, content):
                errors.append(f"Possible private path, endpoint or key in {relative}")
        if path.suffix == ".md":
            errors.extend(check_links(path, content))
        if path.suffix == ".svg":
            try:
                tree = ET.fromstring(content)
                if not tree.tag.endswith("svg") or "viewBox" not in tree.attrib:
                    errors.append(f"Invalid SVG root: {relative}")
                for element in tree.iter():
                    if element.tag.split("}")[-1] in {"script", "foreignObject"}:
                        errors.append(f"Active/HTML SVG content: {relative}")
                    for key, value in element.attrib.items():
                        if key.lower().startswith("on") or (key.endswith("href") and not value.startswith("#")):
                            errors.append(f"Active/external SVG attribute: {relative}")
            except ET.ParseError:
                errors.append(f"Unparseable SVG: {relative}")
    import json
    for entry in json.loads((ROOT / "tools/diagrams.json").read_text()):
        source = ROOT / entry["source"]
        if not source.is_file():
            errors.append(f"Missing diagram: {entry['source']}")
        elif entry["markdown"]:
            text = (ROOT / entry["markdown"]).read_text()
            diagrams = re.findall(r"```mermaid\n(.*?)\n```", text, re.S)
            if source.read_text().strip() not in [s.strip() for s in diagrams]:
                errors.append(f"Diagram/document mismatch: {entry['source']}")
    return errors


def anchors(path: Path) -> set[str]:
    found: set[str] = set(re.findall(r'\bid=["\']([^"\']+)["\']', path.read_text()))
    seen: dict[str, int] = {}
    for line in path.read_text().splitlines():
        if not re.match(r"^#{1,6}\s", line):
            continue
        heading = re.sub(r"^#{1,6}\s+", "", line).strip().lower()
        heading = re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")
        number = seen.get(heading, 0)
        seen[heading] = number + 1
        found.add(f"{heading}-{number}" if number else heading)
    return found


def check_links(path: Path, content: str) -> list[str]:
    errors: list[str] = []
    # Our documents use inline Markdown links and explicit HTML image attributes.
    links = re.findall(r"!?\[[^\]]*\]\(([^\s)]+)\)", content)
    links += re.findall(r'(?:src|srcset|href)="([^\"]+)"', content)
    for link in links:
        if link.startswith(("https://", "http://", "mailto:")):
            continue
        target, _, fragment = unquote(link).partition("#")
        destination = (path.parent / target).resolve() if target else path
        if not destination.is_relative_to(ROOT):
            errors.append(f"Link escapes repository: {path.relative_to(ROOT)} -> {link}")
        elif not destination.exists():
            errors.append(f"Broken link: {path.relative_to(ROOT)} -> {link}")
        elif fragment and destination.suffix == ".md" and fragment not in anchors(destination):
            errors.append(f"Broken anchor: {path.relative_to(ROOT)} -> {link}")
    return errors


if __name__ == "__main__":
    files = public_files()
    errors = check(files)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        sys.exit(1)
    print(f"PASS: {len(files)} public files; relative links, anchors, diagrams and disclosure/SVG checks")
    print("External link availability and secret scanning are separate checks.")
