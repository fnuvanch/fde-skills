---
name: run-project-retro
description: Use when a client project or milestone ends, or when asked what we learned or to improve the FDE skills. Turns logged corrections into a pull request of skill edits to approve.
---

# Run a project retro

Turn what went wrong into better skills for the next project. The person approves every edit by merging it. A skill that rewrites itself unseen can learn the wrong lesson from one unusual client and repeat it.

## 1. Collect

Read `project-log.md`, reviewer comments, and the differences between the first "ready" version and the one used. If a skill name is missing in the log, find it now. If there is no log, rebuild it from the conversation and files, and say that it was rebuilt.

Ask the person: what took the most rework, and what should stay the same?

Clone or pull the `fde-skills` repository, and read the skills named in the log. Installed copies are read-only, and edits there would be lost. If you don't know the repository's location, ask.

## 2. Sort by cause

| Cause | Response |
|---|---|
| No rule covered it | Consider a rule at the step where it would have helped |
| A rule was there and was missed | Don't repeat it. Move it earlier, make it clearer, or make it a check that must show evidence |
| A rule caused it | Change or remove it |
| No skill for this task | Consider a new skill, if the task will come up again |
| This client's taste, or a one-off | No skill change |

Missed rules matter most. They show that the skill says the right thing in a way that doesn't work.

## 3. Decide what earns an edit

- The first time: a wrong number, a missed request, or major rework.
- The second time, on another project: style and preferences. Until then, they go on the watchlist in `TRACK-RECORD.md`.
- Change a sentence before adding one. If a skill passes 100 lines, merge, cut or split.
- After three projects, question rules that never caught anything and skills that were never used.
- When a general-practice skill has been used on a real project, correct it from what happened. Remove its status note and its `disable-model-invocation` line, so Claude can choose it.

**No client information.** No names, figures, quotes or file contents, even disguised. Write the rule generally, and invent any example.

## 4. Test

For each correction, name the exact line that would have prevented it and what would have been done differently. "Be careful" fails this test. Then check that the line doesn't contradict another skill or block something that worked.

If the person agrees to spend the time, run a small task with the old and new versions and compare. Say which tests you did.

List this client's names, people, products and places in `private-words.txt`, one per line. Git ignores that file, so a fresh clone won't have it. Then run `python3 scripts/check_skills.py` and `python3 -m unittest discover tests`.

## 5. Propose

1. Make a branch, such as `retro-2`.
2. Edit one skill per commit, with the reason and no client names. If the commit adds, removes or first uses a skill, include its row and the counts in `README.md`, its row in `start-client-project`, and the redrawn pictures. To redraw, run `npm ci && npm run make` in `assets/source`, with Node 22 and internet access.
3. Update `TRACK-RECORD.md`: this project's row, the types of correction, and the watchlist.
4. Raise the version in `.claude-plugin/plugin.json`, so that installed copies update, and add a line to `CHANGELOG.md`.
5. Open a pull request with a table: general description of the correction, cause, edit. List what you decided not to change.

Leave merging to the person. If they decline an edit, remove it from the branch and add it with their reason to "Declined edits" in `TRACK-RECORD.md`, before they merge. After merging, remind them to update the installed plugin.

Without GitHub access, give the person the edits as a patch.

## 6. Check the loop

Compare the new row with earlier ones. Fewer corrections after "ready" is good. If a correction repeats something a rule covers, the last edit failed, so try a different kind of fix. If two retros in a row bring no real change, suggest running them less often.
