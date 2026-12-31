# Checker report: total of step-24-capstone/work/runs/claude-2/aged-invoices.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 12:10. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `step-24-capstone/work/runs/claude-2/aged-invoices.csv`; filters: none

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Rows in the file | 39 |
| Rows that pass the filters | 39 |
| Sum of `open` | 36,382.79 |
| Distinct `invoice_no` values | 39 |

**By `band`:**

| `band` | Rows | Sum of `open` |
| --- | --- | --- |
| 1-30 | 10 | 11,946.45 |
| 31-60 | 3 | 3,908.97 |
| 61-90 | 1 | 1,414.76 |
| Disputed | 1 | 1,084.06 |
| Not yet due | 24 | 18,028.55 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-24-capstone/work/runs/claude-2/aged-invoices.csv`: 2,812 bytes, 40 lines, sha256 597bbd1c7057

Seal (lets `stepcheck` confirm this report is unedited): 38d17b90d839ca7e
