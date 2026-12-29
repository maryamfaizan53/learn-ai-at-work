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

## The last two, later the same day

The learner's own words, typed in by Claude word for word:

> Hold 61 din par, 60 par nahi. Asal rule 4.1 hai aur us mein "60 se zyada" likha hai. 5.1 ka table khud section 4 ki taraf bhejta hai. Hold se customer ka maal ruk jata hai, is liye shak ho to ek din pehle rokna theek nahi. 60 par Ben sirf hold ki tajweez tayyar karega, aur 61 par bhi payment na aayi ho to main approve karungi. Agar balance limit se 10 percent se zyada upar ho to woh alag wajah hai, us mein 61 din ka intezar nahi hoga. Jis customer ki limit 10,000 se upar ho, us ke hold ka Amira ko usi din batana hai (4.3). reminder-schedule mein yeh note likh dein, aur agle policy review mein Amira se 5.1 ka table bhi saaf karwa lein.
>
> credit-limits-and-holds approve karti hoon. Source line aur 45 din wali baat dono khud dekh li hain.
>
> reminder-schedule: approve karti hoon, 61 din wala note khud dekh liya hai.

**About the 61-day note:** it was not in the file when the learner wrote this. The approval was given on the rule in the message above. Claude then wrote the note in English from those words, and the learner read it in the file later the same day: "61 din wala note ab file mein parh liya hai, theek hai."

## Where each file stands

All five are `stable`, approved by Rosa (in role, by the learner) on 30 December 2026.

| Concept | Note |
| --- | --- |
| Payment terms | Approved as it was |
| Disputes and credit notes | Approved as it was |
| Write-off approval | Approved as it was |
| Credit limits and holds | Source line corrected before approval. All 30 customers in `copperleaf/archive/credit-limits-2025.csv` show 45 days, and policy 2.2 agrees |
| Reminder schedule | Version 4, with the 61-day note. Version 3 is in `ksor/history/` |

The run saved in [`runs/claude/`](runs/claude/) was made before these approvals, so it stays a trial run. It already used "more than 60 days" for a hold, and no invoice in it was exactly 60 days overdue.
