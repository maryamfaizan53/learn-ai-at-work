*No ChatGPT access in this session. Per the step's own fallback ("use a fresh Claude thread that has never seen the summary as your second reviewer"), this is a genuinely independent agent — spawned with zero context on this conversation, given only the four files to read, and asked to critique cold. It is labeled honestly below rather than pretended to be ChatGPT; see `NOTES.md` for the transfer plan a real ChatGPT run would follow.*

## Independent review findings

1. **"The largest single exposure is Harbourline Hotels Group, at 10,211.79 — about 41% of its 25,000 credit limit."** The 25,000 figure comes from `customers.csv`, which the summary's own Sources line never names — only `figures.csv` and the policy are listed. The number itself is correct (verified against `customers.csv` directly), but it's an uncited source. *Confidence: high.*
   **accepted** — added `customers.csv` to the Sources line.

2. **"though the hold itself requires the Finance Manager's approval and hasn't yet been actioned."** Neither `figures.csv` nor the policy says whether Harbourline is currently on hold — this was an unstated assumption presented as fact. *Confidence: medium.*
   **accepted** — removed the "hasn't yet been actioned" claim; the summary now states only what's traceable (the invoice is past the trigger, and what the policy requires next), not Harbourline's actual hold status.

3. **"Disputed (held separately, not counted as overdue): 1,084.06"** The policy's own glossary defines overdue as "past the due date and not fully paid," which a disputed, unpaid invoice technically is. Section 6.2 only says reminders stop for a disputed invoice — it doesn't say the invoice stops being overdue. The summary implied the policy supports this exclusion, which it doesn't quite say. *Confidence: medium.*
   **accepted** — reworded to describe the reporting convention without attributing it to the policy.

4. **Totals, band breakdown, Harbourline's balance and its 72-day invoice — all independently re-verified and correct.** *Confidence: high.* No change needed.

5. **The overdue amount isn't stated as a fraction of the total (48.5%)** — a goal.md "exceeds" item, not a correctness problem. *Confidence: low.*
   **accepted** — added, since it was easy and genuinely helps a banker read the number directly.

**Reviewer's bottom line:** would not have signed off as-is, over points 1 and 2 specifically — both are now fixed below.
