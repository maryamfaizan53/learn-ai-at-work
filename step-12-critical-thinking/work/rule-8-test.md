# Rule 8: the same question before and after

*Run on 1 January 2027 in two new threads of the project. Both answers are saved word for word. Only the links and dividing lines are left out.*

**The rule, added to the project instructions at the learner's request:**

> 8. A note that recommends a decision marks each claim as a checked fact (with its file), an inference or an assumption, and names who decides, quoting the policy section that says so.

## What the learner found in the first draft

| Check | Learner's answer |
| --- | --- |
| Har baat par fact / andaza / assumption ka nishan tha | "nahi" |
| Faisla karne wale ka naam aur policy ki line thi | "han" |

The learner first answered these the other way round, and corrected them after Claude pointed to the relevant parts of the draft.

**The difference the rule made, in the learner's words:**

> Facts aur assumptions alag ho gaye. Ab har baat ko evidence ke saath verify karna asaan tha.

**The learner's check of INV-4141 in `figures.csv`:** invoice date 23 July 2026, due 22 August 2026, 1,414.76 open, 72 days overdue, age band 61 to 90, not disputed. Claude compared these with the file, and they match. The learner wrote £1,414.76; the file gives no currency.

## Limits of this test

- The first thread also read the finished `harbourline-decision.md`, so its draft was not fully independent.
- The second thread was told to use only the four files and not to open step 12.
- The message that started the second thread contained the rule's text. So this shows that a draft follows the rule when it sees it. It does not prove that the project instructions alone are enough. A new thread with only the question would show that.

## Before the rule

> Draft ka jawab: haan, credit par deliveries rokni chahiye, lekin hold hatane ka raasta saath dena chahiye. Faisla Rosa ka hai. Maine kuch save nahi kiya.
>
> **First draft: should Copperleaf stop Harbourline Hotels Group's deliveries?**
>
> **Recommendation.** Yes. Place the account on hold now, which stops new deliveries on credit, and offer Harbourline a written payment plan so that the hold can be lifted quickly.
>
> **Why.** On 2 November 2026 Harbourline (C001) owes 10,211.79 on five invoices. All five are overdue and none is disputed (`figures.csv`). The oldest, INV-4141 for 1,414.76, is 72 days overdue. Policy 4.1 places an account on hold when "any invoice is more than **60 days overdue**", and 4.2 says that "no new orders are delivered on credit" during a hold. The balance is well under the 25,000 limit (`customers.csv`), but that doesn't help, because either trigger is enough. A second invoice, INV-4161 for 1,115.12, is 58 days overdue and passes 60 days on 5 November.
>
> **What Harbourline says.** Its email of 29 October blames a new finance system. It expects to pay everything by the end of November, or offers to pay half in November and half in December. It asks us to keep delivering because its hotels are fully booked through December. None of this is confirmed, and an offer by email is not yet an agreed plan.
>
> **The way back.** Under 4.4, Rosa may lift the hold once its cause is cleared or "a written payment plan has been agreed". Paying INV-4141 alone would help only until 5 November, so the plan should cover all five invoices.
>
> **Who decides.** Policy 4.3: "The Credit Controller proposes a hold. The Finance Manager approves it." So Ben proposes and Rosa approves. Amira is told the same day, because the limit is above 10,000.
>
> Do baatein:
> - Repo mein Step 12 ka decision note pehle se hai. Maine usay bhi parha, is liye yeh draft us se poori tarah independent nahi hai.
> - Agar yeh instruction 10 ka test hai, to mujhe is thread mein project instructions ka koi rule nazar nahi aa raha, rule 8 bhi nahi. Test se pehle usay Project settings mein check kar lein.
>
> Is draft ko maanne se pehle, aap sab se pehle kaunsa claim check karna chahenge, aur kis file mein?

## After the rule

> Rule 8 project instructions mein add ho chuka hai. Usi rule ke mutabiq Harbourline ka pehla draft yeh hai. Main ne ise kahin save nahi kiya.
>
> **Should Copperleaf stop Harbourline Hotels Group's deliveries?** (first draft, ledger as of 2 November 2026)
>
> **Recommendation:** Yes. Place the account on hold and stop new deliveries on credit until INV-4141 is paid, along with any other invoice that has passed 60 days by then, or a written payment plan is agreed.
>
> **Who decides:** Rosa, the Finance Manager. Policy 4.3: "The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day." Harbourline's limit is 25,000, so Amira must be told.
>
> **Checked facts**
> - INV-4141 (1,414.76) is 72 days overdue. (`figures.csv`)
> - Policy 4.1 places an account on hold when "any invoice is more than **60 days overdue**". Policy 4.2 then says "no new orders are delivered on credit". (`credit-and-collections-policy.md`)
> - Harbourline owes 10,211.79 on five invoices. All are overdue and none is disputed. (`figures.csv`)
> - The balance is within the 25,000 limit, so only the 60-day rule triggers the hold. (`customers.csv`, `figures.csv`)
> - The account is "Active - under review", not on hold. (`customers.csv`)
> - Harbourline says it expects to pay everything by the end of November, or else in two halves in November and December. It asks us to keep delivering. (`01-harbourline-payment-delay.md`)
>
> **Inferences**
> - The email alone doesn't prevent a hold: it offers a plan, but none has been agreed in writing.
> - If unpaid, INV-4161 (1,115.12) will also pass 60 days on 5 November.
> - A written plan could restart deliveries soonest. Policy 4.4 lets only the Finance Manager lift a hold.
>
> **Assumptions**
> - No payment or agreed plan has arrived since the ledger date.
> - The new finance system is the real cause of the delay. Nothing in the four files confirms it.
> - Stopping deliveries could strain the relationship, because Harbourline says its hotels are full through December.
>
> **Next step, if Rosa approves:** tell Amira the same day, then offer Harbourline a written plan with dates and amounts.
>
> Aap check karein: `figures.csv` mein INV-4141 ke 72 din, aur policy ke sections 4.1 aur 4.3. Phir batayein ke draft mein kya badalna hai.
