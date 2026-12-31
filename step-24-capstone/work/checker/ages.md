# Checker report: ages in step-24-capstone/work/runs/claude-2/aged-invoices.csv as of 2026-11-02

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 12:10. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `step-24-capstone/work/runs/claude-2/aged-invoices.csv`; due date column `due_date`; as of 2026-11-02; bands: not yet due, 1-30, 31-60, 61-90, over 90; a row the file marks disputed keeps its own line

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Band (worked out again) | Rows | Sum of `open` |
| --- | --- | --- |
| not yet due | 24 | 18,028.55 |
| 1-30 | 10 | 11,946.45 |
| 31-60 | 3 | 3,908.97 |
| 61-90 | 1 | 1,414.76 |
| disputed | 1 | 1,084.06 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-24-capstone/work/runs/claude-2/aged-invoices.csv`: 2,812 bytes, 40 lines, sha256 597bbd1c7057

Seal (lets `stepcheck` confirm this report is unedited): df8ab776c25d4228
