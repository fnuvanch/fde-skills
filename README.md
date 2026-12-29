# FDE skills

35 skills for Claude that cover forward deployed engineering work, from a client's first brief to a tool in daily use. Each skill does one job. Start with `start-client-project` if you aren't sure which one you need.

**Basis** shows where a skill comes from:

- **Project** (27): based on work done and corrected during one complete practice build in December 2026, with made-up client data.
- **General practice** (8): drafted from common practice and not yet used on a project.

None of these skills has been used on a second project yet.

## Install

In Claude Code, with a GitHub login that can read this private repository:

```
/plugin marketplace add fnuvanch/fde-skills
/plugin install fde-skills@fde-skills
```

After merging changes, run `/plugin marketplace update fde-skills`, then update the plugin.

Then ask in plain words, such as "create a BRD for this project", or type `/fde-skills:create-brd`.

## Skills

### Discovery and scoping

Understand the client, the user and the job, then agree the scope.

| Skill | Use it to | Basis |
|---|---|---|
| [start-client-project](skills/discovery/start-client-project/SKILL.md) | Set up a project and see which skill comes next | Project |
| [read-client-brief](skills/discovery/read-client-brief/SKILL.md) | Turn a brief into a checklist and a clear user need | Project |
| [write-client-questions](skills/discovery/write-client-questions/SKILL.md) | Ask only what changes the result, with fallback assumptions | Project |
| [plan-client-project](skills/discovery/plan-client-project/SKILL.md) | Agree scope, exclusions, dates and what to cut first | Project |
| [run-discovery-call](skills/discovery/run-discovery-call/SKILL.md) | Prepare for a first call and write it up | General practice |
| [map-current-process](skills/discovery/map-current-process/SKILL.md) | Document how the work happens today | General practice |
| [request-data-access](skills/discovery/request-data-access/SKILL.md) | Ask for the least data needed, safely | General practice |

### Data

Find what is wrong in the data, fix it visibly, and give it a structure.

| Skill | Use it to | Basis |
|---|---|---|
| [audit-client-data](skills/data/audit-client-data/SKILL.md) | Find the errors that would make the numbers wrong | Project |
| [correct-client-data](skills/data/correct-client-data/SKILL.md) | Fix data through named, visible rules | Project |
| [model-business-objects](skills/data/model-business-objects/SKILL.md) | Build a shared data model or ontology | Project |
| [plan-system-connection](skills/data/plan-system-connection/SKILL.md) | Move from file exports to a live, read-only feed | General practice |

### Build

Turn the data into results and a tool people can use.

| Skill | Use it to | Basis |
|---|---|---|
| [build-calculation-engine](skills/build/build-calculation-engine/SKILL.md) | Write testable business logic before screens | Project |
| [explain-gap-drivers](skills/build/explain-gap-drivers/SKILL.md) | Show why actual differs from plan | Project |
| [design-first-screen](skills/build/design-first-screen/SKILL.md) | Design a home screen that leads with the takeaway | Project |
| [write-interface-text](skills/build/write-interface-text/SKILL.md) | Write short, true labels and messages | Project |
| [package-client-tool](skills/build/package-client-tool/SKILL.md) | Hand over something that runs from an empty folder | Project |

### Validate

Prove the numbers, get outside eyes, and keep every file in agreement.

| Skill | Use it to | Basis |
|---|---|---|
| [check-the-numbers](skills/validate/check-the-numbers/SKILL.md) | Prove results four ways | Project |
| [get-outside-review](skills/validate/get-outside-review/SKILL.md) | Get a cold read from someone like the user | Project |
| [triage-review-feedback](skills/validate/triage-review-feedback/SKILL.md) | Check, sort and answer feedback or an audit | Project |
| [check-deliverables-agree](skills/validate/check-deliverables-agree/SKILL.md) | Match every file to the brief and to each other | Project |

### Client documents

Write what the client reads, signs and acts on.

| Skill | Use it to | Basis |
|---|---|---|
| [write-client-note](skills/documents/write-client-note/SKILL.md) | Write a one-page findings note for an owner | Project |
| [write-technical-note](skills/documents/write-technical-note/SKILL.md) | Write up method, assumptions and limits | Project |
| [create-brd](skills/documents/create-brd/SKILL.md) | Create a business requirements document to sign | Project |
| [create-ard](skills/documents/create-ard/SKILL.md) | Create an architecture requirements document to sign | Project |
| [edit-for-plain-writing](skills/documents/edit-for-plain-writing/SKILL.md) | Remove slogans, vagueness and an AI-written tone | Project |
| [write-status-update](skills/documents/write-status-update/SKILL.md) | Report progress, risks and decisions needed | General practice |

### Present and hand over

Present the work, keep it current, and move it into daily use.

| Skill | Use it to | Basis |
|---|---|---|
| [create-client-deck](skills/deliver/create-client-deck/SKILL.md) | Make a short deck from the finished work | Project |
| [rehearse-client-call](skills/deliver/rehearse-client-call/SKILL.md) | Practise a demo and hard questions | Project |
| [update-after-change](skills/deliver/update-after-change/SKILL.md) | Update every file in the right order | Project |
| [propose-next-modules](skills/deliver/propose-next-modules/SKILL.md) | Size and order what to build next | Project |
| [plan-go-live](skills/deliver/plan-go-live/SKILL.md) | Move from pilot to daily use | General practice |
| [train-client-users](skills/deliver/train-client-users/SKILL.md) | Teach users their real tasks | General practice |
| [write-support-runbook](skills/deliver/write-support-runbook/SKILL.md) | Hand over daily support | General practice |

### Improvement loop

Record corrections and turn them into better skills.

| Skill | Use it to | Basis |
|---|---|---|
| [log-correction](skills/improve/log-correction/SKILL.md) | Record a correction and its cause | Project |
| [run-project-retro](skills/improve/run-project-retro/SKILL.md) | Turn corrections into skill edits to approve | Project |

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
