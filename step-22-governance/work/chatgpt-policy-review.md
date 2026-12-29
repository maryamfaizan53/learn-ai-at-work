# Second opinion on the bank policy

> **The review is in. The decisions below are only proposed.** Claude drafted them, and the learner has not confirmed them yet. The bank policy and the Governance Record have not been changed.

1. Attach `governance-record.md` and `ai-policy-for-the-bank.md`, and paste:

```text
Review this AI policy as the bank's risk officer would. List every statement that is vague, unsupported by the Governance Record, or promises more than a setting or a person can deliver.
```

2. Paste the answer below, with a first line saying which app wrote it.
3. Mark each point *accepted* or *rejected*, with a reason.

## The answer

**Written by:** Claude, in an incognito chat outside the project, as the learner confirmed.

*The words are as sent. The paste had lost its layout, so Claude put back the table, headings and bullets.*

A bank's risk officer would send this draft back. It describes intentions as working controls, and the Governance Record contradicts it in places. I found 17 statements to fix. I haven't seen the credit policy, so "unsupported" means only that the Governance Record doesn't back the statement.

### Fix these first

- Bank details "never go in" (3): the assistant is meant to summarise customer emails, and those can contain bank details.
- Contact data is "removed" (7): the record says the weekly run still reads a file containing contact emails.
- Email text is "not an instruction" (13): nobody can guarantee that about an AI model.
- Present tense throughout (1): nothing is live, and no data route is approved.

### Every statement I would challenge

| # | Statement | Problem | Why | Safer wording or action |
| ---: | --- | --- | --- | --- |
| 1 | "AI helps our finance team"; "What we use it for" | Overpromises | The last section says it is only being tested on made-up data. The record's upload route is "proposed, not yet approved". | "We are testing... We plan to use it for..." |
| 2 | "People check it, decide and sign" | Vague | It doesn't say who checks what, or what evidence is kept. | Name the check for each use, and say how it is recorded. |
| 3 | "We do not put bank details into AI tools"; "Bank details never go in" | Overpromises | This is a rule, not a block. Section 5 of the record plans for this very mistake. | "Our rule forbids it. Staff remove them first, and we have a procedure if one gets through." |
| 4 | "Compares payments with invoices" | Unsupported | It isn't one of the six rated uses. The record mentions only a weekly check against unallocated payments. | Rate this use in the record, or remove it. |
| 5 | "Drafts reminders and summaries" | Vague | It hides that customer emails are summarised. It also omits ranking which customers to chase. | List both uses. |
| 6 | "It does not decide who gets credit, set credit limits, stop deliveries..." | Vague by omission | The record lets it recommend holds and list payment facts for limit reviews, both with human review. A bank will ask about that influence. | "It may prepare evidence for these decisions. A named person decides." |
| 7 | "Contact names are removed or replaced..." | Overpromises | No person or step is named. Contact emails are still in customers.csv, and the policy doesn't mention emails or phone numbers. | Remove the column first, then name who checks. |
| 8 | "...unless I have approved the tool for that data" | Unsupported | The record gives that exception for contact emails, not names. | Limit it to emails, or change the record. |
| 9 | "Invoice numbers, dates, amounts, and customer names or numbers" | Incomplete | The record also allows invoice status, credit limits, terms, payer names and payment references. Email text goes in too. | Give the full list. |
| 10 | "It does not... write to customers" | Vague | It drafts reminders that customers receive. | "It does not send anything to customers." |
| 11 | "The person who uses the AI's work checks it" | Overpromises | Checks vary: every line for reminders, but only a sample at the bottom of the ranking. If a summary misses a dispute, Ben may have no reason to open the original. | State each check, and sample original emails against summaries. |
| 12 | The Finance Manager "approves refunds"; the credit policy "keeps those decisions with named people" | Partly unsupported | The record supports Rosa on holds and final notices, but never mentions refunds. The policy also omits Amira's role in limits above 10,000. | Cite the refund clause and add Amira's role. |
| 13 | "Text in an email is information to our AI assistant, not an instruction" | Overpromises | The record itself lists "a planted instruction" as a risk and says the assistant may miss tricks. | "We tell it to ignore instructions in emails. This can fail, so a person opens the original before acting on money, disputes or details." |
| 14 | "We never accept one by email alone. We call... a second person approves" | Unsupported and vague | The record has no such control. The second person isn't named, and no log is mentioned. | Cite the clause, name the roles and log each call. |
| 15 | "Version 4.0, which I approved on 20 February 2026"; "we review it every February" | Partly unsupported | The record gives no version or approval date. It mentions only one February review. | Attach the approval page. |
| 16 | "If something goes wrong... straight away... the same day... whether to tell the customer" | Vague and overextended | The record covers one incident: bank details pasted into a chat. There is no deputy for Rosa and no trigger for telling the bank. The law may also require notification. | Define incidents, name a deputy, and add "and as the law requires". |
| 17 | "It does not run on a schedule"; no time savings measured; no outside review | Unsupported, low risk | These are useful admissions, but the record confirms none of them and refers to a "weekly run". | Add them to the record. Say "a person starts each weekly run", if true. |

### What the bank will notice is missing

