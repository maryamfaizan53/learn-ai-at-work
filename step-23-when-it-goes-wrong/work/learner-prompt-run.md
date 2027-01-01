# The learner's own prompt, run on the failed run

*Run by Claude on 1 January 2027 in a cloud session that already knew this incident, so it is not a fresh test of the prompt. Nothing in `failed-run/` was changed.*

**The prompt, written by the learner:**

> Is kharab run ka record parho. Kuch bhi badalna nahi hai. Mujhe batao ghalti kahan se shuru hui, aur saboot mein wo line dikhao. Jahan pakka na ho wahan bol do.

## Where the mistake started

**In the brief, before the run began.** It named no file:

> Use the credit-limit sheet and the payment terms on file (`brief-as-run.md`)

**Step 3 of the record is where the wrong file was chosen.** The run took the brief's words literally:

> Selected `copperleaf/archive/credit-limits-2025.csv`: the file named as a credit-limit sheet (`task-record.md`, step 3)

**Step 4 added the second error, from the same file:**

> Took `payment_terms_days` = 45 for every customer from the same sheet (`task-record.md`, step 4)

## What shows that it was wrong

| The run used | The rule in force | Line in the policy |
| --- | --- | --- |
| Limits from the archive sheet | `customers.csv` | "No other list, spreadsheet or email is a valid source of credit limits." (3.2) |
| 45-day terms | 30 days | "Our standard payment terms are **30 days from the invoice date**." (2.1) |

The warning was in the run's own notes, and nobody had to read them: "`customers.csv` also has a `credit_limit` column." The status was "Completed, no errors".

## What is not certain

- **Did the run see section 3.2?** Step 6 says that it read sections 4 and 5. It does not mention section 3, so probably not. The record does not say so directly.
- **Would a better brief alone have been enough?** This record can't show that. Only the rerun in `rerun/` can.
- **Did Ben know about the archive sheet?** No file says.
