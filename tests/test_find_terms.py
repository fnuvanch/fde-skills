import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills/validate/check-deliverables-agree/scripts/find_terms.py"
W = '<w:document xmlns:w="w"><w:body>{}</w:body></w:document>'


class FindTerms(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_it(self, *args):
        r = subprocess.run([sys.executable, str(SCRIPT), str(self.dir), *args], capture_output=True, text=True)
        return r.returncode, r.stdout, r.stderr

    def office(self, name, parts):
        with zipfile.ZipFile(self.dir / name, "w") as z:
            for part, xml in parts.items():
                z.writestr(part, xml)

    def test_text_found_and_not_found(self):
        (self.dir / "a.md").write_text("The old label is here")
        self.assertEqual(self.run_it("old label")[0], 1)
        code, out, _ = self.run_it("missing")
        self.assertEqual((code, out.strip()), (0, "Nothing found."))

    def test_every_match_on_a_line(self):
        (self.dir / "a.md").write_text("fuel, fuel and fuel")
        self.assertEqual(self.run_it("fuel")[1].count("a.md"), 3)

    def test_number_boundaries(self):
        (self.dir / "a.md").write_text("$420,000 and 142 and 42.5 and 1,042")
        self.assertEqual(self.run_it("42")[0], 0)
        (self.dir / "b.md").write_text("There are 42.")
        self.assertEqual(self.run_it("42")[0], 1)

    def test_number_with_or_without_commas(self):
        (self.dir / "a.csv").write_text("total,12300\n")
        (self.dir / "b.md").write_text("It cost $12,300.00 in all")
        out = self.run_it("12,300")[1]
        self.assertIn("a.csv", out)
        self.assertIn("b.md", out)

    def test_whole_words_unless_part(self):
        (self.dir / "a.py").write_text("shortage = 1")
        self.assertEqual(self.run_it("short")[0], 0)
        self.assertEqual(self.run_it("--part", "short")[0], 1)

    def test_encodings(self):
        (self.dir / "a.csv").write_bytes("caf\u00e9 total".encode("utf-16"))
        (self.dir / "b.csv").write_bytes("caf\u00e9 total".encode("cp1252"))
        (self.dir / "c.csv").write_bytes("caf\u00e9 total".encode("utf-16-le"))
        out = self.run_it("caf\u00e9")[1]
        for name in ("a.csv", "b.csv", "c.csv"):
            self.assertIn(name, out)

    def test_word_split_runs_cells_and_deleted_text(self):
        self.office("a.docx", {
            "word/document.xml": W.format(
                "<w:p><w:r><w:t>old la</w:t></w:r><w:r><w:t>bel</w:t></w:r></w:p>"
                "<w:tc><w:t>12</w:t></w:tc><w:tc><w:t>300</w:t></w:tc>"
                "<w:del><w:r><w:delText>removed words</w:delText></w:r></w:del>"),
            "word/styles.xml": W.format("<w:t>style noise</w:t>")})
        self.assertEqual(self.run_it("old label")[0], 1)
        for gone in ("12300", "removed words", "style noise"):
            self.assertEqual(self.run_it(gone)[0], 0, gone)

    def test_powerpoint_chart_and_notes(self):
        self.office("a.pptx", {
            "ppt/charts/chart1.xml": "<c:chart><c:v>Old series</c:v></c:chart>",
            "ppt/notesSlides/notesSlide1.xml": "<a:p><a:t>say this</a:t></a:p>"})
        self.assertEqual(self.run_it("Old series")[0], 1)
        self.assertEqual(self.run_it("say this")[0], 1)

    def test_excel_strings_numbers_and_sheet_names(self):
        self.office("a.xlsx", {
            "xl/workbook.xml": '<workbook><sheets><sheet name="Old tab" sheetId="1"/></sheets></workbook>',
            "xl/sharedStrings.xml": "<sst><si><t>zero</t></si><si><t>Fuel </t><t>cost</t></si></sst>",
            "xl/worksheets/sheet1.xml": '<row><c r="A1" t="s"><v>1</v></c><c r="B1"><v>12300</v></c></row>'})
        for term in ("Old tab", "Fuel cost", "12,300"):
            self.assertEqual(self.run_it(term)[0], 1, term)
        self.assertEqual(self.run_it("1")[0], 0, "a string's index is not a figure")

    def test_archive_is_skipped_unless_asked(self):
        (self.dir / "archive").mkdir()
        (self.dir / "archive/old.md").write_text("old label")
        code, _, err = self.run_it("old label")
        self.assertEqual(code, 0)
        self.assertIn("archive", err)
        self.assertEqual(self.run_it("--include-archive", "old label")[0], 1)

    def test_unread_document_is_not_a_clean_result(self):
        (self.dir / "a.pdf").write_bytes(b"not a real pdf")
        (self.dir / "b.docx").write_bytes(b"broken")
        code, out, err = self.run_it("label")
        self.assertEqual(code, 2)
        self.assertNotIn("Nothing found.", out)
        self.assertIn("a.pdf", err)
        self.assertIn("b.docx", err)

    def test_broken_link_does_not_stop_the_search(self):
        os.symlink(self.dir / "gone.md", self.dir / "a.md")
        (self.dir / "b.md").write_text("old label")
        self.assertEqual(self.run_it("old label")[0], 1)

    def test_zip_inside_zip_has_a_limit(self):
        inner = self.dir / "0.zip"
        with zipfile.ZipFile(inner, "w") as z:
            z.writestr("deep.md", "old label")
        for i in range(1, 6):
            with zipfile.ZipFile(self.dir / f"{i}.zip", "w") as z:
                z.write(self.dir / f"{i - 1}.zip", "in.zip")
            (self.dir / f"{i - 1}.zip").unlink()
        code, _, err = self.run_it("old label")
        self.assertEqual(code, 2)
        self.assertIn("nested", err)

    def test_oversized_zip_member_is_reported(self):
        with zipfile.ZipFile(self.dir / "a.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("big.txt", b"0" * (51 * 1024 * 1024))
        code, _, err = self.run_it("label")
        self.assertEqual(code, 2)
        self.assertIn("big.txt", err)


if __name__ == "__main__":
    unittest.main()
