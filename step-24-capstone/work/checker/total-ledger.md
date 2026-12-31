# Checker report: total of copperleaf/invoices.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 12:10. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `copperleaf/invoices.csv`; filters: none

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Rows in the file | 187 |
| Rows that pass the filters | 187 |
| Sum of `amount` | 163,707.72 |
| Sum of `amount_paid` | 97,874.78 |
| Distinct `invoice_no` values | 187 |

**By `status`:**

| `status` | Rows | Sum of `amount` | Sum of `amount_paid` |
| --- | --- | --- | --- |
| Disputed | 1 | 1,084.06 | 0.00 |
| Open | 76 | 64,748.88 | 0.00 |
| Paid | 110 | 97,874.78 | 97,874.78 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `copperleaf/invoices.csv`: 10,292 bytes, 188 lines, sha256 d4970b9fd3cd

Seal (lets `stepcheck` confirm this report is unedited): 91dd51a79dea5f7a
