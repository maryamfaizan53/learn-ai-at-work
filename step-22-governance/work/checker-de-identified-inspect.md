# Checker report: what is in step-22-governance/work/de-identified/customers-for-analysis.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 15:04. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `step-22-governance/work/de-identified/customers-for-analysis.csv`

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

**Table 1:** 30 rows

| Column | Numbers? | Blanks | Distinct | Example |
| --- | --- | --- | --- | --- |
| `customer_id` | no | 0 | 30 | C001 |
| `type` | no | 0 | 13 | Hotel group |
| `credit_limit` | yes, total 198,500.00 | 0 | 14 | 25000 |
| `payment_terms_days` | yes, total 900.00 | 0 | 1 | 30 |
| `account_status` | no | 0 | 2 | Active - under review |


## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-22-governance/work/de-identified/customers-for-analysis.csv`: 929 bytes, 31 lines, sha256 25dc06e03ac4

Seal (lets `stepcheck` confirm this report is unedited): 92f356f464cc2738
