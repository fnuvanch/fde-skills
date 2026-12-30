---
name: start-client-project
description: Use when a client brief, email or meeting notes arrive, at the start of any client project, or when unsure which FDE skill comes next. Sets up the project, lists every request, and gives the order of work.
---

# Start a client project

Check what the employer and the client allow before putting client data into any AI tool or outside service. If that isn't known, ask first.

## 1. Set up

Copy the starter folder into the client project's own folder, never into the skills repository:

`cp -Rn "${CLAUDE_SKILL_DIR}/assets/starter-project/." PROJECT_FOLDER/`

It never replaces a file that is already there. If the client already has a repository with its own layout, follow theirs and keep the four files somewhere the client won't receive them.

| Path | Holds | Kept by |
|---|---|---|
| `raw/` | Original files, never edited | `clean-client-data` |
| `deliverables/` | Current versions only | `update-after-change` |
| `archive/` | Dated earlier versions, including anything already sent | `update-after-change` |
| `brief-checklist.md` | The user statement and every request | This skill |
| `assumptions.md` | Each assumption, its value and who confirmed it | `write-client-questions` |
| `data-issues.md` | Each data problem and its treatment | `clean-client-data` |
| `project-log.md` | Each correction and its cause | `log-correction` |

## 2. Read the brief

Read every source in full: brief, emails, attachments, data descriptions. Don't work from someone's summary. Read the client's own words twice.

Start `brief-checklist.md` with the user statement:

- **User:** name or role, and how technical they are. This is the person who will use it, who may not be the person paying for it.
- **Moment:** when they open it.
- **Decision:** what they do differently after looking. "Which customers do I call on Monday" is a decision. "See margins" is not.
- **Belief:** what they already suspect or distrust, in their words.
- **Unsaid:** what follows from the brief but nobody asked for, such as a cash problem behind a profit question.
- **Others:** who pays, who approves security and data access, who will maintain it, and who could stop it.

Then add one row for each request, including the ones made in passing:

| # | Request | Where it was said | Which deliverable answers it | Answered at |
|---|---|---|---|---|

Leave "Answered at" empty until a real screen or sentence can be named. If two sources ask for the same thing in different places, do both and note the conflict. Rewrites late in a project quietly drop things, and this table is how you notice.

Show the person the user statement and anything ambiguous, with the reading you chose.

## 3. Order of work

| Stage | Skills | Move on when |
|---|---|---|
| Understand | `run-discovery-call`\*, `map-current-process`\*, `write-client-questions` | You can say who the user is and what they decide with this |
| Plan | `plan-client-project`, `request-data-access`\* | Scope, exclusions and dates are agreed |
| Data | `extract-document-data`\*, `clean-client-data`, `match-duplicate-records`\*, `model-business-objects` | Each problem has a named treatment |
| Build | `build-calculation-engine`, `explain-gap-drivers`, `check-the-numbers`, `evaluate-ai-output`\*, then `design-client-screens` | Results are proved before screens are built |
| Outside view | `run-outside-review` | Someone new to the work has used the first version |
| Package | `package-client-tool` | It runs from an empty folder |
| Documents | `write-client-note`, `write-technical-note`, `create-brd`, `create-ard`, `edit-for-plain-writing` | The notes are approved |
| Before sending | `check-deliverables-agree` | Every request has an answer, and all files match |
| Present | `create-client-deck`, `rehearse-client-call`, `propose-next-modules` | The tool and notes have stopped changing |
| Go live | `plan-system-connection`\*, `plan-write-back`\*, `plan-go-live`\*, `train-client-users`\*, `write-support-runbook`\* | The client can run it without you |
| Learn | `run-project-retro` | Edits are approved or declined |

\* Not used on a project yet, so Claude can't open it alone. When one fits, tell the person what it does and ask them to type its name, such as `/fde-skills:run-discovery-call`.

Skip what the project doesn't need. A small job may use six of these.

At every stage: after any change, use `update-after-change`. When someone corrects the work, use `log-correction`. For a regular report to the client or a manager, use `write-status-update`\*.

The outside view sits early on purpose. Found late, the same problem has to be fixed again in every document and slide.
