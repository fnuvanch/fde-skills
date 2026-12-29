#!/usr/bin/env python3
"""Find wording or figures across a folder of client files.

Usage: python3 find_terms.py [--part] [--include-archive] FOLDER "old label" "12,300"

Reads Word, PowerPoint, Excel, text and code files, and looks inside zip files.
Reads PDFs if pdftotext is installed. It can't read text inside images.
Matches whole words, and numbers with or without commas. --part also matches
inside longer words. Folders named "archive" are skipped unless you ask.

Exit code: 0 nothing found, 1 found, 2 nothing found but some files weren't read.
"""
import argparse
import html
import io
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

OFFICE = {".docx", ".docm", ".dotx", ".pptx", ".pptm", ".potx", ".xlsx", ".xlsm", ".xltx"}
TEXT = {".md", ".txt", ".csv", ".tsv", ".json", ".jsonl", ".jsonld", ".html", ".htm", ".css", ".js", ".mjs", ".ts", ".tsx", ".jsx",
        ".py", ".sql", ".sh", ".yaml", ".yml", ".toml", ".ini", ".xml", ".svg", ".rst", ".log", ".ipynb"}
# Documents this script can't read. They could hold the term, so they are reported.
UNREADABLE = {".doc", ".xls", ".ppt", ".xlsb", ".rtf", ".odt", ".ods", ".odp", ".pages", ".numbers", ".key"}
SKIP = {".git", "node_modules", ".venv", "__pycache__"}
MAX_FILE = 50 * 1024 * 1024
MAX_UNZIPPED = 300 * 1024 * 1024
MAX_DEPTH = 3
PARTS = re.compile(
    r"word/(document|header\d*|footer\d*|footnotes|endnotes|comments)\.xml$"
    r"|(ppt|xl|word)/(charts/chart|diagrams/data|drawings/drawing|comments/)[^/]*\.xml$"
    r"|ppt/(slides|notesSlides|slideMasters|slideLayouts)/[^/]+\.xml$"
    r"|xl/(comments|threadedComments/)[^/]*\.xml$"
    r"|docProps/(core|app|custom)\.xml$")


class Unread(Exception):
    pass


def pattern(term, part):
    """Match a term as a whole word, or a number however its commas are written."""
    if re.fullmatch(r"\$?\d[\d,]*(\.\d+)?", term):
        whole, dot, decimals = term.lstrip("$").replace(",", "").partition(".")
        number = ",?".join(re.findall(r"\d{1,3}(?=(?:\d{3})*$)", whole))
        tail = re.escape(dot + decimals) if dot else r"(?:\.0+)?"
        return re.compile(rf"(?<!\d)(?<!\d[.,]){number}{tail}(?!\d)(?![.,]\d)")
    before = r"(?<!\w)" if not part and re.match(r"\w", term) else ""
    after = r"(?!\w)" if not part and re.search(r"\w$", term) else ""
    return re.compile(before + r"\s+".join(map(re.escape, term.split())) + after, re.I)


def plain(xml):
    """Join runs, so split words are found, but keep paragraphs and cells apart."""
    xml = re.sub(r"<w:delText\b.*?</w:delText>", "", xml, flags=re.S)
    xml = re.sub(r"</(w:p|a:p|c:v|c:pt|si|row|text|vt:lpstr)>|<(w:br|a:br)\b[^>]*/?>", "\n", xml)
    xml = re.sub(r"</(w:tc|a:tc|c)>|<w:tab\b[^>]*/>", "\t", xml)
    return html.unescape(re.sub(r"<[^>]+>", "", xml))


def excel_rows(xml, strings):
    for row in re.findall(r"<row\b.*?</row>", xml, re.S):
        cells = []
        for attributes, body in re.findall(r"<c\b([^>]*?)(?<!/)>(.*?)</c>", row, re.S):
            value = re.search(r"<v>(.*?)</v>", body, re.S)
            if 't="s"' in attributes and value and int(value[1]) < len(strings):
                cells.append(strings[int(value[1])])
            elif value:
                cells.append(html.unescape(value[1]))
            else:
                cells.append(plain(body))
        yield "\t".join(cells)


