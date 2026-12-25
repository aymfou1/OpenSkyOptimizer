#!/usr/bin/env python3
"""Lightweight repository checks; deliberately uses only Python's standard library."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "ROADMAP.md",
    "CHANGELOG.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "docs/QUICKSTART.md",
    "docs/ARCHITECTURE.md",
    "docs/TROUBLESHOOTING.md",
]

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)

for relative in REQUIRED:
    path = ROOT / relative
    if not path.is_file() or path.stat().st_size == 0:
        fail(f"missing or empty required file: {relative}")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for target in ("ROADMAP.md", "CHANGELOG.md", "docs/QUICKSTART.md"):
    if target not in readme:
        fail(f"README.md does not link/reference {target}")

version_file = ROOT / "VERSION.txt"
if version_file.exists():
    version_text = version_file.read_text(encoding="utf-8")
    if "3.2.0" not in version_text:
        fail("VERSION.txt does not identify version 3.2.0")

# Check local Markdown links only; remote provider links are intentionally not
# fetched because CI should not fail when an external service is unavailable.
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_path = (md.parent / target.split("#", 1)[0]).resolve()
        if target.split("#", 1)[0] and not target_path.exists():
            fail(f"broken local Markdown link in {md.relative_to(ROOT)}: {target}")

print(f"PASS: {len(REQUIRED)} required project files found.")
print("PASS: README links to roadmap, changelog, and quick start.")
print("PASS: local Markdown links and version marker are consistent.")
