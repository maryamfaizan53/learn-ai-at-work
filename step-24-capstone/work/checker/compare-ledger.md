# Checker report: step-24-capstone/work/runs/claude-2/aged-invoices.csv against copperleaf/invoices.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 12:10. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `step-24-capstone/work/runs/claude-2/aged-invoices.csv`; second: `copperleaf/invoices.csv` where status!=Paid; matched on `invoice_no`

## Exceptions to look into (41)

- [ ] The totals differ by -29,450.15
- [ ] The row counts differ: 39 against 77
- [ ] INV-4118 is only in the second file
- [ ] INV-4181 is only in the second file
- [ ] INV-4187 is only in the second file
- [ ] INV-4197 is only in the second file
- [ ] INV-4200 is only in the second file
- [ ] INV-4210 is only in the second file
- [ ] INV-4215 is only in the second file
- [ ] INV-4216 is only in the second file
- [ ] INV-4220 is only in the second file
- [ ] INV-4226 is only in the second file
- [ ] INV-4227 is only in the second file
- [ ] INV-4228 is only in the second file
- [ ] INV-4229 is only in the second file
- [ ] INV-4230 is only in the second file
- [ ] INV-4232 is only in the second file
- [ ] INV-4235 is only in the second file
- [ ] INV-4236 is only in the second file
- [ ] INV-4239 is only in the second file
- [ ] INV-4240 is only in the second file
- [ ] INV-4241 is only in the second file
- [ ] INV-4242 is only in the second file
- [ ] INV-4243 is only in the second file
- [ ] INV-4244 is only in the second file
- [ ] INV-4246 is only in the second file
- [ ] INV-4248 is only in the second file
- [ ] INV-4249 is only in the second file
- [ ] INV-4252 is only in the second file
- [ ] INV-4253 is only in the second file
- [ ] INV-4254 is only in the second file
- [ ] INV-4255 is only in the second file
- [ ] INV-4256 is only in the second file
- [ ] INV-4257 is only in the second file
- [ ] INV-4258 is only in the second file
- [ ] INV-4259 is only in the second file
- [ ] INV-4260 is only in the second file
- [ ] INV-4263 is only in the second file
- [ ] INV-4264 is only in the second file
- [ ] INV-4267 is only in the second file
- [ ] INV-4247: `open` is '50.50' in the first file and '100.99' in the second

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 39 | 77 |
| Total of `open` / `amount` | 36,382.79 | 65,832.94 |
| Keys in both | 39 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-24-capstone/work/runs/claude-2/aged-invoices.csv`: 2,812 bytes, 40 lines, sha256 597bbd1c7057
- `copperleaf/invoices.csv`: 10,292 bytes, 188 lines, sha256 d4970b9fd3cd

Seal (lets `stepcheck` confirm this report is unedited): e0480ae83feb77fd
