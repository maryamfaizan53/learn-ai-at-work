# Checker report: step-17-four-part-brief/work/runs/claude/aged-invoices.csv against step-04-three-deliverables/work/claude/figures.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 15:04. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `step-17-four-part-brief/work/runs/claude/aged-invoices.csv`; second: `step-04-three-deliverables/work/claude/figures.csv`; matched on `invoice_no`

## Exceptions to look into (4)

- [ ] The totals differ by -495.46
- [ ] The row counts differ: 39 against 40
- [ ] INV-4220 is only in the second file
- [ ] INV-4199: `days_overdue` is '33' in the first file and '' in the second

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 39 | 40 |
| Total of `open` / `amount_open` | 36,382.79 | 36,878.25 |
| Keys in both | 39 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-17-four-part-brief/work/runs/claude/aged-invoices.csv`: 2,812 bytes, 40 lines, sha256 597bbd1c7057
- `step-04-three-deliverables/work/claude/figures.csv`: 3,325 bytes, 41 lines, sha256 125f29eff81c

Seal (lets `stepcheck` confirm this report is unedited): 99cee88a2c94df7e
