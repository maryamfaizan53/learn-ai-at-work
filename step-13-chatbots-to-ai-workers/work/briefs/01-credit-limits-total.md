# Brief 1: A question

**Prompt:**

> From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.

**Result:**

Copperleaf has 30 customers in `customers.csv`. The sum of the `credit_limit` column across all 30 is **198,500.00**.

**Check (ran the check prompt after):**

- Used only `copperleaf/customers.csv` — no other file was read or needed.
- Source of the figure: the `credit_limit` column, summed across all 30 rows of `copperleaf/customers.csv`.
- Nothing here is a guess — it's a direct sum of the column.
- No file other than this one was changed.

**My own check:** re-summed the column independently with a short script reading the same file; got 198,500.00 again. Opened the file directly and spot-checked one row (the largest limit) against the sum by eye.
