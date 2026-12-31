# Claude's review: the October report

*Claude, 31 December 2026. The report was made by code and is unedited. These are leads to check yourself, not verdicts.*

**What the code found:** eight exceptions. The report was checked against the step 4 figures, which are from before Riverside's payment was confirmed.

- [ ] **36,382.79, 11,946.45 and 1,917.76.** Likely because of PAY-9037, 495.46. Check by subtraction: 36,878.25 less 495.46, 12,441.91 less 495.46, and 2,413.22 less 495.46 (the last from `test-and-approval.md`).
- [ ] **120.00.** The rest of PAY-9036, after INV-4242 took 281.05 of 401.05.
- [ ] **10,211.79, 6,484.91, 4,699.53 and 2,417.84.** Each is one customer's balance. All four are in [the balances report](../../step-07-overnight-client-job/work/checker-balances.md).

**Not checked by code:** the hold rule, and who approves what.
