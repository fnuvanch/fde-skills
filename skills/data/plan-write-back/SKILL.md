---
name: plan-write-back
description: Use when a tool or AI agent will create or change records in a client's live system, not only read them. Plans approval, limits, safe retries, an audit trail and undo.
disable-model-invocation: true
---

# Plan write-back

Reading the wrong record gives a wrong answer. Writing one changes the client's business. Treat this as its own project, after `plan-system-connection` is stable, with its own written approval.

Decide and write down:

- **Actions:** each record and field that may change, and everything that may not. Start with one.
- **Approval:** who approves, and whether for each change or each batch. They see the old value, the new value and the reason.
- **Access:** a separate service account limited to those actions. The client owns it and can switch it off.
- **Limits:** the most changes per run and the largest amount. Above either, stop and ask.
- **Retries:** give each change its own key, so that sending it twice has one effect. After a timeout, check what happened before trying again.
- **Conflicts:** check that the record hasn't changed since it was read. If it has, don't overwrite it.
- **Record:** who or what asked, who approved, old value, new value, time and result.
- **Undo:** the exact steps for each action, tested. Name what can't be undone, such as an email or a payment, and always have a person approve those.

Flaky systems are normal. Plan for paging, rate limits, expired logins, partial failures, and events that arrive twice or out of order.

**Roll out in steps,** and move on only when the client agrees:

1. Suggest changes, and write nothing.
2. Write to a test system.
3. Write live, with each change approved.
4. Write live without approval, only for low-value actions with a good record.

If an AI model proposes the change, code checks it against these limits. The model's own text is never the approval.

---
Status: drafted from general practice and not yet used on a real project. Correct it after the first use.
