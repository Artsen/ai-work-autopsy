"""Rebuild the reader scoreboard from public notes. No dependencies or network."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re
import subprocess

START = "<!-- reader-scoreboard:start -->"
END = "<!-- reader-scoreboard:end -->"
WAITING = "We’ll post the first results when five notes have merged."
CLOSING = re.compile(
    r"\b(?:close[sd]?|fix(?:es|ed)?|resolve[sd]?)\b:?\s+"
    r"(?:(?:artsen/ai-work-autopsy)?#|https?://github\.com/artsen/ai-work-autopsy/issues/)72\b",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Note:
    correct: bool | None
    keep_reading: bool | None


def choice(text, label, allowed):
    values = re.findall(r"^\*\*" + re.escape(label) + r"\*\*[ \t]+(.+)$", text, re.M)
    if len(values) != 1 or values[0].strip().lower() not in allowed:
        raise ValueError(f"Keep one choice for '{label}' on the same line ({', '.join(allowed)}).")
    return values[0].strip().lower()


def parse_note(text):
    status = choice(text, "Status", ("signed", "unsigned"))
    if status == "unsigned":
        return Note(None, None)
    keep = choice(text, "Would you keep reading?", ("yes", "no"))
    guess = choice(text, "Was the guess right?", ("yes", "no", "n/a"))
    # The reader judges paragraph boundaries. Catch a contradictory full read
    # when the reader uses the wording from the template.
    answer = text.partition("**Where did you stop or start skimming?**")[2]
    answer = answer.partition("**What didn’t you believe?**")[0]
    if guess == "yes" and re.search(r"(?im)^[ \t>“\x22]*I read it all[.!\x22” \t]*$", answer):
        raise ValueError("Reading it all is a miss. Choose no for the guess.")
    return Note(None if guess == "n/a" else guess == "yes", keep == "yes")


def collect(folder):
    notes = {}
    for path in sorted(folder.glob("*.md")):
        if path.name in {"README.md", "TEMPLATE.md"}:
            continue
        key = path.stem.lower()
        if path.is_symlink() or not path.is_file() or key in notes:
            raise ValueError(f"Expected a single regular file per reader: {path.name}")
        try:
            notes[key] = parse_note(path.read_text(encoding="utf-8"))
        except ValueError as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
    return list(notes.values())


def ratio(values):
    scored = [v for v in values if v is not None]
    return f"{sum(scored)} of {len(scored)}" if scored else "—"


def render(notes):
    if len(notes) < 5:
        return WAITING
    return "\n".join([
        "| Reader notes | Total |",
        "| --- | ---: |",
        f"| Notes merged | {len(notes)} |",
        f"| Guesses right | {ratio(n.correct for n in notes)} |",
        f"| Would keep reading | {ratio(n.keep_reading for n in notes)} |",
    ])


def update(folder, write=False):
    board = render(collect(folder))
    path = folder / "README.md"
    if path.is_symlink():
        raise ValueError("Expected a regular reader guide.")
    original = path.read_bytes().decode("utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError("Expected one ordered pair of reader scoreboard markers.")
    revised = original.split(START)[0] + START + "\n" + board + "\n" + END + original.split(END)[1]
    if write and revised != original:
        path.write_bytes(revised.encode("utf-8"))
    return board


def check_references(pr):
    commits = subprocess.check_output(
        ["git", "log", "--format=%B", f"{pr['base']['sha']}..{pr['head']['sha']}", "--"],
        encoding="utf-8", errors="replace",
    )
    if any(CLOSING.search(value or "") for value in (pr["title"], pr["body"], commits)):
        raise ValueError("Use 'Refs #72' in the PR and commits so the challenge stays open.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Refresh the reader guide in place.")
    parser.add_argument("--event", type=Path, help="Check PR and commit references using a GitHub event.")
    args = parser.parse_args()
    if args.event:
        check_references(json.loads(args.event.read_text(encoding="utf-8"))["pull_request"])
    print(update(Path(__file__).resolve().parents[1] / "reader-notes", args.write))
