#!/usr/bin/env python3
"""Build the V3 reader artifact from the current chapter workbench.

The chapter files intentionally retain editor-only support notes while structure is
moving. This builder removes those notes and the per-file workbench metadata so the
assembled artifact can be read as a book rather than as ten editing documents.
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "AI-WORK-AUTOPSY-V3-DRAFT.md"
FILES = [
    "OPENING-SKETCH-v0.md",
    "01-THE-TURN-WAS-BIGGER-THAN-THE-MESSAGE-v0.md",
    "02-ANOTHER-AI-IS-NOT-ANOTHER-DEFENSE-v0.md",
    "03-GIT-KNEW-MORE-THAN-THE-HANDOFF-v0.md",
    "04-HUMAN-PLUS-AI-IS-NOT-A-TREATMENT-v0.md",
    "05-WE-FIRED-THE-FRAMEWORK-v0.md",
    "06-BETTER-AT-WHAT-EXACTLY-v0.md",
    "07-DID-THE-AUTOPSY-EARN-ITS-KEEP-v0.md",
    "08-WHAT-I-WOULD-ACTUALLY-DO-v0.md",
    "09-SO-WHAT-THE-HELL-DID-WE-LEARN-v0.md",
]


def clean(text: str, *, first: bool) -> str:
    marker = "## Draft support /"
    if marker in text:
        text = text.split(marker, 1)[0]

    lines = text.strip().splitlines()
    cleaned = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("*V3 "):
            continue
        if first and stripped.startswith("## Opening sketch"):
            continue
        cleaned.append(line)

    text = "\n".join(cleaned).strip()

    if not first:
        # Every chapter already begins with one H1. Keep it as the chapter heading.
        return text

    # The opening owns the document title.
    return text


def build() -> str:
    sections = []
    for i, name in enumerate(FILES):
        path = ROOT / name
        sections.append(clean(path.read_text(encoding="utf-8"), first=i == 0))
    return "\n\n---\n\n".join(sections).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="Do not write; fail if the committed assembled artifact differs from a fresh build.",
    )
    args = parser.parse_args()

    rendered = build()
    if args.check:
        if not OUTPUT.exists():
            print(f"FAIL: missing {OUTPUT.name}")
            return 1
        existing = OUTPUT.read_text(encoding="utf-8")
        if existing != rendered:
            print(f"FAIL: {OUTPUT.name} is out of date; run build_reader.py")
            return 1
        print(f"OK: {OUTPUT.name} is current")
        return 0

    OUTPUT.write_text(rendered, encoding="utf-8")
    print(f"Wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
