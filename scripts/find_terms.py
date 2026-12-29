#!/usr/bin/env python3
"""Find wording or figures across a folder of client files.

Usage: python3 find_terms.py FOLDER "old label" "12,300"

Reads Word, PowerPoint, Excel, text and code files, and looks inside zip files.
It does not read PDFs or text inside images. Exits with 1 if anything is found.
"""
import html
import io
import re
import sys
import zipfile
from pathlib import Path

OFFICE = (".docx", ".dotx", ".pptx", ".xlsx")
TEXT = (".md", ".txt", ".csv", ".json", ".html", ".css", ".js", ".ts", ".tsx", ".jsx", ".py", ".sql", ".yaml", ".yml")
SKIP = {".git", "node_modules", ".venv", "__pycache__"}


def office_text(data):
    """Yield (part, text), joining runs so that split words are still found."""
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for part in z.namelist():
            if part.endswith(".xml") and re.search(r"word/|slides/|notesSlides/|sharedStrings|worksheets/", part):
                xml = z.read(part).decode("utf-8", "ignore")
                xml = re.sub(r"</(w:p|a:p|si|row)>|<(w:br|a:br|w:tab)[^>]*/>", "\n", xml)
                yield part, html.unescape(re.sub(r"<[^>]+>", "", xml))


def search(name, data, terms, found):
    suffix = Path(name).suffix.lower()
    try:
        if suffix in OFFICE:
            texts = [(f"{name} [{part}]", text) for part, text in office_text(data)]
        elif suffix == ".zip":
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for item in z.namelist():
                    if not item.endswith("/") and not SKIP & set(Path(item).parts):
                        search(f"{name} > {item}", z.read(item), terms, found)
            return
        elif suffix in TEXT:
            texts = [(name, data.decode("utf-8", "ignore"))]
        else:
            return
    except (zipfile.BadZipFile, RuntimeError) as error:
        print(f"Could not read {name}: {error}", file=sys.stderr)
        return
    for where, text in texts:
        for line in text.splitlines():
            for term in terms:
                at = line.lower().find(term.lower())
                if at >= 0:
                    found.append(f"{where}: '{term}' in: {line[max(0, at - 50):at + len(term) + 50].strip()}")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    folder, terms = Path(sys.argv[1]), sys.argv[2:]
    if not folder.is_dir():
        sys.exit(f"Not a folder: {folder}")
    found = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and not SKIP & set(path.relative_to(folder).parts) and not path.name.startswith("~$"):
            search(str(path.relative_to(folder)), path.read_bytes(), terms, found)
    print("\n".join(found) or "Nothing found.")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
