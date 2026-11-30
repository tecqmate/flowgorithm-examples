#!/usr/bin/env python3
"""Basic repository validation for Flowgorithm Examples.

Checks:
- required files/folders exist
- .fprg files are valid XML and contain Main
- each .fprg has matching .png
- markdown local links resolve
- status.md exists and contains key sections
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "status.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "examples/README.md",
    "examples/01-beginner/README.md",
    "examples/02-intermediate/README.md",
    "examples/03-advanced/README.md",
    "examples/04-tricky/README.md",
    "knowledge-base/README.md",
    "user-guide/README.md",
    "blog/README.md",
    "tests/runtime-test-matrix.md",
]
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")

    fprgs = sorted(ROOT.glob("examples/**/*.fprg"))
    if not fprgs:
        errors.append("no .fprg files found under examples/")

    for f in fprgs:
        rel = f.relative_to(ROOT).as_posix()
        try:
            tree = ET.parse(f)
            root = tree.getroot()
            if root.tag != "flowgorithm":
                errors.append(f"{rel}: root tag is {root.tag!r}, expected 'flowgorithm'")
            funcs = [fn.attrib.get("name") for fn in root.findall("function")]
            if "Main" not in funcs:
                errors.append(f"{rel}: missing Main function")
        except Exception as e:  # noqa: BLE001
            errors.append(f"{rel}: XML parse error: {e}")
        png = f.with_suffix(".png")
        if not png.exists():
            errors.append(f"{rel}: missing screenshot {png.relative_to(ROOT).as_posix()}")

    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="replace")
        for raw in LINK_RE.findall(text):
            link = raw.strip()
            if not link or link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link = link.split("#", 1)[0]
            if not link:
                continue
            target = (md.parent / link).resolve()
            if not target.exists():
                errors.append(f"{md.relative_to(ROOT).as_posix()}: broken link -> {raw}")

    status = ROOT / "status.md"
    if status.exists():
        stext = status.read_text(encoding="utf-8", errors="replace")
        for marker in ["## Goals", "## Content Status", "## Verification", "## Session Log"]:
            if marker not in stext:
                errors.append(f"status.md missing section: {marker}")

    if errors:
        print(f"FAILED: {len(errors)} issue(s)")
        for e in errors:
            print(f"- {e}")
        return 1

    print(f"OK: {len(fprgs)} .fprg files validated; docs/links/screenshots checked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
