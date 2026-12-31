# Checker report: total of step-15-operating-rhythm/work/split-run/payment-matches.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 15:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `step-15-operating-rhythm/work/split-run/payment-matches.csv`; filters: none

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Rows in the file | 42 |
| Rows that pass the filters | 42 |
| Sum of `amount` | 31,367.91 |
| Sum of `applied` | 29,450.15 |
| Sum of `unallocated` | 1,917.76 |
| Distinct `payment_id` values | 42 |

**By `result`:**

| `result` | Rows | Sum of `amount` | Sum of `applied` | Sum of `unallocated` |
| --- | --- | --- | --- | --- |
| matched | 36 | 29,118.61 | 29,118.61 | 0.00 |
| needs a person | 4 | 1,797.76 | 0.00 | 1,797.76 |
| proposed | 2 | 451.54 | 331.54 | 120.00 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-15-operating-rhythm/work/split-run/payment-matches.csv`: 4,589 bytes, 43 lines, sha256 e880a3174684

Seal (lets `stepcheck` confirm this report is unedited): 35ef1c43d22666a0
