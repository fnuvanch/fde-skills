---
name: create-brd
description: Use when asked for a BRD or business requirements document, or when a client needs to sign off on what a tool must do. Produces about two pages of checkable requirements with a sign-off block.
---

# Create a BRD

The reader is the business owner who signs it. They should be able to check each requirement without an engineer. Aim for two pages. Take terms and figures from the approved client note and tool.

## Template

**Title, version, date, prepared by**

1. **Summary.** The problem, the result so far, and what this document approves. Three or four sentences.
2. **Action items or goals.** What the business will do with it.
3. **Requirements.**

| ID | The business needs to | How to check it | Status |
|---|---|---|---|
| B1 | See profit for each order | Open Orders and choose any order | In place |
| B2 | Be warned when a margin falls | An alert names the customer | Proposed |

4. **Business rules.** How profit, returns and open work are counted, in plain words, with a space to initial each. Mark any rule that differs from what the client asked for.
5. **Out of scope.**
6. **Needed from the client** before proposed work starts.
7. **Approval.** Name, title, signature, date, for each side.

## Rules

- One need per row. If it contains "and", consider splitting it.
- State the need, not the technology. That belongs in the ARD.
- Status is honest: in place, partly in place, or proposed. The ARD uses the same three.
- Leave signatures, dates, prices and signers' names blank unless given to you. Never fill in an approval.
- Keep IDs stable once shared. If they change, update everything that cites them.
- Note who really confirmed each rule. A manager's confirmation isn't the client's.

Render it and check that the signature block isn't alone on a page. Follow with `create-ard` if engineering also needs to sign.
