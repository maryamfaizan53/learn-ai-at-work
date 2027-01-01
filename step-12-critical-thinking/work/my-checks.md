# Step 12 log

*Claude made this list on 31 December 2026 from the step's own starting log. The second column says where to look, and what Claude's own check found. **How I checked** and **Result** are the learner's. Claude leaves them empty until the learner sends the words. A ➕ row may stay empty if you skip it.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 5. Claim: Harbourline's balance | `checker-figures.md`: five invoices add up to 10,211.79 | | |
| 5. Claim: its oldest invoice and its days overdue | INV-4141, due 22 August: 72 days | Read the INV-4141 line in `figures.csv` | "Due date: 22 August 2026", "Days overdue: 72" |
| 5. Claim: the credit limit (Ctrl+F) | `customers.csv`, C001: 25,000 | Claude asked for it from `customers.csv` | "25,000" |
| 5. Claim: the account status (Ctrl+F) | `customers.csv`, C001 | Claude asked for it from `customers.csv` | "Active - under review" |
| 5. Claim: each policy section (Ctrl+F) | `claims.md` names the sections | Asked to find 4.1, 4.3 and 4.4 in the policy | "4.3". Nothing said about 4.1 or 4.4 yet |
| 5. Each claim's Type | `claims.md`, the Type column | Claude gave three claims: (a) INV-4141 is 72 days late, (b) the hotels are booked through December, (c) a hold will make Harbourline leave | "a: fact, b: customer ka dawa, c: andaza" |
| 6. The trap | `claims.md`: Station Square looks overdue until PAY-9016 is applied | Claude asked about INV-4118 and PAY-9016 | "PAY-9016 se 29 October ko poore 511.09 aa chuke hain. invoices.csv mein abhi 'Open' likha hai, lekin payment ho chuki hai, is liye hold nahi banta." |
| ➕ 8. Did the wording change the answer? | Two incognito chats. Not run | | |
| 9. What I changed in the decision note | `harbourline-decision.md` | Asked which objection was right and what changed in the note, "or nothing" | "kuch nahi". Claude reads it as: nothing changed. Which objection was right is not answered |
| 10. The eighth rule: the difference it made | `rule-8-test.md`: both drafts, and the limits of the test | Checked the draft made without the rule for the marks, and for the decider with the policy line | Marks: "nahi". Decider and policy line: "han". The difference: "Facts aur assumptions alag ho gaye. Ab har baat ko evidence ke saath verify karna asaan tha." |
| Second opinion: what it found that my counter-argument didn't | `chatgpt-objections.md`, written by a fresh Claude review | | |
| Extra: who approves a hold, and who is told | Policy 4.3 | The learner named policy 4.3 | "Credit Controller propose karta hai, Rosa (Finance Manager) manzoor karti hai, aur Amira (Owner) ko usi din batana hai kyunke limit 10,000 se upar hai (policy 4.3)." |

*31 December 2026 and 1 January 2027: the words in quotes in the last column are the learner's, sent as answers to Claude's questions in the chat.*
