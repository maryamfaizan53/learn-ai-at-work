# De-identification check

`customers-for-analysis.csv` was made from `copperleaf/customers.csv`. The original was not changed.

| Column | Kept? | Why |
| --- | --- | --- |
| `customer_id` | Kept | Replaces the name, as policy 10.2 asks |
| `type`, `credit_limit`, `payment_terms_days`, `account_status` | Kept | The analysis needs them |
| `name` | Removed | It identifies the customer. Policy 10.2 covers contact names. This goes further, because a small business can be named after a person |
| `contact_role`, `contact_email` | Removed | Contact details are not needed, and this route is not approved for them (10.1, 10.2) |

**Checked:** 30 customers in both files. No `@` in the new one. None of the 30 names appears in it.

**Can the analysis still be done?** Yes. Payment behaviour joins to the ledger on `customer_id`. The payments file uses names, so matching must be finished before the data is shared.

**It is not anonymous.** It is *pseudonymised*: anyone with `customers.csv` can turn C018 back into a name. Some rows also give themselves away. There is one care home, one deli, one kiosk chain and one customer marked "Active - under review". For a wider audience, group the rare types as "Other", round the limits, and drop `account_status`.

**The learner searched the file, 2 January 2027:** no `@` ("Mujhe koi email address nahi mila") and no "Harbourline" ("kuch nahi aaya"). Claude supplied the search command. Their first answers were different.
