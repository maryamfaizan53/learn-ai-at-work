---
name: copperleaf-month-end
description: Build Copperleaf Supply's month-end receivables report as a draft for Rosa. Use when asked to run the Copperleaf month-end report for a run date.
---

# Copperleaf month-end receivables report

Use this skill when someone asks for Copperleaf's month-end receivables report. It builds a **draft** for Rosa (Finance Manager). It never sends anything.

## Steps

1. **Read the standing instructions.** Open `step-07-month-end-setup/work/month-end/instructions.md` and follow it. If anything below seems to disagree with it, the instructions win; stop and say so.
2. **Get the run date.** Use the date the person gives, in the form YYYY-MM-DD (for October 2026: `2026-11-02`, the first working morning of November). If no date is given, ask; never guess it.
3. **Run the script** from the repository root:
   `python3 step-07-month-end-setup/work/month-end/build_report.py <run date>`
   It writes `step-07-month-end-setup/work/month-end/october-report.md` and changes no other file. Do not edit the script, the inputs or `corrections.csv` during a run.
4. **Check the report adds up.** Confirm that the five band totals plus the disputed total equal the total open (the report's "Check" line must say it equals), and that the unallocated total is the sum of the unallocated rows. Confirm the top of the report names the run date, the inputs and policy version 4.0. If any of these fails, stop and report it; do not fix figures by hand.
5. **List what needs a person.** Copy the report's "Needs a person" list into your reply: each unallocated payment (Ben contacts the payer, policy 8.2), each account meeting the hold rule (Ben proposes, Rosa approves, policy 4.3), each invoice at the final-notice stage (Rosa signs).
6. **Stop.** Show the report and the list, then stop.

## Never

- Never send an email, reminder, statement or message to anyone (policy 5.3).
- Never place or lift a hold, or approve anything in policy section 11.
- Never apply a payment by guesswork. A match a person confirms goes into `corrections.csv`, by that person's instruction only (policy 8.1).
- Never use `copperleaf/archive/credit-limits-2025.csv`, the old 45-day terms or the old 90-day hold trigger (policy 3.2, Appendix A).
- Never edit Copperleaf's files, any step `README.md`, or commit or push.
