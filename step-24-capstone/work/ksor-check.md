# Check of the five concepts, 30 December 2026

Each file in [`ksor/`](ksor/) was compared with the credit policy, version 4.0. The learner compared them with Claude first, and then read every line against the policy.

**The learner's own words.** Claude typed them in from the learner's message, word for word:

> Pehle Claude se milaan karwaya, phir maine khud har line policy se dekhi.
>
> payment-terms: milti hai
>
> credit-limits-and-holds: rules milte hain, lekin source line theek karni hai. 5.1 likha hai jo file mein istemal nahi hua, aur 2.1 istemal hua hai jo likha nahi. 2025 wali sheet mein 45 din the ya nahi, yeh bhi sheet khol kar dekhna hai.
>
> reminder-schedule: milti hai, lekin 5.1 mein hold 60 din par hai aur 4.1 mein 60 se zyada par. Rosa bataye ke poore 60 din par kya karna hai.
>
> disputes-and-credit-notes: milti hai
>
> write-off-approval: milti hai
>
> Faisla: payment-terms, disputes-and-credit-notes aur write-off-approval approve karti hoon. Baqi do abhi nahi, pehle upar wali baatein theek hon.

## Where each file stands

| Concept | Status | What is left |
| --- | --- | --- |
| Payment terms | `stable`, approved | Nothing |
| Disputes and credit notes | `stable`, approved | Nothing |
| Write-off approval | `stable`, approved | Nothing |
| Credit limits and holds | `draft` | The learner's yes. Claude corrected the source line. Claude also opened `copperleaf/archive/credit-limits-2025.csv`: all 30 customers show 45 days, so that sentence is right, and policy 2.2 agrees |
| Reminder schedule | `draft` | A decision on exactly 60 days. Section 5.1 places the hold at 60 days, and section 4.1 at more than 60 |

The run saved in [`runs/claude/`](runs/claude/) was made before these approvals, so it stays a trial run.
