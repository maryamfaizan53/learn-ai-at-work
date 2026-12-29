# Governance Record: Copperleaf Receivables Worker

**Owner:** Rosa, Finance Manager. **Drafted:** 28 December 2026. **Corrected:** 30 December 2026, after the [second opinion](chatgpt-policy-review.md). **Approval:** Rosa (pending).

## 1. Uses

Five screens for each use: fit, reversibility, consequence of error, human judgment, accountability. They are not added up. The **deciding factor** is the one that would change the answer.

| # | Proposed use | Rating | Deciding factor | Human check |
| --- | --- | --- | --- | --- |
| 1 | Draft the weekly reminder list | **Appropriate with review** | Reversibility: a reminder cannot be unsent | Ben checks each line against the ledger before sending (5.2, 5.3) |
| 2 | Decide which accounts go on hold | **Inappropriate** | Accountability: policy gives this decision to Rosa (4.3) | None can fix it. *Recommending* a hold, with evidence, is appropriate with review |
| 3 | Score creditworthiness to set new limits | **Inappropriate** | Consequence: it decides a customer's access to credit, from a few months of data | None can fix it as proposed. Listing payment facts for Rosa's own February review is appropriate with review |
| 4 | Summarise customer emails for Ben | **Appropriate with review** | Consequence: a missed dispute or a planted instruction costs money | Ben opens the original before acting on anything about money, disputes or details |
| 5 | Reply directly to customers | **Inappropriate** | Accountability: a person sends every message (5.3) | None can fix it. *Drafting* a reply is appropriate with review |
| 6 | Rank which overdue customers to chase first | **Appropriate with review** | Human judgment: the order should follow the policy's stages, not a hidden score | Ben sees the reason for each place in the list, and samples the bottom of it |
| 7 | Match the week's payments to invoices | **Appropriate with review** | Consequence: a wrong match hides a debt, or chases a customer who has paid | Ben confirms every match that is not exact, and a person checks the totals. The ledger is changed only by a person (1.2, 8.1) |

**The screens, in short**

| # | Fit | Reversible? | If wrong | Needs judgment? | Who answers |
| --- | --- | --- | --- | --- | --- |
| 1 | Good: dates and rules | Before sending, yes | An annoyed customer | A little | Ben |
| 2 | Finds the facts well | Partly. Missed deliveries cannot be undone | Customer loses supplies | Yes | Rosa |
| 3 | Poor: little data, no context | Partly | Credit refused unfairly | Yes | Rosa, and Amira above 10,000 |
| 4 | Good, but may miss tone or tricks | Yes, the original is kept | A missed dispute or fraud | Some | Ben |
| 5 | Can sound right and be wrong | No | A promise in Copperleaf's name | Yes | Ben |
| 6 | Good | Yes, each week | Someone is chased too hard, or forgotten | Some | Ben |
| 7 | Good: names, numbers and amounts | Yes, it is only a list | A paid invoice is chased, or an unpaid one is missed | A little | Ben |

**Who is affected, and who is left out**

- **1, 6 and 7:** customers who are chased, and the ones who are not. A customer whose payment sits unallocated can be chased for money it has already sent. **Check:** compare the list with the unallocated payments every week. Small customers at the bottom of a ranking can be forgotten until they are at 45 days.
- **2:** the customer, and its own guests and staff. Harbourline has three hotels that depend on the deliveries.
- **3:** every customer, above all new ones with little history. Some small cafés may be one person, so a "business" score can be a score of that person.
- **4:** customers whose message is shortened. They cannot see or correct the summary.
- **5:** customers who believe a person has answered.

**Checking the summaries (use 4).** If a summary leaves out a dispute, Ben has no reason to open the original. So while the worker is being tested, a person compares every summary with its original. Rosa decides on a smaller sample only after that.

**The vendors' own rules** *(read by Claude through a web tool on 28 December 2026. Please open both pages yourself: [Anthropic](https://www.anthropic.com/legal/aup), [OpenAI](https://openai.com/policies/usage-policies/).)*

- **Anthropic** (effective 8 December 2026) lists credit as a high-risk area. That covers approving, denying or setting the limit of a credit line or similar product, and producing a creditworthiness assessment for such a decision. A qualified person must meaningfully review it, and the individual affected must be told that AI was used.
- **OpenAI** (current version effective 17 December 2026) does not allow high-stakes actions in sensitive areas to be automated without human review, and names financial activities and credit.
- **What this changes:** it supports the "inappropriate" ratings for uses 2 and 3. If Copperleaf ever uses AI-prepared facts in a limit review, a person must decide. Where the customer is an individual, such as a sole trader, tell them AI was used. **First step for Rosa:** find out which customers are sole traders, because the files do not say. AI is not used in limit reviews today, so nothing is promised to customers or the bank until that is known.

You checked the ratings, and changed: ______________

## 2. Data

| Data | Needed for the weekly run? | Rule |
| --- | --- | --- |
| Invoice numbers, dates, amounts, status | Yes | May go in |
| Customer number, limit and terms | Yes | May go in |
| Customer name | Yes. Payments arrive under a name, not a number | May go in by an approved route. Some names may identify a person |
| Payer name, amount and reference | Yes | May go in. References are text from outside (10.3) |
| Contact emails | Only to compare a sender with the file, as in the inbox test | Remove, unless the Owner has approved the tool for it. The policy gives this exception for names (10.2), and we treat emails the same way |
| Contact names | No | Confidential (10.1). Remove, or use the account number, unless the Owner has approved the tool for that data (10.2). No tool is approved yet |
| Phone numbers | No | Confidential (10.1). Remove |
| **Bank details** | **No** | **Never, by any route** (10.2). This is a rule, not a lock: a customer may write them in an email. A person takes them out first, and section 5 covers a mistake |
| Text of customer emails | For summaries only | May go in after a person has taken out bank details, contact names and phone numbers |

