# Step 13 log

*Claude made this list on 31 December 2026 from the step's own starting log. The second column says where to look, and what Claude's own check found. **How I checked** and **Result** are the learner's. Claude leaves them empty until the learner sends the words. A ➕ row may stay empty if you skip it.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 2. The jobs on the ladder | `ladder.md` | | |
| 3. Brief 1: the credit limit total, by formula | SUM of `credit_limit` in `customers.csv`: 198,500.00 | Answered with an AI's help first, then the learner looked ("maine khud dekha, number yehi hai"). The formula: `=SUM(D2:D31)` | 198,500 for 30 customers |
| 3. Brief 2: overdue total and customer count against step 04 | `briefs/02-overdue.md`: 8 customers | | |
| 3. Brief 3: the week's edges (2 and 6 November, part paid) | `briefs/03-due-this-week.md`: Bluebell 50.50 and Corner Cup 818.52 | Answered with an AI's help first, then the learner looked ("maine khud dekha, number yehi hai"). Only INV-4247 so far, not the two dates | INV-4247: 100.99, less 50.49 (PAY-9035), leaves 50.50 |
| 3. Brief 4: the payment against the invoices in the email | `briefs/04-westgate-remittance-match.md`: 2,838.61 | Asked whether Westgate's invoices add up to the payment | "han" |
| 3. Brief 5: every figure in the note is a checked result | `briefs/05-note-for-rosa.md` | | |
| ➕ 4. Where each job ran and where its result lives | `where-it-lives.md` | | |
| 5. The handed-off run's control totals against brief 3 | `checker-hand-off.md`: 919.51 against 869.02, because the source was corrected later | | |
| ➕ 6. How many claims the announcement makes | `announcement-for-amira.md` | | |

**Brief 3, 1 January 2027 (UTC).** Asked whether the invoices due on 2 and 6 November are both inside the week, the learner answered "han". Brief 3's row above was filled in earlier, for INV-4247.
