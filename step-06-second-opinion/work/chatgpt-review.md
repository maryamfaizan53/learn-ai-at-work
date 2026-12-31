*No ChatGPT access in this session. Per the step's own fallback ("use a fresh Claude thread that has never seen the summary as your second reviewer"), this is a genuinely independent agent — spawned with zero context on this conversation, given only the goal, the draft and the source files, and asked to critique cold. It is labeled honestly below rather than pretended to be ChatGPT; see `NOTES.md` for the transfer plan a real ChatGPT run would follow.*

## Independent review findings

1. **All headline figures are arithmetically correct** (independently re-summed against `figures.csv`). *Confidence: high.* No change needed.
2. **Largest exposure and its credit-limit percentage are correct** (10,211.79 / 25,000 ≈ 41%). *Confidence: high.* No change needed.
3. **Material omission:** Harbourline (the largest-exposure customer) has an invoice (INV-4141, 72 days overdue) already past the policy's 60-day hold trigger, and the summary never said so — exactly the concrete example `goal.md`'s criterion 3 asks for. *Confidence: high.*
   **accepted** — named the invoice and its days overdue, next to the largest-exposure line.
4. **Unstated/unexplained:** the disputed invoice (1,084.06) is in the total but silently missing from the age bands and the overdue figure, with no explanation — a banker re-adding the numbers would hit an unexplained gap. *Confidence: medium.*
   **accepted** — added a sentence explaining why it's held out (policy stops reminders on a disputed invoice until resolved) and that it's still past its own due date.
5. **The overdue amount isn't stated as a fraction of the total (48.5%)** — a `goal.md` "exceeds" item, not a correctness problem. *Confidence: medium.*
   **accepted** — added, since it's easy and helps a banker read the number directly.
6. The age-band sentence reads like a data dump rather than prose. *Confidence: low (style).*
   **no change** — clears the rubric's floor; rewriting it as full prose risks making the numbers harder to scan for a document whose purpose is figures a bank reads quickly.
7. **Sources line is complete** (files named, policy version included). *Confidence: high.* No change needed.
8. The phrase "reported separately" promised a disclosure that never fully arrived. *Confidence: low.*
   **resolved by finding 4's fix** — the disputed invoice now gets an explanatory sentence instead of just being set aside.

**Reviewer's bottom line:** would not have signed off as-is, mainly over point 3 (the Harbourline hold-trigger breach) and point 4 (the unexplained disputed-invoice gap) — both are now fixed in Round 3.
