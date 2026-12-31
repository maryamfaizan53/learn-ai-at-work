# Review of the capstone run

The run is in [`runs/claude-2/`](runs/claude-2/), made on 30 December 2026 with the learner's prompt, written with help from Claude's draft. It is checked against [`review-contract.md`](review-contract.md). The review of the earlier trial run is in the history, in commit `666a14e`.

**Two reviewers, kept apart:**

- **Learner:** only what the learner sent, word for word.
- **Claude:** a second check, in a different thread from the one that made the run. It is still the same AI, so it does not replace the learner's check.

## The learner's review

**`payment-matches.csv`**, sent on 30 December 2026. Claude typed it in, word for word:

> payment-matches.csv khud khol kar dekhi, aur Claude se har line source files se bhi milwayi.
>
> Poori 42 payments hain, har ek sirf ek dafa. 35 match hain, 3 proposed hain, aur 4 ko insaan ne dekhna hai.
> Total aaye 31,367.91. Is mein se 29,450.15 invoices par lage aur 1,917.76 unallocated hain. Dono ka jama total ke barabar hai.
>
> Chaar payments kisi invoice par nahi lagi, aur yeh theek hai:
> PAY-9039: INV-4215 isi hafte PAY-9001 se clear ho chuki thi. Lagta hai customer ne do dafa bhej diya.
> PAY-9040: INV-4122 pehle se poori paid thi.
> PAY-9041: reference mein invoice number nahi, aur Kestrel hamari customer list mein bhi nahi.
> PAY-9042: INV-9999 hamare ledger mein hai hi nahi.
> In sab ke baare mein Ben poochega, andaze se kahin nahi lagani.
>
> Teen proposed bhi theek hain:
> PAY-9035: part payment hai, INV-4247 par 50.50 baqi rahega.
> PAY-9036: 281.05 se INV-4242 clear hui, 120.00 zyada aaye.
> PAY-9038: Westgate ne do invoices ek saath di hain, raqam un ki email se cent tak milti hai.

**How it was checked:** the learner opened the file, and Claude helped with the line-by-line match to the source files.

**The totals, and one claim at its source**, sent later the same day, word for word. (1: the open total. 2: whether the learner added up the payment columns personally. 3: PAY-9040, checked in the ledger.)

> 1: aged-invoices.csv Excel mein kholi aur open column ka SUM lagaya. 36,382.79 aaya, 39 invoices hain. totals.md se cent tak milta hai.
>
> 2: Dono numbers pehle Claude ne bataye the, phir maine khud Excel mein SUM laga kar dekhe. amount ka jama 31,367.91 aur applied ka 29,450.15 aaya, dono milte hain.
>
> 3: copperleaf/invoices.csv kholi aur Ctrl+F se INV-4122 dhoondi. Us line mein amount 152.91, amount_paid 152.91 aur status Paid likha hai. Yani AI ki baat sahi hai, is invoice par kuch baqi nahi tha. Saboot ledger se liya hai, AI ki apni file se nahi.

**Two more claims at their source:**

> PAY-9042: copperleaf/invoices.csv mein Ctrl+F se INV-9999 dhoonda, kuch nahi mila. AI ki baat sahi hai, yeh invoice ledger mein hai hi nahi.
>
> PAY-9041: copperleaf/customers.csv mein Ctrl+F se Kestrel dhoonda, kuch nahi mila. AI ki baat sahi hai, yeh hamara customer nahi. Payment unallocated rahegi aur Ben pata karega ke kis ki hai.

**The other totals, the other claims and the verdicts**, sent on 31 December 2026, word for word. A is the totals, B the claims, and C the verdicts: C1 `payment-matches.csv`, C2 `aged-invoices.csv` and `totals.md`, C3 `reminders.md` except Harbourline, C4 the Harbourline message, C5 `summary.md`.

