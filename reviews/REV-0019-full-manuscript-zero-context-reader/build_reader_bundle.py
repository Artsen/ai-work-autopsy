from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
REVIEW_DIR = Path(__file__).resolve().parent
OUTPUT = REVIEW_DIR / "reader-bundle-v1.md"

INPUTS = [
    ROOT / "manuscript/drafts/00-we-used-ai-to-write-about-ai-v0.md",
    ROOT / "manuscript/drafts/01-prompt-is-the-wrong-unit-v0.md",
    ROOT / "manuscript/drafts/02-framework-we-wanted-to-be-true-v0.md",
    ROOT / "manuscript/drafts/03-configuration-is-a-hypothesis-v0.md",
    ROOT / "manuscript/drafts/04-having-information-is-not-using-it-v0.md",
    ROOT / "manuscript/drafts/05-verification-is-not-a-magic-second-opinion-v0.md",
    ROOT / "manuscript/drafts/06-success-can-answer-wrong-question-v0.md",
    ROOT / "manuscript/drafts/07-what-survived-the-autopsy-v0.md",
    ROOT / "manuscript/drafts/08-autopsying-the-autopsy-v0.md",
    ROOT / "manuscript/drafts/09-what-we-still-do-not-know-v0.md",
    ROOT / "manuscript/drafts/10-inspect-the-body-v0.md",
]

HEADER = """# REV-0019 full-manuscript reader bundle\n\nThis packet contains the complete current reader-facing draft (Sections 0 through 10) of a practitioner report about AI-assisted knowledge work.\n\nEvaluate the manuscript actually visible below as a fresh reader. Do not assume hidden appendices, claim ledgers, repository history, producer notes, or later chapters will repair problems. The manuscript may point to repository receipts, but those receipts are not included in this zero-context reading condition.\n\nThe sections below are reproduced from the committed manuscript drafts in manuscript order.\n"""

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
            print("REV-0019 reader bundle is stale or non-reproducible", file=sys.stderr)
            return 1
        print("REV-0019 reader bundle reproducible: 11 manuscript sections")
        return 0

    OUTPUT.write_text(expected, encoding="utf-8", newline="\n")
    print(f"wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
