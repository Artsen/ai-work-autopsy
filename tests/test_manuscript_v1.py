from __future__ import annotations

import importlib.util
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
V1 = ROOT / "manuscript" / "v1"

V0_INPUTS = [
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

V1_INPUTS = [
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

WORD_RE = re.compile(r"\b[\w'-]+\b", re.UNICODE)


def load_builder():
    spec = importlib.util.spec_from_file_location("manuscript_v1_builder", V1 / "build_manuscript.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def normalized(path: Path) -> str:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return text.rstrip() + "\n"


def metrics(paths: list[Path]) -> tuple[int, int, int]:
    text = "\n".join(normalized(path) for path in paths)
    return len(WORD_RE.findall(text)), len(text.splitlines()), len(text.encode("utf-8"))


class ManuscriptV1Tests(unittest.TestCase):
    def test_assembled_manuscript_matches_deterministic_builder(self):
        builder = load_builder()
        actual = normalized(V1 / "AI-WORK-AUTOPSY-V1.md")
        self.assertEqual(builder.render(), actual)

    def test_v1_reader_contract_and_navigation(self):
        assembled = normalized(V1 / "AI-WORK-AUTOPSY-V1.md")
        self.assertIn("**John Crafts**", assembled)
        self.assertIn("**V1 / EDIT-0003**", assembled)
        self.assertIn("https://github.com/Artsen/ai-work-autopsy", assembled)
        self.assertIn("# 10. Inspect the body", assembled)
        self.assertTrue((V1 / "REFERENCES.md").exists())

    def test_v1_is_materially_shorter_than_v0(self):
        v0_words, v0_lines, v0_bytes = metrics(V0_INPUTS)
        v1_words, v1_lines, v1_bytes = metrics(V1_INPUTS)
        word_reduction = 1 - (v1_words / v0_words)
        print(
            "V1_METRICS "
            f"v0_words={v0_words} v1_words={v1_words} word_reduction={word_reduction:.4f} "
            f"v0_lines={v0_lines} v1_lines={v1_lines} "
            f"v0_bytes={v0_bytes} v1_bytes={v1_bytes}"
        )
        self.assertLess(v1_words, v0_words)
        self.assertGreater(word_reduction, 0.10)


if __name__ == "__main__":
    unittest.main()
