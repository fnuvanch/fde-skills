---
name: evaluate-ai-output
description: Use when a client tool relies on an AI model to extract, classify, match, summarize or answer. Builds a test set with known answers, measures each kind of error, and sets the result needed to ship.
disable-model-invocation: true
---

# Evaluate AI output

`check-the-numbers` proves calculations, which give the same answer every time. A model doesn't, so it needs a measured error rate.

1. **Collect real cases.** At least 50, chosen by the kinds of input the client gets, with extra hard and unusual ones, and some where the right answer is "not stated". Mask personal details.
2. **Write the right answers with someone who knows the work.** Have two people do a sample separately. Where they disagree, the instruction is unclear, so fix that first.
3. **Set aside a third** that you never look at while improving the prompt.
4. **Agree the pass mark before measuring,** from what each mistake costs the client.
5. **Measure each error by itself:**

| Measure | Question it answers |
|---|---|
| Precision | Of the values it gave, how many were right? |
| Recall | Of the values that were there, how many did it find? |
| Unsupported | How often did it state something the source doesn't say? |
| Declined | When the answer wasn't there, how often did it say so? |
| Sent to a person | How much work is left for people? |

Report by field and by type of input, with the number of cases. "95% accurate" on 20 cases, or across all fields, hides the one that matters.

6. **Compare** with how the client does it now, including the errors people make.
7. **Read the failures** and group them by cause before changing the prompt.

If a model grades the answers, check its grades against a person's on a sample first.

Save the cases and the scoring as a script in the tool. Run it on every change to the prompt, the model or the input format, and keep the scores. After launch, have a person check a random sample each week, and add new failures to the set.

---
Status: drafted from general practice and not yet used on a real project. Correct it after the first use.
