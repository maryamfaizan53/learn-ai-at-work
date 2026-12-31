# Claude's review: the weekly run

*Claude, 31 December 2026. The report was made by code and is unedited. These are leads to check yourself, not verdicts.*

Three reports are in this folder.

**`total-open.md`:** no exceptions. 39 invoices, 36,382.79 open.

**`allocations.md`:** two exceptions.

- [ ] PAY-9042 names INV-9999, which is not in the ledger. The run left it unallocated, as policy 8.1 asks.
- [ ] PAY-9038 has two invoices in one cell, so the code reads them as one name. 1,395.69 + 1,442.92 = 2,838.61.

**`figures-summary.md`:** eleven exceptions. The code compared the summary with step 4's `figures.csv` only. That file holds no payments and is older than Riverside's confirmation.

- [ ] Payment figures come from `payments-week-44.csv` and this run's own payment list.
- [ ] Open and overdue figures come from this run's aged list and `totals.md`.
- [ ] 10,211.79 is the sum of Harbourline's five invoices.
