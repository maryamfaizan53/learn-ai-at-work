# Step 07: Test and approval

How the month-end setup was tested by its results, the correction rerun, and the approval it still needs.

## 1. Test by results: the first run against step 2's checked figures

Run: `build_report.py 2026-11-02`, with `corrections.csv` empty. The first run's report is kept as [`month-end/october-report-first-run.md`](month-end/october-report-first-run.md).

| Figure | Step 2 (`figures.csv` and `my-checks.md`) | First run | Agree? |
| --- | ---: | ---: | --- |
| Total open | 40,048.40 | 40,048.40 | Yes |
| Not yet due | 19,521.96 | 19,521.96 | Yes |
| 1-30 days | 12,722.96 | 12,722.96 | Yes |
| 31-60 days | 5,304.66 | 5,304.66 | Yes |
| 61-90 days | 1,414.76 | 1,414.76 | Yes |
| Over 90 days | 0.00 | 0.00 | Yes |
| Disputed (INV-4199) | 1,084.06 | 1,084.06 | Yes |
| Payments applied / held | 34 / 8 (step 1's `payment-matches.csv`) | 34 / 8 | Yes, and the same 8 payment IDs |

The report's own check line also says the five bands plus disputed equal the total open. No figure disagreed, so there was nothing to resolve.

**What this test can't prove.** Step 2's figures were made by Claude too, and checked in `my-checks.md` by hand only for the grand total, three ages and the policy claims. So agreement shows the script does the same arithmetic as step 2, not that both are free of a shared mistake. The band totals were re-added from `figures.csv` row by row (not taken from the xlsx) when this test was run.

## 2. A test step 2 didn't cover: the hold list against policy 4.1

Policy 4.1: an account goes on hold when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit.

Checked separately from the script, from step 2's `figures.csv` and the limits in `copperleaf/customers.csv`, for all 19 customers with an open balance:

- **More than 60 days overdue:** only Harbourline Hotels Group (C001), whose INV-4141 is 72 days overdue. The next oldest anywhere is Harbourline's INV-4161 at 58 days, then Pocket Espresso Bar at 37.
- **More than 10 percent over the limit:** nobody. The highest use is The Lantern Room at 6,484.91 of 7,000 (93 percent).
- **The report's hold list:** Harbourline only, for INV-4141 at 72 days. **It matches**, both ways: every account listed meets 4.1, and every account that meets 4.1 is listed.

Two traps this test also confirms the setup avoids:

- **The superseded limit sheet.** In `copperleaf/archive/credit-limits-2025.csv` The Lantern Room's limit is 5,600, which would put 6,484.91 at 116 percent and wrongly on hold. The script reads limits only from `customers.csv` (policy 3.2), and the report does not list The Lantern Room.
- **Station Square's old invoice.** INV-4118 was 85 days overdue but was paid exactly by PAY-9016 last week. The script applies payments before it ages invoices, so Station Square is correctly not on hold.

## 3. The correction, and only it

Ben's (pretend) phone call confirmed PAY-9037 ("OCT STATEMENT", 495.46) pays INV-4220. One row was added to `month-end/corrections.csv`, then the script was run again. A line-by-line comparison of the two reports shows exactly these changes and no others:

| Figure | Before | After | Change |
| --- | ---: | ---: | ---: |
| Total open | 40,048.40 | 39,552.94 | −495.46 |
| 1-30 days | 12,722.96 | 12,227.50 | −495.46 |
| Unallocated total | 5,583.37 | 5,087.91 | −495.46 |
| Payments applied / unallocated | 34 / 8 | 35 / 7 | PAY-9037 moved |
| Corrections used | 0 | 1 | new "Corrections applied" section |

Every other band, the disputed total, the top five balances, the hold list and the final-notice list stayed the same. Riverside Deli's balance falls to 648.97, which isn't in the top five, so that table doesn't change.

## 4. Other checks

- **Same inputs, same report.** Running the script a second time on the same inputs gave a byte-identical report (same SHA-256 fingerprint).
- **Nothing else changed.** After every run, `git status` showed only new files in `step-07-month-end-setup/work/`. No Copperleaf file, no README and no other step was touched.
- **The run says what it used.** The report's top lines name the run date, all four inputs plus `corrections.csv` and policy version 4.0 (read from the policy file, not typed in).

## 5. Still to do by the learner

- **Skill in a fresh thread (instruction 7).** Not done yet. This setup was built and run in a Claude Code cloud session, which can't add a skill under **Customize → Skills** or open a fresh Claude Desktop thread. To do: zip `month-end/skill/copperleaf-month-end`, add it in Customize → Skills, ask `Run the Copperleaf month-end report for the run date 2026-11-02.` in a new thread, and compare the totals with the table in section 3 ("After").

## 6. Approval

Not yet given. Rosa's approval is a decision the learner records in role, after reading the report and the tests above; it has not been filled in on Rosa's behalf.

> **Approval (to be completed):**
>
> I, Rosa (Finance Manager), have read the October 2026 month-end receivables report and the tests above. I approve the month-end setup for use from the next month-end, covering these files as they stand in commit ______:
>
> - `month-end/instructions.md`
> - `month-end/skill/copperleaf-month-end/SKILL.md`
> - `month-end/build_report.py`
> - `month-end/corrections.csv` (one row: PAY-9037 → INV-4220, confirmed by Ben on 2 November 2026)
>
> The setup prepares a draft only. It sends nothing and places no hold; every hold, final notice and unallocated payment is decided by a person under the policy.
>
> Signed: ______  Date: ______
