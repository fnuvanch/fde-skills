---
name: match-duplicate-records
description: Use when the same customer, supplier, part or person appears under different names or IDs across systems. Matches records with visible rules, a review queue and merges that can be undone.
disable-model-invocation: true
---

# Match duplicate records

First ask which mistake costs more. A wrong merge mixes two customers' money and is hard to notice. A missed match leaves a duplicate that someone can still see. Usually, avoid wrong merges.

1. **Define "the same".** Is a parent company the same customer as its branch? The client decides, and the answer goes in `assumptions.md`.
2. **Clean for comparison only.** Case, punctuation, company endings, phone and address formats. Keep the original values.
3. **Narrow the pairs.** Compare only records that share something, such as a postcode or the first letters of a name. Check on known duplicates that this doesn't discard true matches.
4. **Match in order of certainty:**

| Level | Example | Action |
|---|---|---|
| Certain | Same tax number | Match |
| Strong | Same cleaned name and address | Match, and check a sample |
| Possible | Similar name, same city | A person decides |
| Conflict | Same name, different tax number | Keep apart |

5. **Beware of chains.** A matches B and B matches C, but A and C are different. Review any group larger than expected.
6. **Give each group a lasting ID,** and keep a table from every source ID to it, with the rule or person that made the match. Never overwrite source IDs.
7. **Make merges reversible.** A split must restore both records and their history.

Measure on at least 100 pairs that a person has labeled, including hard ones. Report wrong merges and missed matches separately, since one accuracy figure hides which is happening.

Agree who decides new cases once you have left. Keep past decisions, so the same pair isn't asked twice.

---
Status: drafted from general practice and not yet used on a real project. Correct it after the first use.
