---
name: plan-system-connection
description: Use when moving from file exports to a live connection with a client's ERP, database or other system. Plans a read-only, monitored feed with checks that stop bad data.
disable-model-invocation: true
---

# Plan a system connection

Start read-only. Writing back to a client's system is a separate project with its own approval. See `plan-write-back`.

Decide and write down:

- **Source:** which system, which tables or API, which version, and who supports it.
- **Method:** API, database replica, or scheduled export. Prefer the simplest one the client's IT team can support.
- **Freshness:** how old the data can be before a decision goes wrong. Often a nightly load is enough.
- **Changes:** how new, edited and deleted records are detected, including records edited after closing.
- **History:** whether old values are kept, since prices and rates change.
- **Access:** a service account with the least access, held in a secrets manager and owned by the client.
- **Failures:** paging, rate limits, expired logins, and events that arrive twice. Loading the same day again gives the same result.
- **Load:** quiet hours and limits, so the source system isn't slowed.

**Checks on each load:** row counts, totals against a report the client trusts, no broken links, and newest record date. A failed check stops the load, keeps the last good data on screen with its date, and alerts a named person. Showing a warning while loading bad data anyway isn't enough.

Run the live feed beside the export until both give the same answer. Agree who fixes what when a field is renamed.

---
Status: drafted from general practice and not yet used on a real project. Correct it after the first use.
