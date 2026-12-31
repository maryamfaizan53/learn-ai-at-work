# Checker report: step-17-four-part-brief/work/runs/claude/payment-matches.csv against step-03-first-whole-job/work/claude/payment-matches.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 15:04. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `step-17-four-part-brief/work/runs/claude/payment-matches.csv`; second: `step-03-first-whole-job/work/claude/payment-matches.csv`; matched on `payment_id`

## Exceptions to look into (9)

- [ ] The totals differ by 3,665.61
- [ ] PAY-9035: `result` is 'proposed' in the first file and 'needs a person' in the second
- [ ] PAY-9035: `applied` is '50.49' in the first file and '0.00' in the second
- [ ] PAY-9036: `result` is 'proposed' in the first file and 'needs a person' in the second
- [ ] PAY-9036: `applied` is '281.05' in the first file and '0.00' in the second
- [ ] PAY-9037: `result` is 'matched' in the first file and 'needs a person' in the second
- [ ] PAY-9037: `applied` is '495.46' in the first file and '0.00' in the second
- [ ] PAY-9038: `result` is 'matched' in the first file and 'needs a person' in the second
- [ ] PAY-9038: `applied` is '2838.61' in the first file and '0.00' in the second

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 42 | 42 |
| Total of `applied` / `amount_applied` | 29,450.15 | 25,784.54 |
| Keys in both | 42 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-17-four-part-brief/work/runs/claude/payment-matches.csv`: 4,589 bytes, 43 lines, sha256 e880a3174684
- `step-03-first-whole-job/work/claude/payment-matches.csv`: 3,628 bytes, 43 lines, sha256 9ca58f1966c0

Seal (lets `stepcheck` confirm this report is unedited): 454b1d25a67f5ee2
