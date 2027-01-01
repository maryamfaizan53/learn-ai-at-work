# Step 16 log

*Claude made this list on 31 December 2026 from the step's own instructions. The second column says where to look, and what Claude's own check found. **How I checked** and **Result** are the learner's. Claude leaves them empty until the learner sends the words. A ➕ row may stay empty if you skip it.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 2. Each layer has one verb, and rented or owned | `architecture.md`, first table | Sorted what Copperleaf rents and owns, in the chat. The verbs are still to do | Rented: "Claude ki app, AI ka model". Owned: credit policy, customer list, payments and invoices, and the role contract (the last two after Claude's explanation) |
| 3. One rule, found in every copy | `architecture.md`, second table. The hold rule is a good one to follow | Read policy 4.1 and 5.1. The other copies are still to do | "Is liye dono bilkul ek jaisi baat nahi kehte." Full words below |
| 4. What my app's memory holds | Settings, Memory. Claude can't see it | Looked at Claude's memory in the settings | "memory me kuch nahi mila" |
| 5. PAY-9037's state, in its case file | `corrections.csv` in step 9. The case file itself comes in step 21, case C-01 | Opened `corrections.csv` and copied the line | "PAY-9037 INV-4220 Rosa 2026-11-02 Riverside Deli confirmed this payment is for INV-4220 even though the reference says OCT STATEMENT". Asked what would happen if this were not in the file: "ye correction ki file hai yahan corrections save hoti hain" |
| 7. Each "keep" I wasn't sure of, opened | `move-test.md`, first list | Opened `credit-and-collections-policy.md` | "mojood hai" |
| 8. Draft 3 is in the change log | `role-contract.md`, last lines | | |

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