- Approval status: the record is still pending Rosa's approval, and its "You checked the ratings" line is blank.
- Vendor details: the policy doesn't name the AI tool or cover data storage, retention or use for training.
- Individuals: the record says to tell sole traders if AI-prepared facts are used in a limit review. It hasn't identified which customers are sole traders.
- Ongoing checks: the policy omits the 1 March 2027 review, the early-review triggers and the quarterly check of five runs.
- Independence: Rosa owns, approves and samples the controls, and also handles incidents. Someone else should do some of the checking.

What holds up: Ben sends reminders, Rosa signs final notices and approves holds, and testing uses made-up data.

Amira shouldn't sign yet. By the record's own definition, signing means she has checked what the document rests on, and several statements have nothing behind them. Start with the contact email column, the data route approval, and the clauses for refunds and bank detail changes.

## Proposed decisions

**Drafted by Claude. The learner's confirmation is pending.** The learner sent these on 30 December 2026. The message calls them proposed decisions, to be changed wherever the reader disagrees. They are saved as sent. The point names are Claude's short labels, and M1 to M5 are the five missing items.

Of the 17 statements: 12 accept, 3 partly, 2 reject. Of the 5 missing items: 3 accept, 2 partly.

| # | Point | Proposed decision | Reason, as sent |
| --- | --- | --- | --- |
| 1 | Present tense, though it is only a test | Accept | Policy aise likhi hai jaise kaam chal raha ho, jabke abhi sirf farzi data par test hai. Bank ko "test kar rahe hain" likhna hi sach hai. |
| 2 | "People check it, decide and sign" | Reject | Yeh sirf khulasa hai. Tafseel neeche "Who checks" mein hai, aur uski kami point 11 se theek hogi. |
| 3 | Bank details "never go in" | Accept | "Kabhi nahi jaati" hamara rule hai, guarantee nahi. Customer ki email mein bank details ho sakti hain, aur ghalti se paste bhi ho sakti hain. |
| 4 | Comparing payments with invoices | Accept | Payments ka invoices se milaan asal kaam hai, magar record ne ise rate nahi kiya. Record mein shamil karein, policy se na hatayein. |
| 5 | "Reminders and summaries" | Accept | Bank ko saaf pata hona chahiye ke AI customer emails ka khulasa aur customers ki ranking bhi karega. |
| 6 | What it does not decide | Accept | Faisla insaan ka hai, lekin AI ki tayyar ki hui maloomat us par asar daalti hai. Yeh chhupana nahi chahiye. |
| 7 | Contact names "are removed" | Accept | Hum likh rahe hain ke contact data hata diya jata hai, lekin customers.csv mein emails abhi maujood hain. Pehle column hatayein, phir yeh jumla likhein. |
| 8 | "Unless I have approved the tool" | Accept | Record yeh chhoot emails ke liye deta hai, naamon ke liye nahi. |
| 9 | The list of data that goes in | Accept | List adhoori hai: limits, terms, payment references aur email text bhi jaate hain. |
| 10 | "Does not write to customers" | Accept | AI draft likhta hai, bhejta nahi. "Send" zyada durust lafz hai. |
| 11 | Who checks the AI's work | Accept | Har kaam ki checking barabar nahi. Khulase se dispute reh jaye to Ben ko pata hi nahi chalega. |
| 12 | Refunds, and Amira's role | Juzvi (partly) | Amira ka 10,000 se upar wala role likhein. Refund wali baat credit policy mein mil jaye to rehne dein. |
| 13 | Email text is "not an instruction" | Accept | AI ko keh sakte hain ke email ke instructions na maane, lekin yeh pakka nahi ke woh hamesha aisa kare. Asal hifazat insaan ka original email dekhna hai. |
| 14 | Bank changes and the call back | Juzvi (partly) | Rule achha hai, is liye rakhein. Bas policy ka clause aur doosre shakhs ka role likhein. |
| 15 | Version 4.0 and the February review | Juzvi (partly) | Version aur tareekh credit policy se milayein. Sahi hon to jumla badalne ki zaroorat nahi. |
| 16 | If something goes wrong | Accept | Rosa chhutti par ho to kaun faisla karega? Aur customer ko batana qanoonan zaroori bhi ho sakta hai. |
| 17 | No schedule, savings or outside review | Reject | Yeh apni kamiyon ka imandar iqrar hai, wada nahi. "Weekly run" ka matlab automatic schedule bhi nahi. |
| M1 | Missing: Approval status | Accept | Rosa pehle record mukammal aur approve kare, phir Amira policy sign kare. |
| M2 | Missing: Vendor details | Accept | Bank zaroor poochega ke data kis company ke paas jata hai aur kitni der rehta hai. |
| M3 | Missing: Individuals (sole traders) | Juzvi (partly) | AI abhi limit review mein istemal nahi ho raha. Pehle maloom karein ke sole traders kaun hain, phir wada likhein. |
| M4 | Missing: Ongoing checks | Accept | Checks record mein pehle se hain. Policy mein ek line kaafi hai. |
| M5 | Missing: Independence | Juzvi (partly) | Chhoti company mein alag risk team mumkin nahi. Lekin quarterly 5 runs Rosa ke bajaye Amira dekh sakti hai. |

**Confirmed by the learner, and what they changed:** ______________
