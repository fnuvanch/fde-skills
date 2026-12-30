---
name: check-deliverables-agree
description: Use before sending a set of client files, and after every revision. Checks that the tool, notes, documents and slides match each other and still answer every line of the brief.
---

# Check that deliverables agree

Rewrites drop content and leave old figures behind, so run this after each revision, not only at the end.

## Against the brief

Go through `brief-checklist.md` and fill in "Answered at" with the exact sentence or screen in the current version. An empty line means the revision isn't finished.

## Against each other

Make a table of every fact used more than once, with the tool as the reference:

| Fact | Tool | Each other file, one column each |
|---|---|---|

Compare value, rounding, date, unit and name. Watch for one fact with two figures, a rounded limit that is no longer safe, labels the tool no longer uses, and test counts or version numbers.

Search every file for old wording or figures with the script that comes with this skill:

`python3 "${CLAUDE_SKILL_DIR}/scripts/find_terms.py" FOLDER "old label" "12,300"`

If that path doesn't work, look in the `scripts` folder beside this file. It reads Word, PowerPoint, Excel, text and zip files, and PDFs if `pdftotext` is installed. It skips folders named `archive`. It lists any file it couldn't read, and those need checking by eye, as do screenshots. "Nothing found" covers only the files it read.

## Each file

- Lists that claim to be complete are complete.
- Copies inside a package match the ones sent separately.
- Nothing refers to a file the reader won't have.
- Render every page and look: length limit, cut-off text, stray signature pages, stale screenshots.

Report what was compared and what couldn't be checked, such as layout in Word itself. If anything was wrong after a version was called ready, use `log-correction`.
