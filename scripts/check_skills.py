#!/usr/bin/env python3
"""Check every skill in this repository. Run before each commit.

Usage: python3 scripts/check_skills.py [--no-private-words]

Client names come from private-words.txt, which git ignores. If that file is
missing the check fails, because a clean result would mean nothing.
--no-private-words is for the automatic run on GitHub, which can't have it.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv else Path(__file__).resolve().parent.parent
MAX_LINES = 100
STATUS = "Status: drafted from general practice"  # make-art.mjs looks for this too
# Hyphenated words in backticks that start like a skill name but aren't one.
NOT_SKILLS = {"read-only", "build-time", "run-time", "log-in", "check-in"}
problems = []


def front_matter(text):
    """Read the simple YAML that skills use: key: value, with indented lines joined on."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields, key = {}, None
    for line in match[1].splitlines():
        found = re.match(r"([A-Za-z_-]+):(?: (.*))?$", line)
        if found:
            key = found[1]
            value = (found[2] or "").strip()
            fields[key] = "" if value in (">", ">-", "|", "|-") else value
        elif key and line.startswith((" ", "\t")):
            fields[key] = f"{fields[key]} {line.strip()}".strip()
        elif line.strip():
            return None
    return fields


skills, unused = {}, set()
for path in sorted(ROOT.glob("skills/*/*/SKILL.md")):
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    folder = path.parent.name
    if folder in skills:
        problems.append(f"{rel}: the name {folder} is used twice")
    skills[folder] = (rel, text)
    fields = front_matter(text)
    if not fields or not fields.get("name") or not fields.get("description"):
        problems.append(f"{rel}: must start with a name and a description")
        continue
    name, description = fields["name"], fields["description"]
    if name != folder:
        problems.append(f"{rel}: name is {name}, but the folder is {folder}")
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        problems.append(f"{rel}: name must be lowercase words joined by hyphens")
    if len(description) > 1024 or "<" in description or ">" in description:
        problems.append(f"{rel}: description is too long or has angle brackets")
    if not description.startswith("Use "):
        problems.append(f"{rel}: description must start with 'Use' and say when")
    if "\u2014" in text:
        problems.append(f"{rel}: has an em dash, which the style guide rules out")
    if ": " in description and description[0] not in "\"'":
        problems.append(f"{rel}: a colon and space in the description breaks the YAML")
    if len(text.splitlines()) > MAX_LINES:
        problems.append(f"{rel}: over {MAX_LINES} lines, so merge, cut or split")
    if re.search(r"(?<!\\)\$\d", text):
        problems.append(f"{rel}: write \\$ before a number, or Claude Code may replace it with an argument")
    if STATUS in text:
        unused.add(folder)
    if (STATUS in text) != (fields.get("disable-model-invocation") == "true"):
        problems.append(f"{rel}: the status note and disable-model-invocation must be added and removed together")
    for file in re.findall(r"`(references/[^`]+)`|\$\{CLAUDE_SKILL_DIR\}/([\w./-]+)", text):
        if not (path.parent / (file[0] or file[1])).exists():
            problems.append(f"{rel}: refers to {file[0] or file[1]}, which does not exist")

# README: every skill listed once, marked if unused, with the right counts.
readme = (ROOT / "README.md").read_text(encoding="utf-8")
listed = set(re.findall(r"\]\((skills/[^)]+/SKILL\.md)\)", readme))
actual = {rel.as_posix() for rel, _ in skills.values()}
problems += [f"README.md: does not list {p}" for p in sorted(actual - listed)]
problems += [f"README.md: lists {p}, which does not exist" for p in sorted(listed - actual)]
for line in readme.splitlines():
    row = re.search(r"\]\(skills/[^/]+/([^/]+)/SKILL\.md\)", line)
    if row and row[1] in skills and ("*Not used yet*" in line) != (row[1] in unused):
        problems.append(f"README.md: '{row[1]}' is marked wrongly as used or not used")
