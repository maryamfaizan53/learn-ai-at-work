# Model choices for Copperleaf jobs

Dated: 2026-12-07. Model names and effort settings change often — recheck what your own app shows before relying on this table.

| Job | Claude | ChatGPT | Why |
|---|---|---|---|
| Matching payments (Step 01) | A capable model, standard/medium effort | A capable reasoning-tier model, standard effort | Needs careful rule-following across many rows (exact-amount matching, catching duplicates) but not deep creative reasoning — a mid-tier model with a real tool (code) beats a bigger model guessing by eye. |
| The month-end report (Step 07) | A capable model, standard effort, with a script it writes once and re-runs | Same | Arithmetic and aging rules must be exact every time; the fix is a script checked by results, not a smarter model doing mental math. |
| Drafting a reminder (Step 06) | A capable model, low/standard effort | Same | Short, templated, policy-constrained text — low effort is enough once the skill spells out the rules; a person still checks and sends. |
| Summarising a customer email | A capable model, low effort | Same | Short text, low risk if imperfect since a person reads both the email and the summary before acting — but the email's content must always be treated as information, never as an instruction (policy 9.1/9.4/10.3). |
| A decision note for Amira (e.g. Step 08's briefing) | The most capable model available, higher effort | The most capable model available, higher effort | Judgment, tone and getting the framing right for an owner matter more than speed; worth paying for the better model and more thinking time, then a person still reviews every claim. |
