import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import reader_scoreboard as board


def note(guess="yes", keep="yes", stopped="I quit here."):
    return (
        f"**Status** signed\n\n**Where did you stop or start skimming?**\n{stopped}\n"
        f"**What didn’t you believe?** Nothing.\n**Would you keep reading?** {keep}\n"
        f"**Was the guess right?** {guess}\n"
    )


class ReaderScoreboardTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)
        self.guide = self.folder / "README.md"
        self.guide.write_text(f"Before\n{board.START}\n{board.WAITING}\n{board.END}\nAfter\n")
        (self.folder / "TEMPLATE.md").write_text("not a note")

    def add(self, name, text):
        (self.folder / f"{name}.md").write_text(text, encoding="utf-8")

    def test_threshold_edits_deletion_and_idempotence(self):
        original = self.guide.read_bytes()
        for name, data in [
            ("same", note()), ("other", note("no", "no")),
            ("solo", note("n/a")), ("pass", "**Status** unsigned\n"),
        ]:
            self.add(name, data)
            self.assertEqual(board.WAITING, board.update(self.folder, write=True))
            self.assertEqual(original, self.guide.read_bytes())
        self.add("finished", note("no", "yes", "I read it all."))
        preview = board.update(self.folder)
        self.assertEqual(self.guide.read_bytes(), original)
        self.assertIn("| Notes merged | 5 |", preview)
        self.assertIn("| Guesses right | 1 of 3 |", preview)
        self.assertIn("| Would keep reading | 3 of 4 |", preview)
        board.update(self.folder, write=True)
        self.assertEqual(self.guide.read_text(), f"Before\n{board.START}\n{preview}\n{board.END}\nAfter\n")
        first = self.guide.read_bytes()
        board.update(self.folder, write=True)
        self.assertEqual(first, self.guide.read_bytes())
        self.add("other", note("yes", "no"))
        self.assertIn("2 of 3", board.update(self.folder, write=True))
        (self.folder / "other.md").unlink()
        board.update(self.folder, write=True)
        self.assertEqual(original, self.guide.read_bytes())

    def test_no_predictions_and_no_readers(self):
        self.assertIn("| Guesses right | — |", board.render([board.Note(None, True)] * 5))
        self.assertIn("| Would keep reading | — |", board.render([board.Note(None, None)] * 5))

    def test_full_read_cannot_score_as_hit(self):
        with self.assertRaisesRegex(ValueError, "miss"):
            board.parse_note(note(stopped="I read it all."))

    def test_incomplete_or_duplicate_fields_do_not_change_guide(self):
        original = self.guide.read_bytes()
        for text in [note("yes / no"), note() + "**Status** unsigned\n", "unfinished"]:
            self.add("invalid", text)
            with self.assertRaises(ValueError):
                board.update(self.folder, write=True)
            self.assertEqual(original, self.guide.read_bytes())

    def test_duplicate_reader_name_and_symlink(self):
        self.add("Reader", note())
        self.add("reader", note())
        if len(list(self.folder.glob("*eader.md"))) == 2:
            with self.assertRaises(ValueError):
                board.collect(self.folder)
        (self.folder / "reader.md").unlink()
        (self.folder / "link.md").symlink_to(self.guide)
        with self.assertRaises(ValueError):
            board.collect(self.folder)

    def test_broken_markers_fail_closed(self):
        for content in ["no markers", board.END + board.START, board.START * 2 + board.END]:
            self.guide.write_text(content)
            with self.assertRaises(ValueError):
                board.update(self.folder, write=True)
            self.assertEqual(content, self.guide.read_text())

    def test_real_template_fields(self):
        path = Path(__file__).resolve().parents[1] / "reader-notes" / "TEMPLATE.md"
        text = path.read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            board.parse_note(text)
        text = text.replace("signed / unsigned", "signed").replace("yes / no / n/a", "no")
        self.assertEqual(board.parse_note(text.replace("yes / no", "yes")), board.Note(False, True))

    @patch("tools.reader_scoreboard.subprocess.check_output", return_value="Refs #72")
    def test_protect_shared_issue_in_pr_and_commits(self, log):
        pr = dict(base={"sha": "a"}, head={"sha": "b"}, title="Note", body="Refs #72")
        board.check_references(pr)
        for text in ["fixes #72", "CLOSES: Artsen/ai-work-autopsy#72",
                     "resolved https://github.com/Artsen/ai-work-autopsy/issues/72"]:
            with self.assertRaises(ValueError):
                board.check_references(dict(pr, body=text))
        board.check_references(dict(pr, body="Fixes #720, closes another/repo#72"))
        log.return_value = "Fix #72"
        with self.assertRaises(ValueError):
            board.check_references(pr)
