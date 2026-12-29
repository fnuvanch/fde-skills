---
name: update-after-change
description: Use whenever a tool, figure, label or assumption changes after notes, documents or slides exist. Updates everything affected in a fixed order so no stale version is sent.
---

# Update after a change

A change to the tool makes everything after it out of date.

## Before

1. Copy the current files to a dated folder in `archive/`. Searches skip that folder, so old copies don't show up as errors.
2. Write down what changes: figures, labels, page names, counts, screenshots, behavior.
3. Search every file for the old wording and figures, to see how far it reaches.
4. Check what has already been sent. Keep sent files in `archive/` unchanged, and work on a new version in `deliverables/`.

## Order

Finish each before the next:

1. `assumptions.md` and `data-issues.md`, if either changed
2. Tool, with its tests
3. Screenshots
4. Client note, then technical note
5. Package, with the final notes inside
6. BRD and ARD
7. Slides, then the rehearsal script

If more changes are likely, stop after step 5 and say so. Do steps 6 and 7 once, when the person says the tool and notes are settled.

One owner edits each file at a time. Work from the latest version.

## After

Run `check-deliverables-agree`, including the brief. Tell the person what changed, what didn't, and which files that others already have are now out of date. If a correction caused this and isn't in the log yet, use `log-correction`.
