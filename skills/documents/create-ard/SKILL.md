---
name: create-ard
description: Use when asked for an ARD or architecture requirements document, or for technical sign-off on a client build. Produces about three pages linking architecture requirements to business needs, gaps and tests.
---

# Create an ARD

"ARD" can mean architecture requirements document or something else, and is close to ADR, a record of one decision. If it isn't clear, use architecture requirements and say so.

The reader is the engineer or manager who takes responsibility for running this. Read the code before writing. Describe what exists, not what was planned.

## Template

**Title, version, date, prepared by**

1. **Summary.** What is built, how many requirements are in place, partly in place and proposed, and what is needed before daily use.
2. **Architecture.** Today, and proposed for live use. One small diagram each, or a short list from source to screen.
3. **Requirements.**

| ID | Requirement | Serves | Evidence | Status |
|---|---|---|---|---|
| A1 | Every cost traces to a source row | B1 | Order page, "records" | In place |
| A2 | A failed check stops the load | B1 | Warns only today | Partly in place |

4. **Design decisions.** Choice, reason, and real cost. "None known" isn't a trade-off.
5. **Known gaps.** Including fixed dates, missing logins, and no history.

| ID | Gap | Effect | Requirement | Status |
|---|---|---|---|---|
| G1 | A failed check doesn't stop the load | Wrong figures could be shown | A2 | Open |

   Status is open, closed, or accepted, with who accepted it. `plan-go-live` checks this table.

6. **Acceptance tests** to pass before going live.
7. **Open items.** Hosting, owner, support.
8. **Approval.** Name, title, signature, date.

## Rules

- Every requirement points to a BRD ID. If it serves none, question it.
- Counts in the summary match the table.
- Leave unknown names, prices, hosting and dates blank.
- When the code changes, check the "partly in place" rows first, since those go out of date soonest.
