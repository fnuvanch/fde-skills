---
name: audit-client-data
description: Use when receiving a client's data export, before any analysis or design. Finds what each file means and the errors, duplicates, split records and stale values that would make the numbers wrong.
---

# Audit client data

Never edit the raw files. Work on a copy and keep the originals to reconcile against.

## 1. Profile each file

What one row is, row count, date range, key, blanks, duplicates, and which rows match nothing in the other files. State the meaning of a row in one sentence. If you can't, ask.

## 2. Look for these

| Problem | How it shows |
|---|---|
| Wrong unit | One order split across jobs, or one invoice covering several |
| Unfinished work | Cost with no invoice yet, counted as a loss |
| Bulk purchase | A full box or tank charged to the one job that opened it |
| Typing error | Physically impossible values, such as 50 hours in a day |
| Wrong version | Later drafts of a quote that were never sent |
| Dated rates | Two prices for one item, each with a start date |
| One-off event | A scrapped batch raising the cost of unrelated work |
| Separate credits | Returns recorded far from the original sale |
| Stale standard | Estimates using last year's prices |
| Quantity mismatch | More used than was ever made or bought |

Then read the free-text notes. They explain patterns, and sometimes blame the wrong cause, so test the blame against the records.

## 3. Report

| Issue | File and field | Count | Value | Evidence | Proposed treatment |
|---|---|---|---|---|---|

Rank by effect on the headline. Separate errors from things that are only unusual. Say what the files cannot answer at all. Continue with `correct-client-data`.
