---
name: plan-go-live
description: Use when moving a client tool from pilot or demo to daily use. Covers readiness checks, a parallel run, rollout, rollback and who owns what afterwards.
disable-model-invocation: true
---

# Plan a go-live

## Ready when

- Every row in the ARD's known gaps table is closed, or accepted by a named person.
- Data loads on schedule, and a failed check stops the load.
- Logins and permissions are tested with real roles, and the client's security reviewer has approved it.
- If it uses an AI model, `evaluate-ai-output` passes on the final version.
- Backups have been restored once, not only taken.
- A named client owner and a support contact exist.
- Users have done their real task on it.

## Steps

1. **Parallel run.** Keep the old way and compare results for at least one full business cycle. Explain every difference.
2. **Small start.** One team or site first.
3. **Decision.** Agree beforehand what result means go, wait or stop, and who decides.
4. **Switch**, at a quiet time and not before a holiday or month end.
5. **Watch** closely for the first two weeks: use, errors, questions.

**Rollback:** the trigger, the steps, who does it, and what happens to data entered since. Test it.

**Measure** the decision the tool was built for, not logins. Record the value before you start, or improvement can't be shown.

The client approves the switch. Never change a production system without that approval.

---
Status: drafted from general practice and not yet used on a real project. Correct it after the first use.
