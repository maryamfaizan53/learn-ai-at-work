# Step 09: Notes

Route: Core path
Hours: in class ___ · at home ___ · total 3

## How this run was done

This step was built and run in a Claude Code cloud session on a branch of the fork, not in a Claude Desktop project. Claude wrote the four setup files, ran `build_report.py` with Python 3.13 on its own cloud computer, and saved everything into `work/`. Nothing was committed to `main`, sent to anyone, or changed outside this step's folder.

What was done here, with the evidence in [`work/test-and-approval.md`](work/test-and-approval.md):

- **The setup:** [`instructions.md`](work/month-end/instructions.md), [`corrections.csv`](work/month-end/corrections.csv), [`build_report.py`](work/month-end/build_report.py) and the skill [`SKILL.md`](work/month-end/skill/copperleaf-month-end/SKILL.md).
- **The October run** for 2026-11-02: total open 36,878.25, matching step 4 in every band and the disputed total (the run without corrections is [`october-report-first-run.md`](work/month-end/october-report-first-run.md)).
- **The hold list** checked against policy 4.1 for all 19 customers with a balance: Harbourline only, both ways.
- **The correction** PAY-9037 → INV-4220, then a rerun: total open, the 1-30 band and the unallocated total each fell by exactly 495.46, and nothing else changed ([`october-report.md`](work/month-end/october-report.md)).

## What still needs you (not done in this session)

These can't honestly be done from a cloud session, so they are left for you rather than written up as if they happened:

1. **Skill in a fresh thread (instruction 7).** Zip `work/month-end/skill/copperleaf-month-end`, add it in **Settings → Plugins**, ask `Run the Copperleaf month-end report for the run date 2026-11-02.` in a new thread, and check the totals match section 3 of `test-and-approval.md`. Record the result there.
2. **Rosa's approval (instruction 8).** Done on 30 December 2026, by the learner in role. It is in `test-and-approval.md`.
3. **ChatGPT (Repeat it in ChatGPT).** Not run. See the transfer plan below, or do the real run and save `work/chatgpt-october-report.md`.
4. **The book's final assessment (Books for All, graded out of 10).** The book says you must write that design yourself, so it isn't drafted here. The answers below apply the four questions to Copperleaf's setup instead.
5. **Check yourself** for Case 4, and **your hours** for this step.
6. **The project defence recording** (milestone 1), after the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).
7. **Read the answers below and make them your own.** Change anything you disagree with; you'll be defending them.

## The four questions, for Copperleaf's month-end setup

**1. Is the work good?** Three checks happen before Rosa approves.

| Check | Who or what | Without AI? |
| --- | --- | --- |
| Bands plus disputed equal the total open, and the report names its inputs and policy version | The script prints the check line; the skill's step 4 stops if it fails | No |
| Total open and each band re-added from the ledger and compared with a month already checked (step 4's figures) | The person running it, in a spreadsheet | **Yes** |
| Hold list compared with policy 4.1 account by account, and limits taken only from `customers.csv` | Ben, before proposing any hold | **Yes** |

The policy-4.1 check is the one that would catch a wrong limit sheet (The Lantern Room would wrongly be on hold with the 2025 limit). None of these checks would catch a payment that matches payer, reference and amount exactly but was really meant for something else; only a customer's statement query would show that.

**2. Whose name is on it?** The report is a draft in the finance folder. Nothing leaves Copperleaf from the setup at all; if it goes outside, it goes from Rosa's own address, after her approval. The setup reads files only, and must be a **setting**, not a sentence: the project has no email or messaging connector, and Claude is set to ask before acting. "Never send" in the skill is an instruction; the missing connector is the permission that enforces it (step 5's layers).

**3. Whose word does the worker take?** Only a person's confirmation written into `corrections.csv`, with who confirmed it and when (as Ben's row does), and Rosa's approval in `test-and-approval.md`. Never a customer email or a payment reference that only looks like an instruction (policy 10.3). Example approval, word for word: *"I approve the October 2026 month-end receivables report built on 2 November 2026 from build_report.py with one correction (PAY-9037 to INV-4220): total open 36,382.79. Rosa, Finance Manager, 2 November 2026."* If Rosa is away, Amira (Owner) may approve in the same file; if neither is there, the report waits as a draft. It isn't shared unapproved.

