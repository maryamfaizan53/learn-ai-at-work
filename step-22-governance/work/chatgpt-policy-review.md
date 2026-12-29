# Second opinion on the bank policy

> **Done.** The learner has decided all 22 points, and the bank policy and the Governance Record were corrected for them on 30 December 2026.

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

## Decisions

- **Points 1, 3, 7, 8, 12, 13, 14 and 15:** the reasons are the learner's own, saved word for word on 30 December 2026.
- **The other reasons:** Claude drafted the wording. The learner read them on 30 December 2026 and wrote "parh liye, manzoor hain" (I have read them, I agree).
- **Point 8:** changed from Accept to Reject by the learner, after reading section 10.2.
- **Points 12, 14 and 15:** decided after reading the credit policy. The learner did not repeat the label, so "Juzvi (partly)" is from Claude's draft.

M1 to M5 are the five missing items. The last column is Claude's note of what changed.

| # | Point | Decision | Status | Reason | What changed |
| --- | --- | --- | --- | --- | --- |
| 1 | Present tense, though it is only a test | Accept | Confirmed | Bank yeh parh kar samjhega ke AI hamare asli customers ke data par roz kaam kar raha hai. Jab ke abhi hum sirf farzi data par test kar rahe hain. Baad mein bank ko pata chala to baqi policy par bhi bharosa nahi karega. Is liye seedha likhna chahiye ke abhi test chal raha hai. | Policy: "we are testing", in the first lines |
| 2 | "People check it, decide and sign" | Reject | Confirmed | Yeh sirf khulasa hai. Tafseel neeche "Who checks" mein hai, aur uski kami point 11 se theek hogi. | No change |
| 3 | Bank details "never go in" | Accept | Confirmed | Rule to hai, lekin rokne wali koi cheez nahi. Misal: customer ne email mein apna account number likha ke refund yahan bhej dein. Ben ne jaldi mein poori email AI ko de di ke khulasa bana do. Bank details andar chali gayin aur kisi ne jaan boojh kar kuch ghalat bhi nahi kiya. | Policy: a rule, not a lock. Record, section 2 |
| 4 | Comparing payments with invoices | Accept | Confirmed | Payments ka invoices se milaan asal kaam hai, magar record ne ise rate nahi kiya. Record mein shamil karein, policy se na hatayein. | Record: rated as use 7 |
| 5 | "Reminders and summaries" | Accept | Confirmed | Bank ko saaf pata hona chahiye ke AI customer emails ka khulasa aur customers ki ranking bhi karega. | Policy: both uses listed |
| 6 | What it does not decide | Accept | Confirmed | Faisla insaan ka hai, lekin AI ki tayyar ki hui maloomat us par asar daalti hai. Yeh chhupana nahi chahiye. | Policy: it may prepare evidence, and a named person decides |
| 7 | Contact names "are removed" | Accept | Confirmed | Pehle customers.csv ki copy se emails wala column hatna chahiye, phir file AI ko jaye. Rosa har run se pehle file khol kar check kare. Jab tak yeh nahi hota, policy mein "removed" likhna sach nahi hai. | An email-free copy is made. Policy and record: Rosa checks it before each run |
| 8 | "Unless I have approved the tool" | Reject | Confirmed | Pehle accept kaha tha, ab Reject. Section 10.2 mein likha hai ke Owner ne tool approve kiya ho to contact names ja sakte hain. Policy ka jumla theek hai, Governance Record ko theek karna hai. | Policy: the exception for names is kept. Record, section 2: now says the same |
| 9 | The list of data that goes in | Accept | Confirmed | List adhoori hai: limits, terms, payment references aur email text bhi jaate hain. | Policy: the full list |
| 10 | "Does not write to customers" | Accept | Confirmed | AI draft likhta hai, bhejta nahi. "Send" zyada durust lafz hai. | Policy: "send" |
| 11 | Who checks the AI's work | Accept | Confirmed | Har kaam ki checking barabar nahi. Khulase se dispute reh jaye to Ben ko pata hi nahi chalega. | Policy: the check for each job. Record, section 1 |
| 12 | Refunds, and Amira's role | Juzvi (partly) | Confirmed | Overpayment ka refund Finance Manager approve karti hai, yaani Rosa (8.3). 10,000 se upar ki limit par Amira ki manzoori bhi zaroori hai (3.3). Dono baatein policy mein likhein, taake bank ko pata ho bara faisla kaun karta hai. | Policy: both are stated. Record, section 4 |
| 13 | Email text is "not an instruction" | Accept | Confirmed | AI ke khulase par bharosa kar ke bank account kabhi nahi badalna. Insaan khud asli email khole, phir customer ko us number par call kare jo pehle se hamare paas hai, email wale number par nahi. Us ke baad doosra banda approve kare, tab change ho. | Policy: it can fail, and what the person does |
| 14 | Bank changes and the call back | Juzvi (partly) | Confirmed | Call Ben karta hai, us number par jo pehle se file mein hai (9.2). Approve Rosa karti hai (9.3). Dono alag is liye hain ke ek banda dhoka kha jaye ya khud ghalat kaam kare to doosra pakar le. Policy mein dono ke role likhein. | Policy: both roles are named. Record, section 4 |
| 15 | Version 4.0 and the February review | Juzvi (partly) | Confirmed | Version 4.0 aur 20 February 2026 dono table se milte hain, yeh rakhein. Sirf "we review it every February" ki jagah "next review is in February 2027" likhein, kyun ke table mein itna hi likha hai. | Policy: "the next review is in February 2027". Record, section 4 |
| 16 | If something goes wrong | Accept | Confirmed | Rosa chhutti par ho to kaun faisla karega? Aur customer ko batana qanoonan zaroori bhi ho sakta hai. | Policy and record, section 5. The deputy is proposed, not approved |
| 17 | No schedule, savings or outside review | Reject | Confirmed | Yeh apni kamiyon ka imandar iqrar hai, wada nahi. "Weekly run" ka matlab automatic schedule bhi nahi. | No change |
| M1 | Missing: Approval status | Accept | Confirmed | Rosa pehle record mukammal aur approve kare, phir Amira policy sign kare. | Policy: Rosa approves the record first |
| M2 | Missing: Vendor details | Accept | Confirmed | Bank zaroor poochega ke data kis company ke paas jata hai aur kitni der rehta hai. | Policy and record: the tool is named. Plan and retention are open |
| M3 | Missing: Individuals (sole traders) | Juzvi (partly) | Confirmed | AI abhi limit review mein istemal nahi ho raha. Pehle maloom karein ke sole traders kaun hain, phir wada likhein. | Record: find the sole traders first. No promise in the policy |
| M4 | Missing: Ongoing checks | Accept | Confirmed | Checks record mein pehle se hain. Policy mein ek line kaafi hai. | Policy: one line |
| M5 | Missing: Independence | Juzvi (partly) | Confirmed | Chhoti company mein alag risk team mumkin nahi. Lekin quarterly 5 runs Rosa ke bajaye Amira dekh sakti hai. | Record: Amira looks at the five runs |
