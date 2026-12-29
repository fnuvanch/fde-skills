---
name: build-calculation-engine
description: Use when writing the business logic behind a client tool, such as costing, margin or utilization. Keeps rules, assumptions and tests separate from screens so results can be trusted and changed.
---

# Build a calculation engine

Finish and prove this before designing screens. Screens built on moving numbers get rebuilt.

- **Stages:** load, correct, calculate, explain, present. Each can be run and tested alone.
- **Follow the money.** Calculate at the level the customer is billed, then roll up and drill down.
- **Use the value in force on the day**, for rates, prices and versions.
- **One assumptions file.** Target margins, dates, rates and thresholds live there. Test it by changing a value and checking that every result and screen follows.
- **No findings in the code.** Don't hard-code the customer, machine or date you happened to discover. Work it out from the data, so the tool still works next month.
- **Keep unrounded values** until display.
- **Keep the trail.** Every result holds the source rows that made it.

Handle data you don't have yet: zero sales, no estimate, no problem customers, an empty file. Return a clear state, not a crash.

Tests to ship: totals against the source, a few records worked by hand, each correction rule, and the empty cases. Then use `check-the-numbers`.
