# Testing the month-end script, by results

I don't read the Python line by line. I check it by known inputs and known outputs, the way the step asks.

## Spot-checks against Step 04's figures

Step 04's `figures.csv` is the same ledger with last week's payments applied, but without Riverside's. Three invoices line up exactly:

- INV-4141, Harbourline Hotels Group: 72 days overdue, 1414.76 open — matches the report's 45-day final-notice table.
- INV-4217, Seven Bridges Hostel: 19 days overdue, 341.14 open — same figure the report uses.
- INV-4220, Riverside Deli: 17 days overdue, 495.46 open — the exact invoice and amount PAY-9037 pays once confirmed (see below).

Before any correction, the report must agree with step 04 in every band. It does: 36,878.25 in total, 18,028.55 / 12,441.91 / 3,908.97 / 1,414.76 / 0.00 by band, and 1,084.06 disputed.

## The corrections.csv test (instruction 6)

1. Ran the script with an empty corrections.csv. PAY-9037 (Riverside Deli, 495.46, reference "OCT STATEMENT") showed up unallocated, because the reference doesn't name an invoice.
2. Added one confirmed row: `PAY-9037,INV-4220,Rosa,2026-11-02,...`.
3. Re-ran the script and diffed the two reports. Only these changed, all by exactly 495.46:
   - Total open: down by 495.46.
   - The 1-30 day band: down by 495.46 (INV-4220 was 17 days overdue).
   - Unallocated payments: PAY-9037 removed, total down by 495.46.
   - Nothing else moved — the disputed total, the five largest balances, the hold-rule accounts, and the other unallocated payments were untouched.

This is what "checking by results" means here: I didn't need to read the matching code to trust it, because I could predict exactly what should change before re-running, and it did.

## What stays a person's job every month

- Rosa still approves the report before anyone outside the team sees it.
- The hold-rule line (Harbourline Hotels Group) is a proposal, not a decision — policy 4.3 still needs Rosa's sign-off.
- Any new unallocated payment gets chased by a person (policy 8.2), not guessed by the script.

## Approval

**Approved by:** Rosa (in role, by the learner), Finance Manager, on 30 December 2026.

**Covers:** the October report with total open 36,382.79, and the setup that makes it:

- `month-end/instructions.md`
- `month-end/skill/copperleaf-month-end/SKILL.md`
- `month-end/build_report.py`
- `month-end/corrections.csv`

Any change to one of these files needs a new approval.

**What I checked myself:**

> Report khol kar dekhi. Calculator par jama 36,382.79 aaya, Total open 36382.79 hai.
>
> Harbourline hold list mein is liye hai ke us ki invoice INV-4141 72 din late hai, aur rule 60 din ka hai. Limit ka masla nahi, balance limit se kam hai.
>
> Unallocated mein Kestrel ki 640.00 wali payment samajh aayi. Reference mein "KESTREL 2211" likha hai, invoice number nahi, is liye pata nahi chalta kis invoice ki hai.
>
> Faisla: 36,382.79 approve karti hoon

*Claude typed this in from the learner's message, word for word.*

## Retest, 28 December 2026

The script was corrected, and both reports were made again. The approval above was given after this retest.

| Fault found | Effect | Fixed |
| --- | --- | --- |
| Disputed invoices were added to the total twice | 1,084.06 too much | Yes |
| Part payments and overpayments were left out | 331.54 too much | Yes, and they are listed for Ben to confirm |
| Holds counted from 60 days | An invoice at exactly 60 days would have been listed. None was | Yes, now more than 60 (4.1) |

| Test | Total open | 1-30 days | Unallocated |
| --- | ---: | ---: | ---: |
| No correction | 36,878.25 | 12,441.91 | 2,413.22 |
| PAY-9037 confirmed | 36,382.79 | 11,946.45 | 1,917.76 |

These agree with this step's "Check your answer". They also agree with a second script in step 17.

## The learner's log

*Claude made this list on 31 December 2026 from the step's own starting log. The second column says where to look. **How I checked** and **Result** are the learner's. Two results are copied from the learner's own words in the approval above.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 2. The two files the job needs | `instructions.md` and `corrections.csv` | | |
| 5. Test 1: the roll-forward ties to step 04 | `checker-report.md` | | |
| 5. Test 2: the bands and the disputed total | `checker-report.md` and its review | Calculator | "Calculator par jama 36,382.79 aaya, Total open 36382.79 hai." |
| 5. Test 3: the hold list, at its edges | The report's hold section, against policy 4.1 | Read the report | "Harbourline hold list mein is liye hai ke us ki invoice INV-4141 72 din late hai, aur rule 60 din ka hai. Limit ka masla nahi, balance limit se kam hai." |
| 6. Riverside Deli fixed by hand, then run again | `corrections.csv`, and the two reports side by side | | |
| 7. The skill added to the project | Your app. Not done | | |
