<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="The letters FDE cut from sheet metal, surrounded by 35 nested metal parts, one for each skill">
</picture>

# FDE skills

35 skills for Claude that take a client project from the first vague brief to a tool people use every day. Each skill does one job. `start-client-project` tells you which one comes next.

## Install

In Claude Code, with a GitHub login that can read this private repository:

```
/plugin marketplace add fnuvanch/fde-skills
/plugin install fde-skills@fde-skills
```

Then ask in plain words, such as "create a BRD for this project", or type `/fde-skills:create-brd`.

To get changes after a merge, run `/plugin marketplace update fde-skills`, then update the plugin.

## How a project runs

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/map-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/map-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/map-dark.svg">
  <img src="assets/map-light.svg" width="100%" alt="Seven stages in order: Discovery, Data, Build, Validate, Documents, Deliver and Improve. Corrections from each project lead back to the start as edits you approve.">
</picture>

## Skills

Every skill is one of the parts in the picture at the top.

- **Filled part** (27 skills): based on one complete practice build in December 2026, with made-up client data.
- **Outlined part** (8 skills): drafted from general practice and not used on a project yet.

No skill has been used on a second project yet.

### Discovery and scoping

Understand the client, the user and the job, then agree the scope.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/start-client-project.svg" width="36" height="36" alt="Filled part"> | [start-client-project](skills/discovery/start-client-project/SKILL.md) | Set up a project and see which skill comes next |
| <img src="assets/parts/read-client-brief.svg" width="36" height="36" alt="Filled part"> | [read-client-brief](skills/discovery/read-client-brief/SKILL.md) | Turn a brief into a checklist and a clear user need |
| <img src="assets/parts/write-client-questions.svg" width="36" height="36" alt="Filled part"> | [write-client-questions](skills/discovery/write-client-questions/SKILL.md) | Ask only what changes the result, with fallback assumptions |
| <img src="assets/parts/plan-client-project.svg" width="36" height="36" alt="Filled part"> | [plan-client-project](skills/discovery/plan-client-project/SKILL.md) | Agree scope, exclusions, dates and what to cut first |
| <img src="assets/parts/run-discovery-call.svg" width="36" height="36" alt="Outlined part"> | [run-discovery-call](skills/discovery/run-discovery-call/SKILL.md) | Prepare for a first call and write it up. *Not used yet* |
| <img src="assets/parts/map-current-process.svg" width="36" height="36" alt="Outlined part"> | [map-current-process](skills/discovery/map-current-process/SKILL.md) | Document how the work happens today. *Not used yet* |
| <img src="assets/parts/request-data-access.svg" width="36" height="36" alt="Outlined part"> | [request-data-access](skills/discovery/request-data-access/SKILL.md) | Ask for the least data needed, safely. *Not used yet* |

### Data

Find what is wrong in the data, fix it visibly, and give it a structure.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/audit-client-data.svg" width="36" height="36" alt="Filled part"> | [audit-client-data](skills/data/audit-client-data/SKILL.md) | Find the errors that would make the numbers wrong |
| <img src="assets/parts/correct-client-data.svg" width="36" height="36" alt="Filled part"> | [correct-client-data](skills/data/correct-client-data/SKILL.md) | Fix data through named, visible rules |
| <img src="assets/parts/model-business-objects.svg" width="36" height="36" alt="Filled part"> | [model-business-objects](skills/data/model-business-objects/SKILL.md) | Build a shared data model or ontology |
| <img src="assets/parts/plan-system-connection.svg" width="36" height="36" alt="Outlined part"> | [plan-system-connection](skills/data/plan-system-connection/SKILL.md) | Move from file exports to a live, read-only feed. *Not used yet* |

### Build

Turn the data into results and a tool people can use.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/build-calculation-engine.svg" width="36" height="36" alt="Filled part"> | [build-calculation-engine](skills/build/build-calculation-engine/SKILL.md) | Write testable business logic before screens |
| <img src="assets/parts/explain-gap-drivers.svg" width="36" height="36" alt="Filled part"> | [explain-gap-drivers](skills/build/explain-gap-drivers/SKILL.md) | Show why actual differs from plan |
| <img src="assets/parts/design-first-screen.svg" width="36" height="36" alt="Filled part"> | [design-first-screen](skills/build/design-first-screen/SKILL.md) | Design a home screen that leads with the takeaway |
| <img src="assets/parts/write-interface-text.svg" width="36" height="36" alt="Filled part"> | [write-interface-text](skills/build/write-interface-text/SKILL.md) | Write short, true labels and messages |
| <img src="assets/parts/package-client-tool.svg" width="36" height="36" alt="Filled part"> | [package-client-tool](skills/build/package-client-tool/SKILL.md) | Hand over something that runs from an empty folder |

### Validate

