# Contributing

The skills come from real use, so a change needs a reason from a project, not only a good idea. The owner reviews and merges every change.

## Suggest something

Open an issue before a pull request. There is a form for improving a skill and one for proposing a new one. Suggestions that come from using a skill on real work are the most useful.

**Never include client information** in an issue, commit or pull request: no names, figures, quotes or file contents, even disguised. Describe the problem generally, and invent any example.

## Change a skill

1. Make a branch, and edit one skill per commit. Say in the commit what went wrong without the change.
2. If you add, remove or first use a skill, update these in the same commit:
   - its row and the counts in `README.md`
   - its row in `start-client-project`
   - the pictures (see below)
3. Add a line to `CHANGELOG.md`, and raise the version in `.claude-plugin/plugin.json`.
4. If the change comes from a project retro, update `TRACK-RECORD.md`: the project's row, the types of correction, and the watchlist. Other changes leave it alone.
5. Run the checks, then open a pull request.

`run-project-retro` does all of this for corrections logged during a project.

## Run the checks

```
python3 scripts/check_skills.py
python3 -m unittest discover tests
```

They need Python 3.10 or later and nothing else. List your clients' names, people, products and places in `private-words.txt`, one per line. The check fails without that list, because a clean result would mean nothing. Git ignores the file. Never commit it. If you have no client work to protect, add `--no-private-words`.

GitHub runs the same checks on every pull request, except for client names, and confirms that the pictures match the skills.

## Redraw the pictures

The banner, map and icons are drawn from the skills folder. Don't edit them by hand. A new skill needs its own icon: choose one from [Tabler Icons](https://tabler.io/icons) that no other skill uses, and add its name to `ICONS` in `assets/source/make-art.mjs`. You need Node 22 and internet access:

```
cd assets/source && npm ci && npm run make
```

## Style guide

**What every skill does**

- Does one job that someone would ask for by name.
- Has a description that starts with "Use" and says when to use it, in words a person would type.
- Says what "done" looks like, with a check that produces evidence. "Be careful" isn't a check.
- Stays under 100 lines. Longer detail goes in the skill's own `references/` folder.
- Ends with the "Status: drafted from general practice" note until it has been used on a project.

**What a skill never lets Claude do**

- Change client data silently. Each correction is a named rule that keeps the original value.
- Fill in a signature, approval, price, date or name that nobody gave.
- Send a message for the person, unless they said so.
- State a finding more strongly than the records support.
- Say something was checked when it wasn't.

**How it is written**

- Plain words, full sentences, and an example where a rule could be misread.
- The reason for a rule, when it isn't obvious. Rules with reasons are followed better.
- No slogans, hype words or em dashes.
- Amounts written as `\$5`, or Claude Code may replace them.

## Versions

The first number stays at 0 until the skills have been used on a second project. The second number goes up when a skill is added, removed or renamed. The third goes up for any other change to a skill.

By contributing, you agree that your work is shared under the same [MIT license](LICENSE).
