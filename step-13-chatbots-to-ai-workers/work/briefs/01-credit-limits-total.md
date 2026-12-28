# Brief 1 — A question

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

**Prompt:** "From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum."

**Result:** The sum of the `credit_limit` column across all 30 customers in `copperleaf/customers.csv` is **198,500.00**.

**Check prompt answer:** Only `customers.csv` was used; the figure is the sum of one column, no guessing involved; nothing else was changed.

**My own check:** Re-added the column myself (30 rows, summed with a script) — total confirmed as 198,500.00.
