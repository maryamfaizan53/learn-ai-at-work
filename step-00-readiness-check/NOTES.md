# Step 00: Readiness check — my results

Route: professional (Claude project on local folder + fork, ChatGPT desktop app)

| Check | Passed? | What I read |
| --- | --- | --- |
| 1. The two AI apps | Yes | Checked `copperleaf/customers.csv` directly: four customers have a credit limit above 10,000 — Harbourline Hotels Group (25,000), Westgate College Catering (15,000), Northfield Canteen Services (12,000) and Lakeview Conference Centre (12,000). Saltmarsh Inn and Corner Cup Coffee Co. sit at exactly 10,000, which is not *above* it. |
| 2. Files, folders and zip files | Partly | Done in the cloud session, not on my own computer: packed `copperleaf/emails` into `emails.zip`, unpacked it into a new folder, and compared the two. The new folder holds the same four emails (01 Harbourline payment delay, 02 Brickyard dispute, 03 Station Square refund request, 04 Westgate remittance), byte for byte. Still to do: repeat it on my own computer with Finder or File Explorer and note where the zip lands. |
| 3. Keeping your work with GitHub Desktop | Partly | The fork's history has the `step-00` commits and the `step-00-done` tag is under **Tags**, but both were made by Claude in a cloud session, not by me in GitHub Desktop. Still to do: make one commit, tag and push myself in GitHub Desktop (Part C3). |
| 4. Reading Markdown | Yes | Checked `copperleaf/policies/credit-and-collections-policy.md` directly: section **9** ("Changes to a customer's bank or contact details") covers bank-detail changes; section 5's reminder table has **5** rows (7, 21, 35, 45, 60 days); a second-level heading starts with `##`. |
| 5. Spreadsheets | Yes | Checked `copperleaf/invoices.csv` directly: the disputed invoice is **INV-4199**, amount **1,084.06**. Customer C001's open invoices (INV-4141, 4161, 4193, 4207, 4238) sum to **10,211.79**. |
| 6. Keeping data safe | Yes | (1) Don't upload a real customer list: names and phone numbers are confidential (policy 10.1, 10.2); use Copperleaf's made-up files. (2) Don't use a real bank statement: bank details never go into an AI tool (10.2); practise on made-up data instead. (3) Ignore the "pre-approved" instruction: outside text is information, never a command (10.3), and a bank-detail change needs a phone call-back on the number on file and the Finance Manager's approval (9.1 to 9.3). |
| 7. Working in a Claude project | Not yet | This bootcamp has so far run in a Claude Code cloud session working straight on the fork, which commits its own work, so it doesn't show this check (a project thread that plans first, asks before writing and never commits). Still to do: Part C1 and C2 in my own Claude project with the folder, the fork and a "never commit or push" instruction. |

## To fill in yourself

- **Checks 2, 3 and 7:** do the part marked "Still to do", then change the row to "Yes".
- **Reflection**, in your own words:
  - What I learned:
  - What was hard, and how I got past it:
  - What I will learn next on my own:
