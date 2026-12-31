# Checker report: step-23-when-it-goes-wrong/work/rerun/2-inputs/reminder-list.csv against step-05-behind-the-screen/work/reminder-list-corrected.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 15:04. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `step-23-when-it-goes-wrong/work/rerun/2-inputs/reminder-list.csv`; second: `step-05-behind-the-screen/work/reminder-list-corrected.csv`; matched on `invoice_no`

## Exceptions to look into (3)

- [ ] The totals differ by -495.46
- [ ] The row counts differ: 11 against 12
- [ ] INV-4220 is only in the second file

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 11 | 12 |
| Total of `amount_open` / `amount_open` | 14,300.45 | 14,795.91 |
| Keys in both | 11 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-23-when-it-goes-wrong/work/rerun/2-inputs/reminder-list.csv`: 251 bytes, 12 lines, sha256 89397445a944
- `step-05-behind-the-screen/work/reminder-list-corrected.csv`: 270 bytes, 13 lines, sha256 22454e71c4ce

Seal (lets `stepcheck` confirm this report is unedited): ea2bb35d3f1536bb
