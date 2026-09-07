from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
V1 = Path(__file__).resolve().parent
OUTPUT = V1 / "AI-WORK-AUTOPSY-V1.md"

INPUTS = [
    V1 / "00-we-used-ai-to-write-about-ai.md",
    V1 / "01-prompt-is-too-small.md",
    V1 / "02-framework-we-wanted-to-be-true.md",
    V1 / "03-configuration-is-a-hypothesis.md",
    V1 / "04-having-information-is-not-using-it.md",
    V1 / "05-verification-is-not-a-magic-second-opinion.md",
    V1 / "06-success-can-answer-wrong-question.md",
    V1 / "07-what-survived-the-autopsy.md",
    V1 / "08-autopsying-the-autopsy.md",
    V1 / "09-what-we-still-do-not-know.md",
    V1 / "10-inspect-the-body.md",
]

HEADER = """# AI Work Autopsy

## What Breaks When AI-Assisted Work Outgrows the Prompt

**John Crafts**  
Repository-backed practitioner report  
**V1 / EDIT-0003**  
https://github.com/Artsen/ai-work-autopsy
"""

FOOTER = """# References

See [`REFERENCES.md`](REFERENCES.md) for the reader-facing bibliography and links into the canonical source ledger.
"""

SEPARATOR = "\n\n---\n\n"


def normalized_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n").rstrip() + "\n"


def render() -> str:
    parts = [HEADER.rstrip()]
    for path in INPUTS:
        if not path.exists():
            raise FileNotFoundError(path)
        parts.append(normalized_text(path).rstrip())
    parts.append(FOOTER.rstrip())
    return SEPARATOR.join(parts).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    expected = render()

    if args.check:
        if not OUTPUT.exists():
            print(f"missing assembled manuscript: {OUTPUT}", file=sys.stderr)
            return 1
        actual = normalized_text(OUTPUT)
        if actual != expected:
            print("V1 assembled manuscript is stale or non-reproducible", file=sys.stderr)
            return 1
        print("V1 assembled manuscript reproducible: 11 sections + references pointer")
        return 0

    OUTPUT.write_text(expected, encoding="utf-8", newline="\n")
    print(f"wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
