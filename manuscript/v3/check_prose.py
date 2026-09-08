#!/usr/bin/env python3
"""Diagnostic prose-rhythm check for the V3/V3.1 manuscript workbench.

This is intentionally an editorial heuristic, not a correctness test. It helps catch
exactly the failure the author flagged in V2/V3 discovery prose: long runs of normal
reader-facing paragraphs that each contain only one sentence.

The script ignores headings, lists, block quotes, code blocks, horizontal rules,
workbench metadata, and draft-support appendices. Short one-sentence paragraphs
(< 12 words) are treated as possible deliberate punchline/reversal candidates rather
than automatic violations. Longer one-sentence paragraphs are reported so an editor
can decide whether they earn the break.

By default the script now inspects the current assembled V3.1 reader candidate. Paths
may be supplied explicitly to inspect chapter fragments or older frozen artifacts.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_FILES = ["AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v0.md"]

SENTENCE_END = re.compile(r"[.!?](?:[\"'”’)*\]]+)?(?=\s|$)")
WORD = re.compile(r"\b[\w'’-]+\b")


def visible_body(text: str) -> str:
    for marker in ("## Draft support /", "## Editorial notes"):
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


def resolve_paths(names: list[str]) -> list[Path]:
    resolved = []
    for name in names:
        path = Path(name)
        if not path.is_absolute():
            candidate = ROOT / path
            path = candidate if candidate.exists() else path
        if not path.exists():
            raise FileNotFoundError(f"Manuscript path does not exist: {name}")
        resolved.append(path)
    return resolved


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "paths",
        nargs="*",
        help="Manuscript/chapter paths. Defaults to the assembled V3.1 reader candidate.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit nonzero if any file has a run of 3+ long one-sentence prose paragraphs.",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Print the long one-sentence paragraphs, not just counts/runs.",
    )
    args = parser.parse_args()

    names = args.paths or DEFAULT_FILES
    paths = resolve_paths(names)

    failed = False
    total_paragraphs = 0
    total_long_single = 0

    for path in paths:
        result = analyze(path)
        total_paragraphs += result["paragraphs"]
        total_long_single += len(result["long_single"])
        ratio = (
            len(result["long_single"]) / result["paragraphs"]
            if result["paragraphs"]
            else 0.0
        )
        try:
            label = path.relative_to(ROOT)
        except ValueError:
            label = path
        print(
            f"{label}: paragraphs={result['paragraphs']} "
            f"long_one_sentence={len(result['long_single'])} "
            f"ratio={ratio:.1%} stacked_runs={result['runs']}"
        )
        if args.show:
            for number, paragraph in result["long_single"]:
                print(f"  P{number}: {paragraph}")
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
