#!/usr/bin/env python3
"""Check every skill in this repository. Run before each commit."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_LINES = 100
problems = []

skills = {}
for path in sorted(ROOT.glob("skills/*/*/SKILL.md")):
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    folder = path.parent.name
    if folder in skills:
        problems.append(f"{rel}: the name {folder} is used twice")
    skills[folder] = (rel, text)
    front = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    if not front:
        problems.append(f"{rel}: must start with a name and a description")
        continue
    name, description = front.groups()
    if name != folder:
        problems.append(f"{rel}: name is {name}, but the folder is {folder}")
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        problems.append(f"{rel}: name must be lowercase words joined by hyphens")
    if len(description) > 1024 or "<" in description or ">" in description:
        problems.append(f"{rel}: description is too long or has angle brackets")
    if ": " in description:
        problems.append(f"{rel}: a colon and space in the description breaks the YAML")
    if len(text.splitlines()) > MAX_LINES:
        problems.append(f"{rel}: over {MAX_LINES} lines, so merge, cut or split")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
listed = set(re.findall(r"\]\((skills/[^)]+)\)", readme))
actual = {rel.as_posix() for rel, _ in skills.values()}
problems += [f"README.md: does not list {p}" for p in sorted(actual - listed)]
problems += [f"README.md: lists {p}, which does not exist" for p in sorted(listed - actual)]

parts = {p.stem for p in (ROOT / "assets/parts").glob("*.svg")}
for name in sorted(parts ^ set(skills)):
    problems.append(f"assets/parts: {name} is out of step with the skills, so redraw the pictures")

# A hyphenated name in backticks that starts like a skill must be a real skill.
verbs = {name.split("-")[0] for name in skills}
for name, (rel, text) in skills.items():
    for ref in set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", text)):
        if ref.split("-")[0] in verbs and ref not in skills:
            problems.append(f"{rel}: refers to {ref}, which does not exist")

plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
declared = {Path(p).name for p in plugin["skills"]}
folders = {rel.parts[1] for rel, _ in skills.values()}
for category in sorted(folders ^ declared):
    problems.append(f"plugin.json: category {category} does not match the skills folder")

words_file = ROOT / "private-words.txt"
if words_file.exists():
    words = [w.strip() for w in words_file.read_text(encoding="utf-8").splitlines() if w.strip()]
    for path in sorted(ROOT.rglob("*")):
        if {".git", "node_modules"} & set(path.parts) or path == words_file or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for word in words:
            if re.search(rf"(?<!\w){re.escape(word)}(?!\w)", text, re.I):
                problems.append(f"{path.relative_to(ROOT)}: contains the private word '{word}'")
else:
    print("Note: no private-words.txt, so client names were not checked.")

print("\n".join(problems) or f"{len(skills)} skills checked, no problems.")
sys.exit(bool(problems))
