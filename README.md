<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="The letters FDE cut from sheet metal, surrounded by 35 nested metal parts, one for each skill, each stamped with its own icon">
</picture>

# FDE skills

[![Check skills](https://github.com/fnuvanch/fde-skills/actions/workflows/check.yml/badge.svg)](https://github.com/fnuvanch/fde-skills/actions/workflows/check.yml)

35 skills for Claude that take a client project from the first vague brief to a tool people use every day. Each skill does one job. `start-client-project` tells you which one comes next.

## Install

In Claude Code:

```
/plugin marketplace add fnuvanch/fde-skills
/plugin install fde-skills@fde-skills
```

Then ask in plain words, such as "create a BRD for this project", or type `/fde-skills:create-brd`.

To get changes after a merge, run `/plugin marketplace update fde-skills`, then update the plugin. The [changelog](CHANGELOG.md) lists what changed, including new names.

<details>
<summary>Use them in Codex, Cursor or another AI tool</summary>

Each skill is a plain Markdown file in the open [Agent Skills](https://agentskills.io) format. If your tool supports that format, this copies the skills into your project. It needs Node, and asks which tool you use:

```
npx skills add fnuvanch/fde-skills
```

For any other assistant, open a skill's `SKILL.md`, and paste everything below the second `---` line into the chat with your request.

Two things differ outside Claude Code. The skills marked "Not used yet" may load by themselves. Where a skill says `${CLAUDE_SKILL_DIR}`, read it as the folder that holds that `SKILL.md`.

</details>

## How a project runs

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/map-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/map-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/map-dark.svg">
  <img src="assets/map-light.svg" width="100%" alt="Seven stages in order: Discovery, Data, Build, Validate, Documents, Deliver and Improve. Corrections from each project lead back to the start as edits you approve.">
</picture>

### What a project folder looks like

`start-client-project` sets this up from a [starter folder](skills/discovery/start-client-project/assets/starter-project), and the other skills keep it up to date:

```
client-project/
├── raw/                 Original files, never edited
├── deliverables/        Current versions only
├── archive/             Dated earlier versions, and anything already sent
├── brief-checklist.md   Who the user is, and every request
├── assumptions.md       Each assumption, its value and who confirmed it
├── data-issues.md       Each data problem and how it was treated
└── project-log.md       Each correction and its cause
```

## Skills

Every skill is one of the parts in the picture at the top, with its own icon and the color of its stage.

- **Filled part** (23 skills): based on one complete practice build in December 2026, with made-up client data.
- **Outlined part** (12 skills): drafted from general practice and not used on a project yet. Claude won't open these by itself. Type the name, such as `/fde-skills:run-discovery-call`.

An outlined part is filled in after three things: the skill has been used on a project, it has been corrected from what happened, and the owner has merged that change. Being well written isn't enough.

No skill has been used on a second project yet.

### Discovery and scoping

Understand the client, the user and the job, then agree the scope.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/start-client-project.svg" width="44" height="44" alt="Filled part"> | [start-client-project](skills/discovery/start-client-project/SKILL.md) | Read the brief, set up the project and see which skill comes next |
| <img src="assets/parts/write-client-questions.svg" width="44" height="44" alt="Filled part"> | [write-client-questions](skills/discovery/write-client-questions/SKILL.md) | Ask only what changes the result, with fallback assumptions |
| <img src="assets/parts/plan-client-project.svg" width="44" height="44" alt="Filled part"> | [plan-client-project](skills/discovery/plan-client-project/SKILL.md) | Agree scope, exclusions, dates and what to cut first |
| <img src="assets/parts/run-discovery-call.svg" width="44" height="44" alt="Outlined part"> | [run-discovery-call](skills/discovery/run-discovery-call/SKILL.md) | Prepare for a first call and write it up. *Not used yet* |
| <img src="assets/parts/map-current-process.svg" width="44" height="44" alt="Outlined part"> | [map-current-process](skills/discovery/map-current-process/SKILL.md) | Document how the work happens today. *Not used yet* |
| <img src="assets/parts/request-data-access.svg" width="44" height="44" alt="Outlined part"> | [request-data-access](skills/discovery/request-data-access/SKILL.md) | Ask for the least data needed, safely. *Not used yet* |

### Data

Find what is wrong in the data, fix it visibly, and give it a structure.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/clean-client-data.svg" width="44" height="44" alt="Filled part"> | [clean-client-data](skills/data/clean-client-data/SKILL.md) | Find the errors in an export and fix each through a visible rule |
| <img src="assets/parts/extract-document-data.svg" width="44" height="44" alt="Outlined part"> | [extract-document-data](skills/data/extract-document-data/SKILL.md) | Pull facts from PDFs and emails, with a quote behind each. *Not used yet* |
| <img src="assets/parts/match-duplicate-records.svg" width="44" height="44" alt="Outlined part"> | [match-duplicate-records](skills/data/match-duplicate-records/SKILL.md) | Match the same customer or item across systems. *Not used yet* |
| <img src="assets/parts/model-business-objects.svg" width="44" height="44" alt="Filled part"> | [model-business-objects](skills/data/model-business-objects/SKILL.md) | Build a shared data model or ontology |
| <img src="assets/parts/plan-system-connection.svg" width="44" height="44" alt="Outlined part"> | [plan-system-connection](skills/data/plan-system-connection/SKILL.md) | Move from file exports to a live, read-only feed. *Not used yet* |
| <img src="assets/parts/plan-write-back.svg" width="44" height="44" alt="Outlined part"> | [plan-write-back](skills/data/plan-write-back/SKILL.md) | Change records in a live system safely. *Not used yet* |

### Build

Turn the data into results and a tool people can use.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/build-calculation-engine.svg" width="44" height="44" alt="Filled part"> | [build-calculation-engine](skills/build/build-calculation-engine/SKILL.md) | Write testable business logic before screens |
| <img src="assets/parts/explain-gap-drivers.svg" width="44" height="44" alt="Filled part"> | [explain-gap-drivers](skills/build/explain-gap-drivers/SKILL.md) | Show why actual differs from plan |
| <img src="assets/parts/design-client-screens.svg" width="44" height="44" alt="Filled part"> | [design-client-screens](skills/build/design-client-screens/SKILL.md) | Design screens and wording that lead with the takeaway |
| <img src="assets/parts/package-client-tool.svg" width="44" height="44" alt="Filled part"> | [package-client-tool](skills/build/package-client-tool/SKILL.md) | Hand over something that runs from an empty folder |

### Validate

Prove the numbers, get outside eyes, and keep every file in agreement.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/check-the-numbers.svg" width="44" height="44" alt="Filled part"> | [check-the-numbers](skills/validate/check-the-numbers/SKILL.md) | Prove results four ways |
| <img src="assets/parts/run-outside-review.svg" width="44" height="44" alt="Filled part"> | [run-outside-review](skills/validate/run-outside-review/SKILL.md) | Get a cold read, then check and answer the feedback |
| <img src="assets/parts/evaluate-ai-output.svg" width="44" height="44" alt="Outlined part"> | [evaluate-ai-output](skills/validate/evaluate-ai-output/SKILL.md) | Measure how often an AI model is right, and set a pass mark. *Not used yet* |
| <img src="assets/parts/check-deliverables-agree.svg" width="44" height="44" alt="Filled part"> | [check-deliverables-agree](skills/validate/check-deliverables-agree/SKILL.md) | Match every file to the brief and to each other |

### Client documents

Write what the client reads, signs and acts on.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/write-client-note.svg" width="44" height="44" alt="Filled part"> | [write-client-note](skills/documents/write-client-note/SKILL.md) | Write a one-page findings note for an owner |
| <img src="assets/parts/write-technical-note.svg" width="44" height="44" alt="Filled part"> | [write-technical-note](skills/documents/write-technical-note/SKILL.md) | Write up method, assumptions and limits |
| <img src="assets/parts/create-brd.svg" width="44" height="44" alt="Filled part"> | [create-brd](skills/documents/create-brd/SKILL.md) | Create a business requirements document to sign |
| <img src="assets/parts/create-ard.svg" width="44" height="44" alt="Filled part"> | [create-ard](skills/documents/create-ard/SKILL.md) | Create an architecture requirements document to sign |
| <img src="assets/parts/edit-for-plain-writing.svg" width="44" height="44" alt="Filled part"> | [edit-for-plain-writing](skills/documents/edit-for-plain-writing/SKILL.md) | Remove slogans, vagueness and an AI-written tone |
| <img src="assets/parts/write-status-update.svg" width="44" height="44" alt="Outlined part"> | [write-status-update](skills/documents/write-status-update/SKILL.md) | Report progress, risks and decisions needed. *Not used yet* |

### Present and hand over

Present the work, keep it current, and move it into daily use.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/create-client-deck.svg" width="44" height="44" alt="Filled part"> | [create-client-deck](skills/deliver/create-client-deck/SKILL.md) | Make a short deck from the finished work |
| <img src="assets/parts/rehearse-client-call.svg" width="44" height="44" alt="Filled part"> | [rehearse-client-call](skills/deliver/rehearse-client-call/SKILL.md) | Practise a demo and hard questions |
| <img src="assets/parts/update-after-change.svg" width="44" height="44" alt="Filled part"> | [update-after-change](skills/deliver/update-after-change/SKILL.md) | Update every file in the right order |
| <img src="assets/parts/propose-next-modules.svg" width="44" height="44" alt="Filled part"> | [propose-next-modules](skills/deliver/propose-next-modules/SKILL.md) | Size and order what to build next |
| <img src="assets/parts/plan-go-live.svg" width="44" height="44" alt="Outlined part"> | [plan-go-live](skills/deliver/plan-go-live/SKILL.md) | Move from pilot to daily use. *Not used yet* |
| <img src="assets/parts/train-client-users.svg" width="44" height="44" alt="Outlined part"> | [train-client-users](skills/deliver/train-client-users/SKILL.md) | Teach users their real tasks. *Not used yet* |
| <img src="assets/parts/write-support-runbook.svg" width="44" height="44" alt="Outlined part"> | [write-support-runbook](skills/deliver/write-support-runbook/SKILL.md) | Hand over daily support. *Not used yet* |

### Improvement loop

Record corrections and turn them into better skills.

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Skill | Use it to |
|---|---|---|
| <img src="assets/parts/log-correction.svg" width="44" height="44" alt="Filled part"> | [log-correction](skills/improve/log-correction/SKILL.md) | Record a correction and its cause |
| <img src="assets/parts/run-project-retro.svg" width="44" height="44" alt="Filled part"> | [run-project-retro](skills/improve/run-project-retro/SKILL.md) | Turn corrections into skill edits to approve |

## How the skills improve

1. **Log.** During a project, `log-correction` records each correction and its cause in `project-log.md`, in the client project's own folder.
2. **Review.** At the end, `run-project-retro` sorts the corrections. Was a rule missing, ignored, or wrong?
3. **Propose.** It opens a pull request here with the edits and an updated [track record](TRACK-RECORD.md).
4. **Approve.** You merge what you agree with. Nothing changes without that.
5. **Compare.** The track record shows whether corrections are falling from one project to the next.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. It covers how to suggest a change, the style guide, the checks and how to redraw the pictures. The main rule is that no client information goes in this repository, even disguised.

## License

[MIT](LICENSE). You can use, change and share these skills, including at work, if you keep the license notice. Most icons come from [Tabler Icons](https://tabler.io/icons), also under the [MIT license](assets/ICON-LICENSE).
