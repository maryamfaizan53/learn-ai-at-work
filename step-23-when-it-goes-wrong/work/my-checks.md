# Step 23 log

*Claude made this list on 31 December 2026 from the step's own instructions. The second column says where to look, and what Claude's own check found. **How I checked** and **Result** are the learner's. Claude leaves them empty until the learner sends the words. A ➕ row may stay empty if you skip it.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 4. The Lantern Room's balance against 110 percent of each limit | Balance in step 9, limits in `customers.csv` and the archive sheet. In step 24 you checked the present limit | | |
| 4. Harbourline's days overdue under 45-day terms | Invoice date of INV-4141, plus 45 days | Counted from the due date, 6 September, to 2 November 2026: 24 + 31 + 2. The first count was 118 days, to 2 January 2027, and Claude pointed out the case's date | "57 din. Age ki wajah se hold nahi banta." |
| 5. The rerun changed one thing | `incident.md`, and `rerun/1-brief/` | | |
| 6. The rerun read no archive file | "Files read" in both `rerun/` outputs | | |
| 6. The reminders against step 05 | `rerun/checker-report.md`: 3 exceptions, one cause | | |
| 6. The hold list is Harbourline only | `rerun/2-inputs/output.md` | | |
| 7. The fix is in my project too | The new brief and the credit-limits concept, in your app | | |
| 9. The transfer contract was committed before the run | History: `transfer/review-contract.md`, then `transfer/output.md` | | |
| 9. Three claims in the transfer output, found in the comments | `transfer/output.md` and `transfer/inputs/` | | |

**Harbourline under 45-day terms, in the learner's words, 1 January 2027 (UTC):**

> Copperleaf policy ke mutabiq hold tab lagta hai jab invoice 60 din se zyada overdue ho. Is liye 57 din par age ki wajah se hold nahi banta. Credit limit wala rule alag se apply ho sakta hai.

This is what the failed run worked out, with the old 45-day terms. Under Harbourline's real 30-day terms the same invoice is 72 days overdue, and the hold rule is met (`incident.md`).
