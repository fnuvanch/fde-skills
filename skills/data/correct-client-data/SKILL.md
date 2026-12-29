---
name: correct-client-data
description: Use when fixing or adjusting errors found in client data. Makes each correction a named, visible rule that keeps the original value and can be explained to the client.
---

# Correct client data

Clients often distrust their numbers already. Silent fixes make that worse.

For each problem choose one treatment:

- **Correct** when the files support a better value. Example: hours that become normal, and match the estimate, once divided by ten.
- **Regroup** when the records are right but the unit is wrong.
- **Reallocate** when a cost is real but charged to the wrong place. Show where the rest went, such as stock.
- **Exclude** from a measure, and report it separately, such as open work.
- **Flag and leave** when it looks odd and nothing supports a better value. Don't guess.

Write each as a named rule in code, with: the test that selects rows, the original value, the new value, the reason, the source rows, and the effect in money. Apply rules in a fixed order.

Then:

- Show original and corrected values side by side in the product.
- Show how the headline moves, rule by rule, from the system's answer to yours.
- Check that total before, plus every effect, equals total after.
- Test that a rule doesn't catch rows it shouldn't.

If you depart from what the client told you to do, limit it to the case that needs it, show both results, and say so in the client note.
