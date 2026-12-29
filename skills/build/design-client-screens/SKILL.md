---
name: design-client-screens
description: Use when designing or fixing a dashboard, screen, label, button or message in a client tool, or when it feels noisy or too technical. Leads with the takeaway and action, in short, true wording.
---

# Design client screens

The user should understand the situation in a few seconds, then dig if they want to.

## Before building

Write one sentence: "When [user] opens this at [moment], they need to know ___ so they can ___." Sketch the screen from that, not from the tables you have. Check the sketch with the person. If the company has existing products, copy their real layout, navigation and colors.

## The home screen, top to bottom

1. A plain title that says what the page is, such as "How the fleet is doing".
2. The takeaway, one or two sentences.
3. About three figures. Use color with meaning, plus a word or icon.
4. Action items, each with its size and a way to open it.
5. Who needs attention, and who is fine.

Give every other main page the same shape: summary first, detail behind.

## Rules that prevent the usual complaints

- Put data models, checks and settings under Settings. They matter to the builder and are noise to the main user.
- Start charts with everything, then let the user open one item. Show counts, percentages and the time period.
- Controls do something visible. "Done" moves the item, is saved, and can be undone.
- Tables sort, and blanks stay at the bottom.
- Drive tiles, names and dates from the data, so the page still makes sense next month.
- Every figure opens to its records.

## Wording

- **Use the trade's professional terms**, the same one everywhere. "Negative margin", not "losing money" on one page and "loss-making" on another.
- **Cut hard.** Let numbers, labels and charts carry the page. Put explanations behind a small info control.
- **Buttons say what they do and to whom:** "Contact customer" on that customer's row. Drop a button whose target isn't obvious, and don't name one after today's problem customer.
- **Labels are true.** A list labeled "by cost" is sorted by cost. "Year to date" states the dates covered. A small loss doesn't round to 0%.
- **Compare like with like.** Say "quoted" or "actual", not "expected" in one place and "planned" in another.
- **Empty and error states** say what happened and what to do next.
- **Status tags** are one or two words, never color alone.

## Check

Look at real screenshots on laptop and phone widths, with the longest names, no data, and keyboard only. Then ask someone new, "What is this telling you?" If they start describing the layout, simplify it.

After changing a label, check that a longer label still fits at every width. Then use `update-after-change`, since the old one also lives in exports, tests, screenshots and documents.
