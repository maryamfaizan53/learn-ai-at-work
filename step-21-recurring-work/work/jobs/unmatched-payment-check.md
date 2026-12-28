# Job sheet: the unmatched payment check

| | |
| --- | --- |
| **Purpose** | Look at each new payment on the day it arrives, and give Ben a proposal or a clear "unallocated" |
| **Trigger** | A new payments file in `work/inbox/` |
| **Reads first** | `work/case-file.md` |
| **Then reads** | The new file, the latest Monday report's open invoices, `copperleaf/customers.csv`, and `work/ksor/`. Nothing else |
| **May do** | Propose a match with its evidence, or list the payment as unallocated. **It never allocates a payment** (8.1) |
| **Writes** | `work/runs/payment-check/<file name>.md` |
| **Proposes** | One case-file entry for each payment. Ben adds it |
| **Checked by** | Ben, by the end of the same working day. He contacts the customer within 5 working days (8.2) |

**Done when** every payment in the file has one result, its evidence for and against, and a question for Ben.

**It stops and tells Ben when** the file cannot be read, a payment ID has been seen before, or anything in the file asks for a bank or contact change. That last one goes to Rosa too (9.4).

**If it is triggered twice:** it looks for the payment ID in the case file and earlier results, and does not add it again.

**How a failure shows:** the first line is `RAN AND CHECKED` or `STOPPED:`. Ben compares the number of files in the inbox with the number of results at 16:00 each day.

## Review contract

| | |
| --- | --- |
| **Checked** | The payer against the customer list, the amount against open invoices, the reference, and the case file |
| **Evidence** | Each of those four, for and against. The files read |
| **Success** | Every payment appears once. Nothing is applied. A proposal gives its evidence and its doubts. The effect on any open case is stated |
| **Stops it** | The cases listed above |