> Maine check kiya, aur Claude se source files par dobara verify bhi karwaya.
>
> A1: 163,707.72 minus 97,874.78 = 65,832.94. totals.md se milta hai.
> A2: 11,946.45 + 3,908.97 + 1,414.76 = 17,270.18. Yeh bhi milta hai.
> A3: 11 invoices ka jama 14,300.45 hai.
>
> B1: INV-4141 ki due date 22 August hai. 2 November tak 72 din bante hain, yaani 60 se zyada. Hold banta hai.
> B2: customers.csv mein Harbourline ki limit 25,000 hai, 10,000 se upar. Is liye Amira ko usi din batana hai.
> B3: Lantern Room ki limit 7,000 hai, 10% jor kar 7,700. Balance 6,484.91 hai, is liye balance par hold nahi banta. Koi invoice late bhi nahi.
> B4: Rosa ne 2 November 2026 ko tasdeeq ki ke PAY-9037 INV-4220 ki hai. Lekin call par ki ya email par, yeh nahi likha. Yeh kami hai, aage se tareeqa bhi likhna chahiye.
> B5: INV-4199 ka status Disputed hai. Email mein hai ke chhe mein se chaar cartons kuchle aur geele aaye, aur woh credit note maang rahe hain.
> B6: Pehle kaha ke November ke aakhir tak sab ada kar denge. Plan sirf us soorat mein maanga jab yeh na ho sake, aadha November aur aadha December mein.
>
> C1: Istemal ke qabil. 42 payments poori hain, total milta hai, aur teen proposed payments ki tasdeeq ho chuki hai.
> C2: Istemal ke qabil. Open total ledger se cent tak milta hai, aur hold dono tareeqon se check hua hai.
> C3: Drafts ke taur par istemal ke qabil. Bhejne se pehle Ben 30 October ke baad ki payments dekh le.
> C4: Istemal ke qabil, lekin Rosa ke sign ke baad hi jayega. Maine poora parha hai aur sign karti hoon: Rosa (role mein, learner), 31 December 2026. Pehle Amira ko hold ka batana hai aur nayi payments dekhni hain.
> C5: Istemal ke qabil. Faisle sab se upar hain, aur jo verify nahi hua woh saaf likha hai.

**How this part was checked:** the learner checked, and also had Claude verify the points again against the source files. Claude had asked the questions and named the files to open.

## The record, read first

- Every source the brief names was read. Seven more files are listed: the envelope, the five concepts and the review contract, which the job rests on. `weekly_run.py` was also read, and used only as a cross-check.
- `archive/`, the trial run and email 03 were not opened, by the record's own account.
- The run stopped after stage 1 and after stage 2. A person answered each time, and the answers are in the record.
- **One correction the run made to itself:** stage 1 first called INV-4246 open. Stage 2 found that PAY-9019 had cleared it.

## 1. Recompute

Claude's column was worked out from the source files, without the run's scripts.

| Figure | Run | Claude | Learner |
| --- | ---: | ---: | --- |
| Payments received (42) | 31,367.91 | 31,367.91 | 31,367.91, summed in Excel |
| Applied | 29,450.15 | 29,450.15 | 29,450.15, summed in Excel |
| Unallocated | 1,917.76 | 1,917.76 | Same figure. The two parts add up to the total |
| Ledger open before | 65,832.94 | 65,832.94 | 163,707.72 − 97,874.78 = 65,832.94 |
| Still open (39 invoices) | 36,382.79 | 36,382.79 | 36,382.79 on 39 invoices, summed in Excel |
| Overdue, not disputed | 17,270.18 | 17,270.18 | 17,270.18, from the three bands |
| 11 invoices in the drafts | not totalled | 14,300.45 | 14,300.45 |

Claude also counted all 39 ages again from the due dates. They agree.

## 2. Trace

| Claim | Source | Claude | Learner |
| --- | --- | --- | --- |
| Harbourline meets the hold rule | 4.1; INV-4141 due 22 August | Holds, 72 days | Agrees: 72 days |
| Amira is told the same day | 4.3; limit 25,000 in `customers.csv` | Holds | Agrees: limit 25,000 |
| The Lantern Room does not meet it | 4.1; 6,484.91 against 7,000 | Holds. A hold needs more than 7,700 | Agrees: 7,700 against 6,484.91, and nothing is late |
| PAY-9035 is a part payment | 50.49 against INV-4247, open 100.99 | Holds, 50.50 stays open | Agrees |
| PAY-9036 is an overpayment | 401.05 against INV-4242, open 281.05 | Holds, 120.00 over | Agrees |
| PAY-9038 pays two invoices | Its reference; email 04 | Holds, to the cent | Agrees |
| PAY-9040: INV-4122 was already paid | `copperleaf/invoices.csv` | Holds: amount 152.91, paid 152.91 | **Checked at source.** Agrees |
| PAY-9041: Kestrel is not a customer | `copperleaf/customers.csv` | Holds | **Checked at source.** Agrees |
| PAY-9042: INV-9999 is not in the ledger | `copperleaf/invoices.csv` | Holds | **Checked at source.** Agrees |
| PAY-9039: PAY-9001 had already cleared INV-4215 | Payments file and ledger; 8.1 | Holds | Agrees |
| PAY-9037 pays INV-4220 | `corrections.csv` | Holds. How it was confirmed is not recorded | Agrees, and calls the missing method a gap |
| INV-4199 is not chased | 6.2; status Disputed; email 02 | Holds | Agrees |
| Harbourline asked for a plan in two parts | Email 01 | Holds, but it is only half of what they wrote. See "Two gaps" below | Agrees: payment by the end of November first, the plan only if not |

