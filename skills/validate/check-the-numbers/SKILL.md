---
name: check-the-numbers
description: Use before showing any calculated figure to a client, or when asked if the numbers are right. Proves results by reconciling to source, hand calculation and an independent recalculation.
---

# Check the numbers

Do all four. Each catches errors the others miss.

1. **Reconcile.** Totals equal the source files, after listing every correction. Explain any difference, even two cents.
2. **Work by hand.** Take three records from the raw rows: a normal one, the largest, and the ugliest.
3. **Calculate again.** Have a new subagent or session write separate code for the headline result. Give it only the raw files, the correction rules and the definition of the result, never the first code or its answers. A second try in the same conversation repeats the first one's mistakes. Compare record by record, not just totals.
4. **Try to break it.** Change an assumption, remove the problem customer, empty a file. Results should move the way you predicted.

Also check:

- If the gap was split into causes, they add up to the whole gap on every record.
- Percentages have the right base.
- Counts say what they count. Jobs and orders are different things.
- Small negatives aren't shown as zero.
- Two correct figures that look contradictory have a written explanation.

For anything an AI model produced, use `evaluate-ai-output` as well.

Report what was checked, how, and the result, including what couldn't be checked. Save the checks as tests in the tool, so that they run on every change.
