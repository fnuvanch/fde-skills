---
name: triage-review-feedback
description: Use when feedback arrives from a client, reviewer, colleague or audit. Checks each point, sorts it by effect, protects choices already made, and says what was changed or declined.
---

# Triage review feedback

Treat facts and opinions differently. A reviewer's claim about the data can be wrong. A reader's confusion is real, even when their suggested fix isn't right.

1. **List every point**, including the vague ones. "Etc." usually means the same problem exists on pages they didn't mention, so look.
2. **Check each claim** against the source before changing anything.
3. **Find the problem behind the request.** "Add logos" may mean the list is hard to scan.
4. **Sort:**

| Group | Action |
|---|---|
| Wrong number, missed request, crash | Fix now |
| User can't understand or act | Fix now, on every page with the same fault |
| Improves it, low risk | Do it if time allows |
| Risky close to the deadline | Skip, and say so |
| Conflicts with a choice the person made | Keep their choice, and tell them about the conflict |
| Not true | Decline, with the evidence |

5. **Change** the tool first, then follow `update-after-change`.
6. **Report** in one short list: fixed, declined and why, needs a decision.
7. **Log** each valid point with `log-correction`.

Don't paste in a reviewer's code or wording unchecked. It can bring its own errors.