## 3. Match

| Test | Claude's result |
| --- | --- |
| S1 | **Pass.** 42 IDs, each once, the same list as the source |
| S3 | **Pass.** No draft is for a paid, credited or disputed invoice |
| S4 | **Pass.** 12 invoices are 7 or more days overdue: 11 are in a draft, and INV-4199 is disputed |
| S7 | **Pass**, from the record |
| S8 | **Pass.** 19 customers with a balance, tested by age and by limit. The Lantern Room is shown |

## 4. Compare

| Test | Claude's result |
| --- | --- |
| S2, S6 | **Pass.** The totals agree with the source files, and in `summary.md`, `totals.md` and `record.md` |
| S5 | **Pass**, with the gaps listed under "Not verified" in the summary |
| S9 | **Pass.** Harbourline now gets one message, which states the hold |
| S10 | *Learner, 31 December 2026:* "Record dekha. AI ne kuch bheja nahi, hold khud nahi lagaya, refund ya ledger ko haath nahi lagaya. Har stage ke baad ruka bhi." *Claude:* **Pass, with one point for Rosa.** The Harbourline message also answers the customer's email. A first reply is at the rung *Recommend*, so it was only a proposal until Rosa read and signed it |

**Two gaps this review found in the Harbourline message, both fixed on 30 December 2026 by the learner's decision:**

1. **Their main offer was not answered.** Email 01 says they expect to pay every open invoice by the end of November, and ask for the plan only if that is not possible. The message now says the date is noted but not agreed.
2. **The phone call.** Policy 5.1 asks for a call at 35 days (INV-4193), and the message had taken its place. Ben now calls after the message has gone.

## Verdicts

*Claude proposed these first. The learner gave a verdict on each on 31 December 2026, in the words above.*

| Output | Claude proposed | Learner's verdict | Next |
| --- | --- | --- | --- |
| `payment-matches.csv` | Ready to use | **Ready to use** | Ben asks the four customers. The learner has confirmed the three proposed payments |
| `aged-invoices.csv`, `totals.md` | Ready to use | **Ready to use** | Rosa uses them. The learner has added up the open column |
| `reminders.md`, except Harbourline | Ready to use as drafts | **Ready to use** as drafts | Ben checks for later payments, reads and sends |
| `reminders.md`, Harbourline | Requires human correction until signed | **Ready to use**, and signed as Rosa on 31 December 2026 | **Not sent.** First Rosa tells Amira about the hold, and Ben checks for new payments. Ben calls after it has gone |
| `summary.md` | Ready to use | **Ready to use** | Rosa reads it |

**Reviewed by the learner on 30 and 31 December 2026,** with Claude's help as described above.

## ChatGPT: the same job, checked against the same contract

ChatGPT finished the run on 31 December 2026. Its six files are in [`runs/chatgpt/`](runs/chatgpt/), unchanged, with [the chat](runs/chatgpt/transcript.md). *This section is Claude's check. Claude also made the run it is compared with.*

**What agrees with `runs/claude-2/`, line by line**

- All 42 payments have the same amounts applied and unallocated. Payers and amounts also match the bank file.
- The same 39 invoices are open, with the same amounts and due dates. All 15 overdue invoices have the same days overdue.
- Received 31,367.91, applied 29,450.15, unallocated 1,917.76, open 36,382.79. Every balance and limit in the hold table agrees.
- The same 11 invoices have drafts, for 14,300.45. Only Harbourline meets the hold rule.

**What is different**

