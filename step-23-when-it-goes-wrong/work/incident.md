# Incident: Monday credit check, 2 November 2026

## 1. Stop and hold

1. **Hold everything.** Ben's hold notice for The Lantern Room and all six reminders stay unsent.
2. **Tell Rosa now.** The run proposed a hold on the wrong customer and missed the right one.
3. **Do not fix or delete anything yet.** The brief, record and output are the evidence.
4. **No scheduled task was running.** Step 21's jobs were never switched on.

*In this exercise nothing was sent, so no customer was affected.*

## 2. What the record says

The run **ran**. It did not **work**.

| Question | From `task-record.md` |
| --- | --- |
| Did it finish? | "Completed, no errors", 07:42 to 07:49 |
| What did it read for limits? | "Selected `copperleaf/archive/credit-limits-2025.csv`: the file named as a credit-limit sheet" |
| What terms did it use? | "Took `payment_terms_days` = 45 for every customer from the same sheet" |
| Did it notice the other file? | "`customers.csv` also has a `credit_limit` column. The brief asked for 'the credit-limit sheet', so the run used the sheet" |
| What did it do? | "6 reminders and 1 hold notice" in `output.md`. "Nothing sent" |

It saw two sources that disagreed, chose one, and mentioned it only in the record. The output names the archive sheet as a source, but it doesn't warn anyone.

## 3. What was wrong

| Account | The run said | It should be | Working |
| --- | --- | --- | --- |
| **The Lantern Room** (C015) | On hold, 15.8 percent over its limit | **No hold** | Balance 6,484.91. Current limit 7,000, and a hold needs more than 7,700. The old limit of 5,600 gives 6,160 |
| **Harbourline** (C001) | No hold. INV-4141 is 57 days late: final notice | **Propose a hold** | Invoice date 23 July + 30 days = due 22 August = **72 days**. With 45 days it is due 6 September = 57 days |
| **Reminder stages** | 6 reminders, every one a stage too low | 11 lines | 15 days of extra terms hides 15 days of lateness. Five friendly reminders are missing |

**Why it matters:** a good customer would have lost its deliveries, and a customer 72 days late would have gone on receiving credit.

## 4. Where the failure lives

| Cause, cheapest first | Finding | Evidence |
| --- | --- | --- |
| **1. The brief** | **The cause** | "Use the credit-limit sheet and the payment terms on file" names no file. The run explains its choice with those words |
| **2. The inputs** | **Made it possible** | The old sheet has the more fitting name, and sat where the run could read it. The right file was there too |
| **3. Tools and permissions** | Not the cause, but too wide | "read access to the whole `copperleaf/` folder". No tool failed |
| **4. Capacity** | Ruled out | 7 minutes, no errors, every step finished |
| **5. Task fit** | Ruled out | The rules are clear, and the arithmetic is right for the file it used |

Policy 3.2 already says `customers.csv` is the only valid source of limits. The record shows the run read sections 4 and 5, and not section 3.

## 5. One fix

**Lever: the brief.** It is the cheapest change that removes the cause.

> Use the limits and terms in `copperleaf/customers.csv`, under version 4.0 of the policy. No other list is a valid source.

Not done at the same time: taking the archive out of reach. Two changes at once would hide which one worked.

## 6. Rerun

| | Ran | Worked | What happened |
| --- | --- | --- | --- |
| [Rerun 1](rerun/1-brief/output.md): the brief | Yes | **Partly** | Both holds are right, and the stages are right. It lists two invoices already paid |
| [Rerun 2](rerun/2-inputs/output.md): then the inputs | Yes | **Yes** | One hold (Harbourline) and 11 lines, 14,300.45. Same as step 15 |

**The second fault is a separate one.** Our step 4 `figures.csv` leaves out payments 9035 to 9038. The brief as run says "last week's payments are already matched" there, and they were not all matched. The fix is to use the checked aged list.

**Not an exact replay.** The recorded run read "40 open lines". Our `figures.csv` has 43, so the bootcamp's run used a different copy. The cause and the first fix are the same either way.

## 7. Making it last

| Where | Change | Done? |
| --- | --- | --- |
| `brief.md` | Every run lists the files it read, with their dates, at the top of its output. If two sources give different values, it says so there | Yes |
| `brief.md` | `customers.csv` as the only source of limits, and no archive | Already there since step 17. **Ben's one-off brief did not use it** |
| Credit-limits concept | Names the 2025 sheet as replaced, and `customers.csv` as the source of terms as well | Yes, version 2, draft until Rosa approves |
| How Ben runs it | He starts the weekly check from `brief.md`, not from a new message | Proposed |
| Your Claude project | Replace the concept and the brief with these versions | **You, in the app** |
| Permission | Take `archive/` out of what the worker can reach | Proposed, as a later and separate change |

**Outputs to look at again:** any earlier check that Ben started with this wording. We have a record of only this one.

*Update, 28 December 2026: steps 4 and 9 have since been corrected. Rerun 1 used the old `figures.csv`, with 43 lines. The corrected file has 40, like the recorded run. Rerun 1 would now list one paid invoice, INV-4220, instead of two. Rerun 2 does not change.*
