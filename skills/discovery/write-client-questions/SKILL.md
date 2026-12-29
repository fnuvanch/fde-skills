---
name: write-client-questions
description: Use when a brief or dataset is unclear and the client or manager needs to be asked something. Writes a short email of questions that change the result, each with a fallback assumption.
---

# Write client questions

Ask only what would change a number, a recommendation or the scope. If either answer leads to the same work, don't ask.

For each question, include:

1. The question, answerable in one line.
2. Why it matters, with what you saw in the data.
3. What you will assume if there is no reply.

Example: "Do the driver rates include fuel? If so, trip costs are about right as recorded. If I don't hear back I'll assume they do."

Keep it to about five questions, most important first. Draft it in the sender's voice. The person sends it unless they say otherwise.

Then keep working on the assumptions. Record each one in `assumptions.md`:

| Assumption | Value used | Setting in the code | What it affects | Confirmed by | Date |
|---|---|---|---|---|---|

A manager's answer isn't the client's answer, so name who confirmed it. When an answer arrives, update the row and the setting, and list which figures moved. If they did, use `update-after-change`. An answer isn't a correction, so it doesn't go in the log.
