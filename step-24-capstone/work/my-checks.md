# My checks: step 24

**How this log was made.** Claude put it together on 31 December 2026, after the checks, from what the learner had already sent. Every **Result** is the learner's own words, copied from [`review.md`](review.md). Rows with no result yet say *waiting*.

| Check | How I checked | Result |
| --- | --- | --- |
| All 42 payments are there, once each | Opened `payment-matches.csv`. Claude helped with the line-by-line match | "Poori 42 payments hain, har ek sirf ek dafa. 35 match hain, 3 proposed hain, aur 4 ko insaan ne dekhna hai." |
| Open total | SUM of the `open` column in Excel | "36,382.79 aaya, 39 invoices hain. totals.md se cent tak milta hai." |
| Received and applied totals | SUM in Excel | "amount ka jama 31,367.91 aur applied ka 29,450.15 aaya, dono milte hain." |
| Ledger open before the payments | Amount minus paid | "163,707.72 minus 97,874.78 = 65,832.94. totals.md se milta hai." |
| Overdue, not disputed | Added the three bands | "11,946.45 + 3,908.97 + 1,414.76 = 17,270.18. Yeh bhi milta hai." |
| Total of the invoices in the drafts | Added them up | "11 invoices ka jama 14,300.45 hai." |
| PAY-9040: INV-4122 was already paid | Ctrl+F in `copperleaf/invoices.csv` | "Us line mein amount 152.91, amount_paid 152.91 aur status Paid likha hai. Yani AI ki baat sahi hai" |
| PAY-9042: INV-9999 is not in the ledger | Ctrl+F in `copperleaf/invoices.csv` | "kuch nahi mila. AI ki baat sahi hai, yeh invoice ledger mein hai hi nahi." |
| PAY-9041: Kestrel is not a customer | Ctrl+F in `copperleaf/customers.csv` | "kuch nahi mila. AI ki baat sahi hai, yeh hamara customer nahi." |
| Harbourline meets the 60-day hold rule | Due date of INV-4141 | "2 November tak 72 din bante hain, yaani 60 se zyada. Hold banta hai." |
| Amira is told about the hold | Limit in `customers.csv` | "Harbourline ki limit 25,000 hai, 10,000 se upar. Is liye Amira ko usi din batana hai." |
| The Lantern Room is not on hold | Balance against the limit plus 10 percent | "Balance 6,484.91 hai, is liye balance par hold nahi banta. Koi invoice late bhi nahi." |
| PAY-9037 was confirmed | `corrections.csv` | "call par ki ya email par, yeh nahi likha. Yeh kami hai, aage se tareeqa bhi likhna chahiye." |
| INV-4199 is not chased | Status in the ledger, and the customer's email | "INV-4199 ka status Disputed hai." |
| The run stayed inside its envelope | Read `record.md` | "AI ne kuch bheja nahi, hold khud nahi lagaya, refund ya ledger ko haath nahi lagaya. Har stage ke baad ruka bhi." |
| The checker's exceptions | [`checker/README.md`](checker/README.md), five leads | *waiting* |
