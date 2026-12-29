---
name: clean-client-data
description: Use when a client's data export arrives, or when errors in it need fixing. Finds duplicates, split records, typing errors and stale values, then corrects each with a named, visible rule that keeps the original.
---

# Clean client data

Never edit the files in `raw/`. Clients often distrust their numbers already, and silent fixes make that worse.

## 1. Profile each file

What one row is, row count, date range, key, blanks, duplicates, and which rows match nothing in the other files. State the meaning of a row in one sentence. If you can't, ask.

## 2. Look for these

| Problem | How it shows |
|---|---|
| Wrong unit | One real event split across several rows, or one row covering several |
| Unfinished work | Cost or activity recorded with no result yet, counted as a loss |
| Typing error | Physically impossible values, such as 50 hours in a day |
| Wrong version | Drafts or replaced records counted as final |
| Dated values | Two prices or rates for one item, each with a start date |
| One-off event | A single accident raising the average for unrelated records |
| Separate reversals | Refunds, returns or cancellations recorded far from the original |
| Stale standard | Estimates using last year's figures |
| Quantity mismatch | More used than ever existed |
| Same thing, two names | One customer or item under several spellings |

For costing, pricing or margin work, read `references/costing-and-margin.md` too.

Then read the free-text notes. They explain patterns, and sometimes blame the wrong cause, so test the blame against the records.

## 3. Record the issues in `data-issues.md`

| ID | Issue | File and field | Count | Value | Evidence | Treatment | Status |
|---|---|---|---|---|---|---|---|

Status is open, treated, or left as is. Rank by effect on the headline. Separate errors from things that are only unusual. Say what the files cannot answer at all.

## 4. Choose one treatment for each

- **Correct** when the files support a better value. Example: hours that become normal, and match the estimate, once divided by ten.
- **Regroup** when the records are right but the unit is wrong.
- **Reallocate** when an amount is real but recorded against the wrong thing. Show where the rest went.
- **Exclude** from a measure, and report it separately, such as open work.
- **Flag and leave** when it looks odd and nothing supports a better value. Don't guess.

Write each as a named rule in code, carrying its ID, with: the test that selects rows, the original value, the new value, the reason, the source rows, and the effect on the headline. Apply rules in a fixed order.

## 5. Prove it

- Show original and corrected values side by side in the product.
- Show how the headline moves, rule by rule, from the system's answer to yours.
- Check that total before, plus every effect, equals total after.
- Test that a rule doesn't catch rows it shouldn't.

If you depart from what the client told you to do, limit it to the case that needs it, show both results, and say so in the client note.