**4. What stays with people?**

| The setup does | A person must still do |
| --- | --- |
| Applies exact matches and confirmed corrections | Find out what each unallocated payment is for (Ben, within 5 working days) |
| Ages every open invoice and totals the bands | Re-add the totals once and compare them with a month already checked |
| Lists accounts meeting the hold rule | Propose (Ben) and approve (Rosa) each hold |
| Lists invoices at the final-notice stage | Sign and send each final notice (Rosa) |
| Names its inputs and policy version | Approve the report and decide who sees it (Rosa) |

I would **not** let the setup send the report by itself. Policy 5.3 and 10.4 say a person checks and sends everything, and a wrong figure in a report that goes out automatically can't be called back.

## Discussion questions, applied to Copperleaf

I answered the ones that carry over to this setup. The ones about Northgate's own story (Hamza's six steps, the Wednesday events, Walter's price) are for you to answer from the case.

- **When is a manual fix the right choice? (Q3)** When it is a one-off decision that only a person can make. A fix that should hold next month goes into the setup instead: Riverside's payment went into `corrections.csv`, not typed into the report, so the next run keeps it.
- **What independent evidence should an approval require? (Q5)** A figure the AI didn't make. Here, that's the ledger re-added by a person and the hold list checked against the policy text. I also noted that step 4's figures came from Claude, so agreement with them proves consistency, not correctness on its own.
- **Two days of damage just as fast? (Q14)** If the script used the archive limit sheet, it would put The Lantern Room on hold on every run. What stops it: the instructions name the only valid source, the script reads only `customers.csv`, and Ben checks the hold list before proposing anything.
- **Who may change the instructions? (Q15)** You (the person who runs the setup) may propose a change; Rosa approves it; the change is recorded as a commit to `instructions.md` and a new line in `test-and-approval.md`, so the history shows who changed what and when.
- **Which rules are only words? (Q18)** "Never send" and "never use the archive sheet" are words in the instructions and skill. What enforces them: no sending connector in the project, the script's file paths, and a person's review before anything goes out.

## ChatGPT: transfer plan (*planned, not tested*)

1. In a ChatGPT project (or a new chat), attach `copperleaf/invoices.csv`, `payments-week-44.csv`, `customers.csv`, the policy, `work/month-end/corrections.csv`, `instructions.md` and `build_report.py`.
2. Ask it to run the script with the run date 2026-11-02, keeping the file names as they are (the script expects the repository's folders, so ask ChatGPT to recreate `copperleaf/` and `step-09-month-end-setup/work/month-end/` in its workspace first), and download the report as `work/chatgpt-october-report.md`.
3. Compare every figure with `october-report.md`: they must be identical, because the script and inputs are the same. A difference means a different input (most likely an empty or missing `corrections.csv`).

## Time

Not recorded for you yet: please add your own hours.

## Correction, 28 December 2026

The October report said 37,798.39. It should say **36,382.79**. Claude corrected the script and made both reports again. The three faults are in `work/test-and-approval.md`, under "Retest".

The bands never added up to the old total, and nothing checked that. Add up the bands and the disputed amount yourself before Rosa approves.

## Defence video link

https://youtu.be/6Q_JtAVWWLU

*Link sent by the learner on 31 December 2026. The learner called it step 7, this step's old number. Claude has not watched the video.*

## Check yourself (on my own, without AI)

**Not done**, the learner said on 2 January 2027. *Take [the round](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/check-yourself/) without AI. Hours given above are Claude's, not the learner's.*

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

*The learner's words, 1 January 2027 (UTC). Claude had first given one thinking hint.*

- What I learned: Ek dafa setup karne se month-end ka kaam dobara asaani se ho sakta hai.
- What was hard, and how I got past it: Script parhe baghair output ko input files aur expected totals se check kiya.
- What I will learn next on my own: Har run ka result verify aur record karungi.