class Search:
    def __init__(self, terms, part=False, include_archive=False):
        self.terms = [(t, pattern(t, part)) for t in terms]
        self.skip = SKIP if include_archive else SKIP | {"archive"}
        self.found, self.unread, self.other = [], [], set()
        self.archived = 0
        self.unzipped = 0

    def wanted(self, path):
        folders = {p.lower() for p in Path(path).parts[:-1]}
        if folders & SKIP or Path(path).name.startswith("~$"):
            return False
        if folders & self.skip:
            self.archived += 1
            return False
        return True

    def member(self, z, item):
        """Read one file in a zip, without trusting the size it claims."""
        with z.open(item) as f:
            data = f.read(MAX_FILE + 1)
        self.unzipped += len(data)
        if len(data) > MAX_FILE:
            raise Unread("over 50 MB")
        if self.unzipped > MAX_UNZIPPED:
            raise Unread("the zip files hold more than 300 MB")
        return data

    def look(self, where, text):
        for line in text.splitlines():
            for term, regex in self.terms:
                for m in regex.finditer(line):
                    self.found.append(f"{where}: '{term}' in: {line[max(0, m.start() - 50):m.end() + 50].strip()}")

    def office(self, name, data):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            names = z.namelist()
            xml = lambda part: self.member(z, part).decode("utf-8", "replace")
            strings = []
            if "xl/sharedStrings.xml" in names:
                strings = [plain(s) for s in re.findall(r"<si\b[^>]*>(.*?)</si>", xml("xl/sharedStrings.xml"), re.S)]
            for part in names:
                if PARTS.search(part):
                    self.look(f"{name} [{part}]", plain(xml(part)))
                elif part == "xl/workbook.xml":
                    self.look(f"{name} [sheet names]", html.unescape("\n".join(re.findall(r'<sheet\b[^>]*?\bname="([^"]*)"', xml(part)))))
                elif re.match(r"xl/worksheets/[^/]+\.xml$", part):
                    self.look(f"{name} [{part}]", "\n".join(excel_rows(xml(part), strings)))

    def pdf(self, name, data):
        if not shutil.which("pdftotext"):
            raise Unread("PDF, and pdftotext isn't installed")
        result = subprocess.run(["pdftotext", "-layout", "-", "-"], input=data, capture_output=True, timeout=120)
        text = result.stdout.decode("utf-8", "replace")
        if result.returncode or not text.strip():
            raise Unread("no text could be read from this PDF")
        self.look(name, text)

    def text(self, name, data):
        if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
            encodings = ["utf-16"]
        elif b"\0" in data[:200]:
            encodings = ["utf-16-le" if data[1:2] == b"\0" else "utf-16-be"]
        else:
            encodings = ["utf-8-sig", "cp1252"]
        for encoding in encodings:
            try:
                return self.look(name, data.decode(encoding))
            except UnicodeDecodeError:
                continue
        self.look(name, data.decode("latin-1"))

    def file(self, name, read, depth=0):
        """Search one file. It is only read if its type can be searched."""
        kind = Path(name).suffix.lower()
        if kind not in OFFICE | TEXT | UNREADABLE | {".pdf", ".zip"}:
            self.other.add(kind or Path(name).name)
            return
        try:
            if kind in UNREADABLE:
                raise Unread(f"{kind} files can't be read")
            if kind == ".zip" and depth >= MAX_DEPTH:
                raise Unread(f"zip files nested more than {MAX_DEPTH} deep")
            data = read()
            if kind == ".zip":
                with zipfile.ZipFile(io.BytesIO(data)) as z:
                    for item in z.namelist():
                        if not item.endswith("/") and self.wanted(item):
                            self.file(f"{name} > {item}", lambda: self.member(z, item), depth + 1)
            elif kind == ".pdf":
                self.pdf(name, data)
            elif kind in OFFICE:
                self.office(name, data)
            else:
                self.text(name, data)
        except (Unread, OSError, zipfile.BadZipFile, RuntimeError, ValueError, NotImplementedError, subprocess.SubprocessError) as error:
            self.unread.append(f"{name}: {error}")

    def folder(self, folder):
        def read(path):
            if path.stat().st_size > MAX_FILE:
                raise Unread("over 50 MB")
            return path.read_bytes()
        for path in sorted(folder.rglob("*")):
            rel = path.relative_to(folder)
            if not path.is_dir() and self.wanted(rel):
                self.file(str(rel), lambda: read(path))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("terms", nargs="+")
    parser.add_argument("--part", action="store_true", help="also match inside longer words")
    parser.add_argument("--include-archive", action="store_true", help="search folders named archive too")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error(f"not a folder: {args.folder}")
    search = Search(args.terms, args.part, args.include_archive)
    search.folder(args.folder)
    if search.found:
        print("\n".join(search.found))
    elif search.unread:
        print("Nothing found in the files that could be read.")
    else:
        print("Nothing found.")
    if search.unread:
        print("\nNot read, so check these yourself:\n" + "\n".join(search.unread), file=sys.stderr)
    if search.other:
        print("Not searched, by type: " + ", ".join(sorted(search.other)), file=sys.stderr)
    if search.archived:
        print(f"Skipped {search.archived} files in archive folders.", file=sys.stderr)
    sys.exit(1 if search.found else 2 if search.unread else 0)


if __name__ == "__main__":
    main()