Prove the numbers, get outside eyes, and keep every file in agreement.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/check-the-numbers.svg" width="36" height="36" alt="Filled part"> | [check-the-numbers](skills/validate/check-the-numbers/SKILL.md) | Prove results four ways |
| <img src="assets/parts/get-outside-review.svg" width="36" height="36" alt="Filled part"> | [get-outside-review](skills/validate/get-outside-review/SKILL.md) | Get a cold read from someone like the user |
| <img src="assets/parts/triage-review-feedback.svg" width="36" height="36" alt="Filled part"> | [triage-review-feedback](skills/validate/triage-review-feedback/SKILL.md) | Check, sort and answer feedback or an audit |
| <img src="assets/parts/check-deliverables-agree.svg" width="36" height="36" alt="Filled part"> | [check-deliverables-agree](skills/validate/check-deliverables-agree/SKILL.md) | Match every file to the brief and to each other |

### Client documents

Write what the client reads, signs and acts on.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/write-client-note.svg" width="36" height="36" alt="Filled part"> | [write-client-note](skills/documents/write-client-note/SKILL.md) | Write a one-page findings note for an owner |
| <img src="assets/parts/write-technical-note.svg" width="36" height="36" alt="Filled part"> | [write-technical-note](skills/documents/write-technical-note/SKILL.md) | Write up method, assumptions and limits |
| <img src="assets/parts/create-brd.svg" width="36" height="36" alt="Filled part"> | [create-brd](skills/documents/create-brd/SKILL.md) | Create a business requirements document to sign |
| <img src="assets/parts/create-ard.svg" width="36" height="36" alt="Filled part"> | [create-ard](skills/documents/create-ard/SKILL.md) | Create an architecture requirements document to sign |
| <img src="assets/parts/edit-for-plain-writing.svg" width="36" height="36" alt="Filled part"> | [edit-for-plain-writing](skills/documents/edit-for-plain-writing/SKILL.md) | Remove slogans, vagueness and an AI-written tone |
| <img src="assets/parts/write-status-update.svg" width="36" height="36" alt="Outlined part"> | [write-status-update](skills/documents/write-status-update/SKILL.md) | Report progress, risks and decisions needed. *Not used yet* |

### Present and hand over

Present the work, keep it current, and move it into daily use.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/create-client-deck.svg" width="36" height="36" alt="Filled part"> | [create-client-deck](skills/deliver/create-client-deck/SKILL.md) | Make a short deck from the finished work |
| <img src="assets/parts/rehearse-client-call.svg" width="36" height="36" alt="Filled part"> | [rehearse-client-call](skills/deliver/rehearse-client-call/SKILL.md) | Practise a demo and hard questions |
| <img src="assets/parts/update-after-change.svg" width="36" height="36" alt="Filled part"> | [update-after-change](skills/deliver/update-after-change/SKILL.md) | Update every file in the right order |
| <img src="assets/parts/propose-next-modules.svg" width="36" height="36" alt="Filled part"> | [propose-next-modules](skills/deliver/propose-next-modules/SKILL.md) | Size and order what to build next |
| <img src="assets/parts/plan-go-live.svg" width="36" height="36" alt="Outlined part"> | [plan-go-live](skills/deliver/plan-go-live/SKILL.md) | Move from pilot to daily use. *Not used yet* |
| <img src="assets/parts/train-client-users.svg" width="36" height="36" alt="Outlined part"> | [train-client-users](skills/deliver/train-client-users/SKILL.md) | Teach users their real tasks. *Not used yet* |
| <img src="assets/parts/write-support-runbook.svg" width="36" height="36" alt="Outlined part"> | [write-support-runbook](skills/deliver/write-support-runbook/SKILL.md) | Hand over daily support. *Not used yet* |

### Improvement loop

Record corrections and turn them into better skills.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/log-correction.svg" width="36" height="36" alt="Filled part"> | [log-correction](skills/improve/log-correction/SKILL.md) | Record a correction and its cause |
| <img src="assets/parts/run-project-retro.svg" width="36" height="36" alt="Filled part"> | [run-project-retro](skills/improve/run-project-retro/SKILL.md) | Turn corrections into skill edits to approve |

## How the skills improve

1. **Log.** During a project, `log-correction` records each correction and its cause in `project-log.md`, in the client project's own folder.
2. **Review.** At the end, `run-project-retro` sorts the corrections. Was a rule missing, ignored, or wrong?
3. **Propose.** It opens a pull request here with the edits and an updated [track record](TRACK-RECORD.md).
4. **Approve.** You merge what you agree with. Nothing changes without that.
5. **Compare.** The track record shows whether corrections are falling from one project to the next.

## Rules for this repository

- No client names, figures, quotes or files. Examples are invented.
- Before each commit, run `python3 scripts/check_skills.py`. To block client names, list them in `private-words.txt`, one per line. Git ignores that file.
- `scripts/find_terms.py` finds old wording or figures across Word, PowerPoint, text and zip files.
- When a skill is added, removed or used for the first time, redraw the pictures: `cd assets/source && npm install && npm run make`.
