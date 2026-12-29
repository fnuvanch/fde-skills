---
name: map-current-process
description: Use to document how a client's work happens today, before designing a change. Produces a step table showing people, systems, handoffs, delays and where data goes wrong.
disable-model-invocation: true
---

# Map the current process

Map what happens, not what the procedure says. Follow one real item, such as a single order, from start to finish, and talk to the person who does each step.

| Step | Who | System or paper | What goes in | What comes out | Usual time | What goes wrong |
|---|---|---|---|---|---|---|

Then mark:

- **Retyping:** the same data entered twice. Errors start here.
- **Waiting:** where the item sits, and for whom.
- **Workarounds:** private spreadsheets, sticky notes, "just ask Sam". These show where the system fails.
- **Late entry:** data typed hours or days after the event.
- **Decisions:** who decides, with what information.

Check the map with two people who do the work. If they disagree, record both versions, since that is a finding.

End with the one or two steps where better information would change a decision. Link each known data problem to the step that causes it, so `clean-client-data` knows where to look and the fix can happen at the source.

---
Status: drafted from general practice and not yet used on a real project. Correct it after the first use.
