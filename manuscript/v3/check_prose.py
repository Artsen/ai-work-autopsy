#!/usr/bin/env python3
"""Diagnostic prose-rhythm check for the V3 manuscript workbench.

This is intentionally an editorial heuristic, not a correctness test. It helps catch
exactly the failure the author flagged in V2/V3 discovery prose: long runs of normal
reader-facing paragraphs that each contain only one sentence.

The script ignores headings, lists, block quotes, code blocks, horizontal rules,
workbench metadata, and the draft-support appendix. Short one-sentence paragraphs
(< 12 words) are treated as intentional punchline/reversal candidates rather than
violations. Longer one-sentence paragraphs are reported so an editor can decide
whether they earn the break.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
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

SENTENCE_END = re.compile(r"[.!?](?:[\"'”’)*\]]+)?(?=\s|$)")
WORD = re.compile(r"\b[\w'’-]+\b")


def visible_body(text: str) -> str:
    marker = "## Draft support /"
    if marker in text:
        text = text.split(marker, 1)[0]
    return text


def prose_paragraphs(text: str):
    paragraphs = []
    current = []
    in_code = False

    def flush():
        nonlocal current
        if current:
            paragraph = " ".join(line.strip() for line in current).strip()
            if paragraph:
                paragraphs.append(paragraph)
            current = []

    for raw in visible_body(text).splitlines():
        line = raw.rstrip()
        stripped = line.strip()

        if stripped.startswith("```"):
            flush()
            in_code = not in_code
            continue
        if in_code:
            continue
        if not stripped:
            flush()
            continue
        if stripped.startswith("#"):
            flush()
            continue
        if stripped.startswith(">"):
            flush()
            continue
        if stripped.startswith(("- ", "* ")) or re.match(r"^\d+\.\s", stripped):
            flush()
            continue
        if stripped == "---":
            flush()
            continue
        if stripped.startswith("*V3 "):
            flush()
            continue

        current.append(stripped)

    flush()
    return paragraphs


def sentence_count(paragraph: str) -> int:
    count = len(SENTENCE_END.findall(paragraph))
    return max(1, count)


def word_count(paragraph: str) -> int:
    return len(WORD.findall(paragraph))


def analyze(path: Path):
    paragraphs = prose_paragraphs(path.read_text(encoding="utf-8"))
    sentence_counts = [sentence_count(p) for p in paragraphs]
    long_single = [
        (i + 1, p)
        for i, (p, count) in enumerate(zip(paragraphs, sentence_counts))
        if count == 1 and word_count(p) >= 12
    ]

    runs = []
    start = None
    for i, (p, count) in enumerate(zip(paragraphs, sentence_counts)):
        flagged = count == 1 and word_count(p) >= 12
        if flagged and start is None:
            start = i
        if not flagged and start is not None:
            if i - start >= 3:
                runs.append((start + 1, i))
            start = None
    if start is not None and len(paragraphs) - start >= 3:
        runs.append((start + 1, len(paragraphs)))

    return {
        "paragraphs": len(paragraphs),
        "long_single": long_single,
        "runs": runs,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit nonzero if any chapter has a run of 3+ long one-sentence prose paragraphs.",
    )
    args = parser.parse_args()

    failed = False
    total_paragraphs = 0
    total_long_single = 0

    for name in FILES:
        path = ROOT / name
        result = analyze(path)
        total_paragraphs += result["paragraphs"]
        total_long_single += len(result["long_single"])
        ratio = (
            len(result["long_single"]) / result["paragraphs"]
            if result["paragraphs"]
            else 0.0
        )
        print(
            f"{name}: paragraphs={result['paragraphs']} "
            f"long_one_sentence={len(result['long_single'])} "
            f"ratio={ratio:.1%} stacked_runs={result['runs']}"
        )
        if result["runs"]:
            failed = True

    total_ratio = total_long_single / total_paragraphs if total_paragraphs else 0.0
    print(
        f"TOTAL: paragraphs={total_paragraphs} long_one_sentence={total_long_single} "
        f"ratio={total_ratio:.1%}"
    )

    if args.check and failed:
        print("FAIL: found at least one run of 3+ long one-sentence prose paragraphs.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
