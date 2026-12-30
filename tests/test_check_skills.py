import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BRD = "skills/documents/create-brd/SKILL.md"
DRAFT = "skills/documents/write-status-update/SKILL.md"


class CheckSkills(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns(".git", "node_modules", "private-words.txt"))
        (self.root / "private-words.txt").write_text("Acme Rockets\nZorblatt\n")
        # This file names the made-up client, so it can't be in the copy.
        (self.root / "tests/test_check_skills.py").unlink()

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, *args):
        r = subprocess.run([sys.executable, str(REPO / "scripts/check_skills.py"), "--root", str(self.root), *args],
                           capture_output=True, text=True)
        return r.returncode, r.stdout

    def edit(self, file, old, new):
        path = self.root / file
        text = path.read_text()
        self.assertIn(old, text)
        path.write_text(text.replace(old, new))

    def fails_with(self, message):
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn(message, out)

    def test_clean_copy_passes(self):
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def test_missing_private_words_fails(self):
        (self.root / "private-words.txt").unlink()
        self.fails_with("client names were not checked")
        self.assertEqual(self.check("--no-private-words")[0], 0)

    def test_client_name_in_code_is_found(self):
        (self.root / "scripts/x.py").write_text("getZorblattOrders = 1")
        self.fails_with("private word 'Zorblatt'")

    def test_other_front_matter_is_allowed(self):
        self.edit(BRD, "name: create-brd\n", "name: create-brd\nallowed-tools: Read\nmetadata:\n  owner: me\n")
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def test_skill_missing_from_the_guide(self):
        self.edit("skills/discovery/start-client-project/SKILL.md", "`create-brd`, ", "")
        self.fails_with("does not mention create-brd")

    def test_draft_that_loads_by_itself(self):
        self.edit(DRAFT, "disable-model-invocation: true\n", "")
        self.fails_with("must be added and removed together")

    def test_dead_reference(self):
        self.edit(BRD, "`create-ard`", "`create-abc`")
        self.fails_with("refers to create-abc")

    def test_unescaped_amount(self):
        self.edit(BRD, "Aim for two pages.", "Aim for $5.")
        self.fails_with("before a number")

    def test_missing_bundled_file(self):
        (self.root / "skills/data/clean-client-data/references/costing-and-margin.md").unlink()
        self.fails_with("costing-and-margin.md, which does not exist")

    def test_starter_table_out_of_step(self):
        self.edit("skills/discovery/start-client-project/assets/starter-project/assumptions.md", "Confirmed by", "Agreed by")
        self.fails_with("table doesn't match")

    def test_version_without_a_changelog_entry(self):
        self.edit("CHANGELOG.md", "## 0.", "## 9.")
        self.fails_with("has no entry for version")

    def test_icon_used_twice(self):
        shutil.copy(self.root / "assets/parts/create-brd.svg", self.root / "assets/parts/create-ard.svg")
        self.fails_with("has the same icon as")

    def test_description_must_say_when(self):
        self.edit(BRD, "description: Use when", "description: Good when")
        self.fails_with("must start with 'Use'")


if __name__ == "__main__":
    unittest.main()
