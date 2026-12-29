---
name: run-outside-review
description: Use to get a cold read of a first version, or when feedback or an audit arrives from a client, reviewer or colleague. Checks each point, protects choices already made, and reports what changed or was declined.
---

# Run an outside review

Your own checks confirm that the work does what you meant. They rarely notice that you meant the wrong thing. Get a review at the first working version, because later every fix has to be repeated in each document. Get another before sending.

If feedback has already arrived, go to part 2.

## 1. Ask for it

**Who:** someone who hasn't followed the work and is close to the real user. A dispatcher is a better reader of a dispatcher's tool than another engineer.

**What they get:** two sentences on who the user is and what they need, then the tool or document. No tour, no explanation.

**Ask:**

1. What is this telling you?
2. What would you do next?
3. What is confusing, or unnecessary?
4. What did you expect to find and didn't?
5. For documents: which part sounds generic or machine-written?

You prepare this, and the person runs it. Remind them not to defend the work while the reader answers, because the confusion is the result.

Check that sharing is allowed before sending client data outside the team. Use made-up or masked data if it isn't.

If nobody is available, tell the person. As a weaker substitute, give a fresh Claude session only the two sentences and the product, and say that is what was done.

## 2. Work through what comes back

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

5. **Log** every point once with `log-correction`, including the declined ones.
6. **Change** the tool first, then follow `update-after-change`.
7. **Report** in one short list: fixed, declined and why, needs a decision.

Don't paste in a reviewer's code or wording unchecked. It can bring its own errors.
