# Brief 1: A question (total of all credit limits)

**Rung:** chatbot. One question, one answer, checked by you.

## The brief

```text
From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.
```

## The result

`customers.csv` has 30 customers (C001 to C030). Their `credit_limit` values, in order:

25,000 + 2,500 + 3,000 + 6,000 + 2,500 + 8,000 + 10,000 + 12,000 + 1,500 + 3,000
+ 4,000 + 9,000 + 5,000 + 2,000 + 7,000 + 2,000 + 8,000 + 6,000 + 15,000 + 3,000
+ 6,000 + 4,000 + 5,000 + 7,000 + 3,000 + 10,000 + 12,000 + 4,000 + 9,000 + 4,000

Subtotals by row of ten: 73,500 + 61,000 + 64,000 = **198,500**.

## The check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

## The check

- **Only the named file?** Yes. Only `copperleaf/customers.csv` was read. The 2025 sheet in `copperleaf/archive/` was not used, and it is not a valid source of limits anyway (policy 3.2, Appendix A).
- **Source of each figure:** every limit is the `credit_limit` column of `customers.csv`, rows C001 to C030. The total is their sum.
- **Any guess?** None. There are 30 data rows and 30 limits, and no row is blank.
- **Files changed?** None.
- **My own re-add:** added the column a second time with a separate script. It came to 198,500.00 from 30 rows. **Source row opened:** C019 Westgate College Catering, limit 15,000, as in the file.
