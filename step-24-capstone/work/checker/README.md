# Checker reports on the capstone run

The reports in this folder come from the work-checker skill. Code made every number, and the reports are saved unedited. This page is Claude's review beside them. **It gives leads to check yourself, not verdicts.**

**What was checked:** the run in [`runs/claude-2/`](../runs/claude-2/) against `copperleaf/`, as of 2 November 2026. The checker ran in the folder on 31 December 2026, **after** the learner's review. Claude also made the run it checks here.

## 1. What the code found

| Report | Exceptions |
| --- | ---: |
| [`total-payments.md`](total-payments.md), [`total-matches.md`](total-matches.md), [`total-ledger.md`](total-ledger.md), [`total-open.md`](total-open.md) | 0 |
| [`total-open-by-customer.md`](total-open-by-customer.md), [`total-overdue-by-customer.md`](total-overdue-by-customer.md) | 0 |
| [`ages.md`](ages.md) | 0 |
| [`allocations.md`](allocations.md) | 2 |
| [`compare-ledger.md`](compare-ledger.md) | 41 |
| [`figures-totals.md`](figures-totals.md) | 10 |
| [`figures-summary.md`](figures-summary.md) | 2 |
| [`figures-reminders.md`](figures-reminders.md) | 4 |

## 2. Claude's review: leads to check yourself

- [ ] **"INV-9999 isn't in the invoices file".** This is PAY-9042. The run applied nothing to it, and the learner looked for the number in the ledger and did not find it.
- [ ] **"INV-4256 INV-4197 isn't in the invoices file".** This is PAY-9038, one payment for two invoices, written in one cell. The checker reads the cell as one number. Because of that, it did not test this payment against each invoice. Check: look for both numbers in `copperleaf/invoices.csv`, and add their amounts.
- [ ] **41 lines in `compare-ledger.md`.** Likely because the ledger is from before the week's payments. 38 invoices were cleared, INV-4247 was part paid, and the totals differ by exactly the amount applied, 29,450.15. No line is about a due date, so all 39 due dates agree with the ledger.
- [ ] **Balances "not found" in `totals.md`, `summary.md` and `reminders.md`.** Each is the sum of one customer's invoices. All are in `total-open-by-customer.md`, except 7,966.05 and 3,978.99, which are in `total-overdue-by-customer.md`.
- [ ] **"(152.91)" in `summary.md`.** Likely the brackets: the checker reads them as a minus sign. It is the amount of PAY-9040.

## 3. Not checked by code

- The two hold rules (more than 60 days, and more than 110 percent of the limit). See `review.md`, part 3.
- The words of the drafts, and who may approve what.
- PAY-9038 against each of its two invoices, as above.

## 4. Your decisions

- [ ] Look into the five leads above, and write what you found in [`../my-checks.md`](../my-checks.md).
