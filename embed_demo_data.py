#!/usr/bin/env python3
"""Embed prompts and skills into index.html for hosts that block fetch()."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index.html"
START = "<!-- DEMO_DATA_START -->"
END = "<!-- DEMO_DATA_END -->"


def collect_files() -> dict[str, str]:
    files: dict[str, str] = {}
    for path in sorted((ROOT / "prompts").glob("*")):
        if path.is_file():
            files[f"prompts/{path.name}"] = path.read_text(encoding="utf-8")
    manifest = ROOT / "skills" / "manifest.json"
    files["skills/manifest.json"] = manifest.read_text(encoding="utf-8")
    data = json.loads(files["skills/manifest.json"])
    for domain in ("sound", "music", "speech"):
        for name in data.get(domain, []):
            skill = ROOT / "skills" / domain / name
            files[f"skills/{domain}/{name}"] = skill.read_text(encoding="utf-8")
    return files


def main() -> None:
    html = INDEX.read_text(encoding="utf-8")
    if START not in html or END not in html:
        raise SystemExit(f"Missing {START} / {END} markers in index.html")
    payload = json.dumps(collect_files(), ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("<", "\\u003c")
    block = (
        f"{START}\n"
        f"<script>window.__DEMO_FILES__={payload};</script>\n"
        f"{END}"
    )
    before, rest = html.split(START, 1)
    _, after = rest.split(END, 1)
    INDEX.write_text(before + block + after, encoding="utf-8")
    print(f"Embedded {len(collect_files())} files into {INDEX.name}")


if __name__ == "__main__":
    main()
