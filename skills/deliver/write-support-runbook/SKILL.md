---
name: write-support-runbook
description: Use when handing a client tool to a support team, colleague or the client's IT. Documents daily operation, known failures, fixes, contacts and safe changes.
disable-model-invocation: true
---

# Write a support runbook

Write for someone who has never seen the tool and is dealing with a problem at 7 AM.

1. **What it is:** purpose, users, and what stops if it's down.
2. **Where things are:** hosting, code, data, logs, and where credentials are kept. Name the place, never the credential.
3. **Normal day:** what runs when, and how to tell it worked.
4. **When something fails:**

| Sign | Likely cause | Check | Fix | Escalate to |
|---|---|---|---|---|

5. **Safe changes:** settings that can be changed, how, and what to check after. List what must not be changed without the developer.
6. **Restart, restore and rollback:** exact commands, each tested.
7. **Contacts:** client owner, system owner, developer, with hours.
8. **Known limits.**

Test it by having someone else follow it without your help. Fix wherever they had to ask. Give it an owner and a review date, since an out-of-date runbook causes its own incidents.

---
Status: drafted from general practice and not yet used on a real project. Correct it after the first use.