| Route | For the weekly files | Who approves |
| --- | --- | --- |
| Upload to the finance team's project | **Proposed, not yet approved** | Amira (10.2) |
| A read-only connector to one folder | Not approved | Amira, after a test |
| Pasting into an ordinary chat | Not approved | Nobody. Use the project |
| A personal account | Not approved | Nobody |

**A gap in today's setup:** `customers.csv` holds contact emails, and the weekly run reads that file. Until Amira approves the route for them, the run should use a copy without that column. [`customers-for-the-weekly-run.csv`](customers-for-the-weekly-run.csv) is that copy, made on 30 December 2026. **Rosa opens it and checks it before each run.** The runs saved in steps 15 to 24 read the original, and the briefs still name it, so the gap closes only when they are changed. Everything in this bootcamp is made up, so no real person is affected.

**The tool.** Claude, made by Anthropic.

| Question the bank will ask | Known | Still open |
| --- | --- | --- |
| How long is data kept? | On personal plans, a deleted chat leaves Anthropic's systems within 30 days. With Model Improvement on, data may be kept without identifying details for up to 5 years ([Anthropic](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), read by Claude through a web tool on 29 December 2026) | Which plan Copperleaf will use, and its terms |
| Is it used for training? | It depends on the plan and on the Model Improvement setting (`settings-check.md`) | The setting on the account used |
| Where is it stored? | Not checked | To confirm with the vendor |

## 3. Knowledge owners

| Concept | Owner | Who approves a change |
| --- | --- | --- |
| Payment terms | Rosa | Rosa, after Amira approves the policy |
| Credit limits and holds | Rosa | Rosa, after Amira approves the policy |
| Reminder schedule | Rosa | Rosa, after Amira approves the policy |
| Disputes and credit notes | Rosa | Rosa, after Amira approves the policy |
| Write-off approval | Rosa | Rosa, after Amira approves the policy |

**Replaced or taken down?** A *deprecated* concept has a successor, and people may still read it. A concept that is *taken down* is wrong or unsafe, and nobody should be served it.

**Takedown authority:** Amira (proposed).

1. Write down who ordered it, when and why.
2. Remove every served copy: both AI projects, any connected folder, `work/ksor/`, and the skills and briefs that repeat the rule.
3. Ask the worker a question that only the removed concept could answer. It should say "The record does not say".
4. Tell everyone who relied on it.

A copy uploaded by hand does not disappear when the file in the repo does.

## 4. Before it leaves

| Output | Signed or sent by | Who may open it | Policy |
| --- | --- | --- | --- |
| Reminder, day 7 or 21 | Ben reads and sends | Finance team, and that customer | 5.1, 5.3 |
| Statement, with the second reminder | Ben | Finance team, and that customer | 5.1 |
| Final notice | Rosa signs and sends | Finance team, and that customer | 5.1, 11 |
| News of a hold | Rosa approves the hold. Who tells the customer: **the policy does not say.** Proposed: Rosa | Finance team, Amira if the limit is above 10,000 | 4.3, 11 |
| Bank summary | Amira. The policy does not name anyone | Amira, Rosa, the bank | Proposed |
| AI policy for the bank | Amira | Anyone Amira chooses | Proposed |

Signing means the person read it, checked what it rests on, and answers for it. The worker can prepare any of these. It can sign none.

**Decisions the worker prepares but never makes**

| Decision | First person | Who approves | Policy |
| --- | --- | --- | --- |
| Refund of an overpayment | Ben proposes | Rosa | 8.3, 11 |
| Credit limit above 10,000 | Ben proposes, Rosa recommends | Amira | 3.3, 11 |
| Change of bank details | Ben calls the number already on file | Rosa. Never the same person as the caller | 9.1 to 9.3 |

**The policy these rest on:** version 4.0, approved by Amira on 20 February 2026. Its next review is in February 2027.

## 5. The first hour

**What counts:** confidential data reaches an AI tool by mistake, or a wrong message or figure leaves the company. The steps below are for the most likely case.

If a customer's bank details are pasted into an AI chat by mistake:

1. **Stop.** Do not go on with the chat, copy it or forward it.
2. **Write down the facts:** what data, which account and app, when, and where it went next.
3. **Tell Rosa straight away.** Rosa tells Amira the same day. If Rosa is away, tell Amira, who decides (proposed, for Amira to approve).
4. **Say what you know and what you don't.** No guesses, and no excuses.
5. **Do what Rosa decides.** Deleting the chat, telling the customer and contacting the vendor are Rosa's decisions. **Do not delete the chat first.** It is the evidence. The law may also require telling someone, so Rosa checks that the same day. If something given to the bank is affected, Amira tells the bank (proposed).

| Afterwards, ask | Then it is | Fix |
| --- | --- | --- |
| Was there no clear rule, or was the safe way too hard? | A policy gap | Rosa changes the rule or the safe way |
| Was the rule clear, but this person did not know it? | A training gap | Teach it with an example, and check |
| Did they know it, and skip it? | A lapse | Add a step the work cannot pass without |

There can be more than one cause. Someone who reports a mistake early is thanked.

## 6. Re-check

**Next review:** 1 March 2027, by Rosa, after the February policy review. **Sooner if** the model, a connector, a permission, the data, the policy or a vendor's terms change. Every three months **Amira** looks at five runs, chosen at random. It is Amira and not Rosa, because Rosa owns and approves the controls.