for count, label in ((len(skills), "{} skills for Claude"), (len(skills) - len(unused), "**Filled part** ({} skills)"),
                     (len(unused), "**Outlined part** ({} skills)")):
    if label.format(count) not in readme:
        problems.append(f"README.md: should say '{label.format(count)}'")

parts = {p.stem: p.read_text() for p in (ROOT / "assets/parts").glob("*.svg")}
for name in sorted(set(parts) ^ set(skills)):
    problems.append(f"assets/parts: {name} is out of step with the skills, so redraw the pictures")
for name in sorted(set(parts) & set(skills)):
    if ("Not used on a project yet" in parts[name]) != (name in unused):
        problems.append(f"assets/parts: {name} is drawn wrongly as used or not used, so redraw the pictures")

# start-client-project is the map, so every other skill must be on it.
if "start-client-project" in skills:
    guide = skills["start-client-project"][1]
    for name in sorted(set(skills) - {"start-client-project"}):
        marks = re.findall(rf"`{name}`(\\\*)?", guide)
        if not marks:
            problems.append(f"start-client-project: does not mention {name}")
        elif bool(any(marks)) != (name in unused):
            problems.append(f"start-client-project: {name} is starred wrongly as used or not used")

icons = {}
for name in sorted(set(parts) & set(skills)):
    icon = re.search(r' d="([^"]+)"/></svg>', parts[name])
    twin = icons.setdefault(icon.group(1) if icon else name, name)
    if twin != name:
        problems.append(f"assets/parts: {name} has the same icon as {twin}")

# The starter files must have the same tables as the skills that fill them in.
tables = {line.strip() for _, text in skills.values() for line in text.splitlines() if line.startswith("|")}
for path in sorted(ROOT.glob("skills/*/*/assets/starter-project/*.md")):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and line.strip() not in tables:
            problems.append(f"{path.relative_to(ROOT)}: its table doesn't match any skill")

# A hyphenated name in backticks that starts like a skill must be a real skill.
verbs = {name.split("-")[0] for name in skills}
for name, (rel, text) in skills.items():
    for ref in sorted(set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", text))):
        if ref.split("-")[0] in verbs and ref not in skills and ref not in NOT_SKILLS:
            problems.append(f"{rel}: refers to {ref}, which does not exist")

changelog = ROOT / "CHANGELOG.md"
plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
if not changelog.exists() or f"## {plugin['version']}," not in changelog.read_text(encoding="utf-8"):
    problems.append(f"CHANGELOG.md: has no entry for version {plugin['version']}")
declared = {Path(p).name for p in plugin["skills"]}
folders = {rel.parts[1] for rel, _ in skills.values()}
for category in sorted(folders ^ declared):
    problems.append(f"plugin.json: category {category} does not match the skills folder")
if plugin["name"] not in {p["name"] for p in market["plugins"]}:
    problems.append(f"marketplace.json: does not offer {plugin['name']}")


def words_in(text):
    """Split names_like_this and namesLikeThis, so words inside code are found."""
    return re.sub(r"_|(?<=[a-z0-9])(?=[A-Z])", " ", text)


words_file = ROOT / "private-words.txt"
if words_file.exists():
    words = [w.strip() for w in words_file.read_text(encoding="utf-8").splitlines() if w.strip()]
    if not words:
        problems.append("private-words.txt: is empty, so client names were not checked")
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        if {".git", "node_modules", "__pycache__"} & set(rel.parts) or path == words_file or not path.is_file():
            continue
        text = f"{rel}\n{path.read_text(encoding='utf-8', errors='ignore')}"
        text += "\n" + words_in(text)
        for word in words:
            if re.search(rf"(?<!\w){re.escape(word)}(?!\w)", text, re.I):
                problems.append(f"{rel}: contains the private word '{word}'")
elif "--no-private-words" in sys.argv:
    print("Client names were not checked.")
else:
    problems.append("private-words.txt: is missing, so client names were not checked. List them there, one per line")

print("\n".join(problems) or f"{len(skills)} skills checked, no problems.")
sys.exit(bool(problems))
