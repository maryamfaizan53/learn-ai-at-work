# Checker report: step-05-behind-the-screen/work/reminder-list-run-1.md against step-04-three-deliverables/work/claude/figures.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 13:50. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `step-05-behind-the-screen/work/reminder-list-run-1.md`; second: `step-04-three-deliverables/work/claude/figures.csv` where days_overdue>=7, disputed!=yes; matched on `Invoice` = `invoice_no`

## Exceptions to look into (3)

- [ ] The totals differ by 1,395.69
- [ ] The row counts differ: 13 against 12
- [ ] INV-4197 is only in the first file

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 13 | 12 |
| Total of `Open amount` / `amount_open` | 16,191.60 | 14,795.91 |
| Keys in both | 12 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-05-behind-the-screen/work/reminder-list-run-1.md`: 2,847 bytes, 27 lines, sha256 12abd3b2fe50
- `step-04-three-deliverables/work/claude/figures.csv`: 3,325 bytes, 41 lines, sha256 125f29eff81c

Seal (lets `stepcheck` confirm this report is unedited): 4e33d32c44db9dba
