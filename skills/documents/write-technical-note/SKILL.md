---
name: write-technical-note
description: Use when writing an internal or technical note about a client build, covering assumptions, data issues, validation and limits for a manager, engineer or the next person on the project.
---

# Write a technical note

Two pages at most, for someone who will question the method. Use exact, professional sentences.

## Sections

1. **Summary:** result, recommendation, and one line on confidence.
2. **How to run the tool:** complete steps, and one good record to open first.
3. **Design decisions:** each with its reason. Include where you departed from the client's instruction.
4. **Data issues and treatment,** shortened from `data-issues.md`, with the same counts and values:

| Issue | Where it appears | Treatment |
|---|---|---|
| Fuel is charged to one truck | fuel.csv: 12 fill-ups, \$4,300 | Each truck is charged by miles driven |

5. **Assumptions:** confirmed, and by whom, then unconfirmed, and what each could affect.
6. **Validation:** what was reconciled, worked by hand and recalculated. Explain any two correct figures that look as if they disagree.
7. **Known limits:** including anything fixed in the code and any check that warns but doesn't stop.
8. **Out of scope.**
9. **Next steps:** what is needed before daily use, then what could follow.

Admit gaps here before someone finds them. Agree the voice first: "I", "we" or the company. Finish with `edit-for-plain-writing`.
