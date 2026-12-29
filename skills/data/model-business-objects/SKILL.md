---
name: model-business-objects
description: Use when messy files need a shared data model or ontology. Turns tables into named business objects, properties and links that calculations, screens and later tools can all use.
---

# Model business objects

Model the business, using the client's own nouns, such as order, job and part, or patient, visit and claim. If the employer has a standard for this, follow it.

1. **Objects.** For each: what one is, its key, which file it comes from, and its properties with units.
2. **Links.** Name each as a verb, such as "job fulfils order". Note one-to-one, one-to-many, and whether it can be missing.
3. **Inferred links.** Where the files don't state a link, record the clue used and a real example, and mark it as inferred. People will ask how you worked it out.
4. **Source.** Each object keeps its file and row, so any figure can be traced back.

Write it down in two tables, kept beside the code:

| Object | One of these is | Key | Source file | Properties and units |
|---|---|---|---|---|
| Trip | One truck's journey for one booking | trip_id | trips.csv | distance (miles), started (date) |

| From | Link | To | How many | Can be missing? | Stated or inferred, and the clue |
|---|---|---|---|---|---|
| Trip | fulfils | Booking | Many to one | No | Inferred: same truck and date, 212 of 215 trips |

Make the calculations travel these links. A model that only appears in a diagram soon disagrees with the code.

Checks: no broken links, counts match the source files, every inferred link is reviewed, and required links are never empty.

Export to a standard format only if someone will use it. Keep the model out of the main user's way, under settings or a technical page.