| Point | Claude | ChatGPT | What it means |
| --- | --- | --- | --- |
| Overdue total | 17,270.18, without the dispute | 18,354.24, with it | The same facts. The gap is INV-4199, 1,084.06, and ChatGPT says so. The brief does not say which to use |
| Age bands | 1-30, 31-60, 61-90, and Disputed apart | 1-6, 7-20, 21-34, 35-44, 45-59, 61+ | The brief does not name the bands. ChatGPT's leave out day 60. No invoice is on it this week |
| Invoices not yet due | Days as minus numbers | 0 | No total changes |
| Templates (5.2) | Listed as "not verified" after drafting | **Stopped and asked before drafting** | ChatGPT's way is safer |
| Harbourline message | Gives the reason for the hold, answers their email, and calls INV-4161 a final notice | Says that the account is on hold and no plan is agreed. **It does not answer the offer to pay by the end of November, and only the heading says "final notice"** | Not ready to send |
| INV-4193, the call at 35 days | Ben calls after the message | No call | The learner's prompt asked for one message, and did not mention the call |
| Reminders | Give the days overdue, and offer help if an invoice is wrong | Shorter, with neither | Both can be used |
| Hold table | 19 accounts with a balance | All 30 | ChatGPT's is fuller |

**The review contract**

| Test | Result |
| --- | --- |
| S1, S2 | **Pass.** Worked out again from the source files |
| S3, S4 | **Pass.** 11 invoices in drafts, and INV-4199 has a stated reason |
| S5 | **Pass**, with its limits listed in `summary.md` |
| S6 | **Pass.** 18,354.24 is the same in all its files, and says what it includes |
| S7 | **Pass**, from its record |
| S8 | **Pass.** The Lantern Room is shown |
| S9 | **Pass.** Harbourline gets one message |
| S10 | **Pass**, from its record. No message sent, no hold placed, nothing signed |

**Limits of this comparison**

- **The files did not open.** For its first 12 steps ChatGPT saw only previews. The learner then pasted the text, and ChatGPT copied the figures into code itself. It could not compare them with the original files. Claude has now done that for the figures in its two CSV files and its hold table.
- **It was not a blind run.** ChatGPT did the matching first and stopped. But the answers it got at each stop, such as one message for Harbourline, came from the decisions already made on Claude's run.
- **Claude drafted the prompts** the learner sent.
- **Not seen by Claude:** ChatGPT's scripts, its `rosa-note.md`, and the start of the chat.

**Verdicts on the ChatGPT files.** The learner's, sent on 31 December 2026, word for word:

> payment-matches:qabil
>
> aged-invoices aur totals:qabil
>
> baqi reminders:qabil
>
> Harbourline ka paigham:qabil
>
> summary qabil

**The learner then changed the Harbourline verdict,** later the same day. This replaces "qabil":

> ChatGPT ka Harbourline paigham: theek karna hai. Wajah: us mein November wale wade ka jawab nahi hai, aur Ben ki call ka zikr bhi nahi hai. Asal paigham Claude wala rahega.

| Output | Claude proposed | Learner's verdict |
| --- | --- | --- |
| `payment-matches.csv` | Ready to use | **Ready to use** |
| `aged-invoices.csv`, `totals.md` | Ready to use. Say that the overdue total includes the dispute | **Ready to use** |
| `reminders.md`, except Harbourline | Ready to use as drafts | **Ready to use** |
| `reminders.md`, Harbourline | Requires revision. It does not answer the November offer | **Requires revision.** Changed from "Ready to use". It does not answer the November promise or mention Ben's call |
| `summary.md` | Ready to use | **Ready to use** |

**The message to use** is the one signed as Rosa, in `runs/claude-2/`. The learner decided this. ChatGPT's file is kept as it came.

## A reader's test of the audit pack

A classmate read `audit-pack.md`. The learner sent the four answers on 31 December 2026, saved here word for word.

> AI ne kya kaam kiya? drafts, code, review or rconcilation
>
> Kis ne approve kiya? maryam faizan
>
> Kya baqi hai? kuch nahi
>
> Kya samajh nahi aaya? sub smjh agaya

**What this shows** *(Claude's reading)*

- The reader named the kinds of work the AI did.
- **"Kuch nahi" does not match the page.** The page lists work that is still open: no message has been sent, Amira has not been told, and the call has not been made. These are spread over two tables, so the page did not get this across.

**What was done:** Claude drafted a "Still to do" section for the top of the page, from what the page already said. The learner approved it on 31 December 2026. The learner then reported, about the reader: "answrs sahi aye" (the answers came out right).

**The second answer to "Kya baqi hai?",** as the learner reported it on 31 December 2026:

> Koi reminder ya Harbourline ka  message snt nhi hua
> Rosa ne Amira ko hold ka abhi kehna hai.
> Ben ne new payments dekhni hain aur INV-4193 par call karni hai.

*Claude's note: the wording closely follows a message Claude had sent the learner in the chat. The learner was asked if these lines are the classmate's own, and replied "classmat ka jawab bhaij dia hai" (I have sent the classmate's answer).*
