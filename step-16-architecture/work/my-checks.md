# Step 16 log

*Claude made this list on 31 December 2026 from the step's own instructions. The second column says where to look, and what Claude's own check found. **How I checked** and **Result** are the learner's. Claude leaves them empty until the learner sends the words. A ➕ row may stay empty if you skip it.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 2. Each layer has one verb, and rented or owned | `architecture.md`, first table | Sorted what Copperleaf rents and owns, in the chat. The verbs are still to do | Rented: "Claude ki app, AI ka model". Owned: credit policy, customer list, payments and invoices, and the role contract (the last two after Claude's explanation) |
| 3. One rule, found in every copy | `architecture.md`, second table. The hold rule is a good one to follow | Read policy 4.1 and 5.1. The other copies are still to do | "Is liye dono bilkul ek jaisi baat nahi kehte." If the policy and the contract differ: "Policy jeetegi." Full words below |
| 4. What my app's memory holds | Settings, Memory. Claude can't see it | Looked at Claude's memory in the settings | "memory me kuch nahi mila" |
| 5. PAY-9037's state, in its case file | `corrections.csv` in step 9. The case file itself comes in step 21, case C-01 | Opened `corrections.csv` and copied the line | "PAY-9037 INV-4220 Rosa 2026-11-02 Riverside Deli confirmed this payment is for INV-4220 even though the reference says OCT STATEMENT". Asked what would happen if this were not in the file: "ye correction ki file hai yahan corrections save hoti hain" |
| 7. Each "keep" I wasn't sure of, opened | `move-test.md`, first list | Opened `credit-and-collections-policy.md` | "mojood hai" |
| 8. Draft 3 is in the change log | `role-contract.md`, last lines | Looked for the line in the change log, then decided on the draft as Rosa | "Haan." The draft was sent back with four changes, and then approved. Full words below |

## The hold rule in 4.1 and 5.1, word for word (1 January 2027)

> - Section 4.1: Invoice 60 din se zyada overdue ho to hold ka rule lagta hai.
> - Section 5.1: Reminder stages batata hai; 60 din par final notice hota hai.
> - Is liye dono bilkul ek jaisi baat nahi kehte. Theek 60 din late hone par hold nahi; 61wein din hold ka rule banta hai.
> - Hold ka faisla Finance Manager (Rosa) approve karti hain; Credit Controller (Ben) propose karta hai.

**One slip, which Claude pointed out:** the table in 5.1 gives the final notice at 45 days and the hold at 60.

**Who settles the difference, and what the worker does until then:**

> - Kaun theek karega: Copperleaf ka policy owner, Rosa aur Amira ki approval ke saath, policy ke dono sections ko consistent karega.
> - Tab tak worker kya kare: 60wein din khud hold na lagaye aur na hi ignore kare. Case ko human review ke liye Rosa ke paas bheje. Written clarification milne tak automatic action rok de.

## Memory against the policy, word for word (1 January 2027)

> Memory aur policy alag baat kahein to kis ki maanein: Approved written policy ko authority samjhein. Agar policy ke andar hi conflict ho, to worker khud faisla na kare; human clarification le.

## Rosa's decision on Draft 3, word for word (1 January 2027)

*The learner, speaking as Rosa.*

> Rosa ke taur par mera faisla: Abhi approve nahi karungi — changes ke saath wapas bhejungi.
>
> Meri wajah:
>
> 1. Change log mein "approved by Rosa (pending)" likha hai. Approval abhi confirm nahi hai.
> 2. Policy version 4.0 aur corrections file ka reference diya hai, lekin verify karna hoga ke dono available aur current hain.
> 3. Day 60 ke hold-rule conflict ko explicitly handle karna chahiye: policy conflict ho to worker khud hold na lagaye, Rosa se decision le.
> 4. Har approval ka record named person aur relevant case file mein hona chahiye.
>
> Rosa ka decision: Draft 3 ka structure achha hai, lekin in corrections ke baad final approval milegi.

**What Claude did on 1 January 2027:**

1. The approval stays pending in the change log, and the log now says that the draft was sent back.
2. Both files open. The policy is version 4.0, in force since 1 March 2026, and its next review is in February 2027. No newer version is in the repo. `corrections.csv` has one row: PAY-9037, confirmed by Rosa on 2 November 2026. The worker now has to make this check before each run.
3. and 4. Added to `role-contract.md`, under "Authority" and "Record of approvals".

**Final approval, 1 January 2027 (UTC), word for word:**

> Haan, approve hai. Teenon safety conditions add ho gayi hain: policy/files check, 60 din par manual decision, aur approval ka written record.

The contracts in steps 17 to 24 were written before this change, so they don't have these three lines.
