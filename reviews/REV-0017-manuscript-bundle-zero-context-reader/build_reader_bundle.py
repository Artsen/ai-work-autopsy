from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
REVIEW_DIR = Path(__file__).resolve().parent
OUTPUT = REVIEW_DIR / "reader-bundle-v1.md"

INPUTS = [
    ROOT / "manuscript/drafts/02-framework-we-wanted-to-be-true-v0.md",
    ROOT / "manuscript/drafts/03-configuration-is-a-hypothesis-v0.md",
    ROOT / "manuscript/drafts/05-verification-is-not-a-magic-second-opinion-v0.md",
    ROOT / "manuscript/drafts/06-success-can-answer-wrong-question-v0.md",
]

HEADER = """# REV-0017 reader bundle\n\nThis packet contains four drafted sections from a larger report. The section numbers intentionally skip: Sections 0, 1, and 4 have not been drafted yet and are not included here. Later sections are also outside this packet.\n\nEvaluate the argument actually visible below. Do not assume omitted sections repair substantive problems you notice. At the same time, distinguish a real argument gap from an ordinary transition or setup that could reasonably belong in an omitted section.\n\nThe four sections below are reproduced from the committed manuscript drafts in manuscript order.\n"""

SEPARATOR = "\n\n---\n\n"


def normalized_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n").rstrip() + "\n"


def render() -> str:
    parts = [HEADER.rstrip()]
    for path in INPUTS:
        if not path.exists():
            raise FileNotFoundError(path)
        parts.append(normalized_text(path).rstrip())
    return SEPARATOR.join(parts).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    expected = render()

    if args.check:
        if not OUTPUT.exists():
            print(f"missing generated bundle: {OUTPUT}", file=sys.stderr)
            return 1
        actual = normalized_text(OUTPUT)
        if actual != expected:
            print("REV-0017 reader bundle is stale or non-reproducible", file=sys.stderr)
            return 1
        print("REV-0017 reader bundle reproducible: 4 manuscript sections")
        return 0

    OUTPUT.write_text(expected, encoding="utf-8", newline="\n")
    print(f"wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
