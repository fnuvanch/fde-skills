---
name: start-client-project
description: Use at the start of any client project, or when unsure which FDE skill comes next. Sets up the project files and gives the order of work from brief to handover.
---

# Start a client project

## Set up

Create these in the client project's own folder, never in the skills repository:

- `brief-checklist.md`: every request, where it was said, and what answers it. Made by `read-client-brief`.
- `project-log.md`: every correction and its cause. Kept by `log-correction`.
- `assumptions.md`: each assumption, the value used, and who confirmed it.

Check what the employer and the client allow before putting client data into any AI tool or outside service. If that isn't known, ask first.

## Order of work

| Stage | Skills | Move on when |
|---|---|---|
| Understand | `read-client-brief`, `run-discovery-call`, `map-current-process`, `write-client-questions` | You can say who the user is and what they decide with this |
| Plan | `plan-client-project`, `request-data-access` | Scope, exclusions and dates are agreed |
| Data | `audit-client-data`, `correct-client-data`, `model-business-objects` | Each problem has a named treatment |
| Build | `build-calculation-engine`, `check-the-numbers`, `explain-gap-drivers`, then `design-first-screen`, `write-interface-text` | Numbers are proved before screens are built |
| Outside view | `get-outside-review`, `triage-review-feedback` | Someone new to the work has used the first version |
| Package | `package-client-tool` | It runs from an empty folder |
| Documents | `write-client-note`, `write-technical-note`, `create-brd`, `create-ard`, `edit-for-plain-writing` | The notes are approved |
| Present | `create-client-deck`, `rehearse-client-call`, `propose-next-modules` | The tool and notes have stopped changing |
| Go live | `plan-system-connection`, `plan-go-live`, `train-client-users`, `write-support-runbook` | The client can run it without you |
| Learn | `run-project-retro` | Edits are approved or declined |

Skip what the project doesn't need. A small job may use six of these.

Two rules apply at every stage. After any change, use `update-after-change`. When anyone corrects the work, use `log-correction` at once.

The outside view sits early on purpose. Found late, the same problem has to be fixed again in every document and slide.
