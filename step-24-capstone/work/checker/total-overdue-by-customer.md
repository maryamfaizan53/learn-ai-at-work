# Checker report: total of step-24-capstone/work/runs/claude-2/aged-invoices.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 12:10. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `step-24-capstone/work/runs/claude-2/aged-invoices.csv`; filters: days_overdue>=7, band!=Disputed

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Rows in the file | 39 |
| Rows that pass the filters | 11 |
| Sum of `open` | 14,300.45 |

**By `customer`:**

| `customer` | Rows | Sum of `open` |
| --- | --- | --- |
| Fig & Honey Patisserie | 1 | 187.61 |
| Harbourline Hotels Group | 4 | 7,966.05 |
| Maple Court Care Home | 1 | 1,487.44 |
| Pocket Espresso Bar | 2 | 339.22 |
| Seven Bridges Hostel | 1 | 341.14 |
| Westgate College Catering | 2 | 3,978.99 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-24-capstone/work/runs/claude-2/aged-invoices.csv`: 2,812 bytes, 40 lines, sha256 597bbd1c7057

Seal (lets `stepcheck` confirm this report is unedited): 6af4a07e8acd513b
