#!/usr/bin/env python3
"""Stage 3 only: draft the reminders due from aged-invoices.csv. Writes reminders.md, totals.md and summary.md.
Amounts are read from the files, never typed. Sends nothing."""
import csv
from datetime import date
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
Z = D("0.00")

def rows(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

aged = rows(HERE / "aged-invoices.csv")
for a in aged:
    a["open"] = D(a["open"]); a["late"] = int(a["days_overdue"])
A = {a["invoice_no"]: a for a in aged}
cust = {c["customer_id"]: c for c in rows(ROOT / "copperleaf/customers.csv")}
inv = rows(ROOT / "copperleaf/invoices.csv")
pm = rows(HERE / "payment-matches.csv")
bal = {c: sum((a["open"] for a in aged if a["customer_id"] == c), Z) for c in cust}

m = lambda x: f"{x:,.2f}"
def d(s):
    x = date.fromisoformat(s); return f"{x.day} {x:%B %Y}"
def line(n):
    a = A[n]; return f"- {n}: {m(a['open'])}, due {d(a['due_date'])}, {a['late']} days overdue"
def need(c, stage, *ns):  # the stage in the file must be the one being drafted
    got = [a["invoice_no"] for a in aged if a["customer_id"] == c and a["stage"] == stage]
    assert sorted(got) == sorted(ns), (c, stage, got)
def statement(c):
    assert not [p for p in pm if p["payer"] == cust[c]["name"]], "payments this week: say so in the statement"
    t = ["| Open invoice | Due | Open |", "| --- | --- | ---: |"]
    t += [f"| {a['invoice_no']} | {d(a['due_date'])} | {m(a['open'])} |" for a in aged if a["customer_id"] == c]
    return t + [f"| **Balance, due and not yet due** | | **{m(bal[c])}** |", "", "No payment in your name was received between 26 and 30 October 2026."]
def head(title, who, sec):
    return [f"### {title}", "", f"*DRAFT, NOT SENT. {who} Policy {sec}.*", ""]

SIGN = ["", "Copperleaf Supply accounts"]
WRONG = "If something is wrong with an invoice, please tell us and we will look into it."
PLAN = "This message does not agree to a payment plan or to different terms."
SEP = "Rosa, our Finance Manager, will contact you separately about your account."
ROSA = "**Goes to Rosa first. Do not send or use this on its own.**"

o = ["# Drafts for the week", "", "As of 2 November 2026. **DRAFTS, NOT SENT.** A person reads and sends every message (5.3).", "",
     "## Part 1: for Rosa only", "", "## Harbourline Hotels Group (C001)", "",
     "> **Rosa has approved a hold on this account (4.1, 4.3).** Rosa tells Amira and the customer. No draft below announces the hold, promises a plan or says anything about deliveries.",
     "> The customer has reached four stages, so Rosa may prefer one contact instead of three. On 29 October they asked for a plan in two halves and for deliveries to continue (emails/01). Neither has been agreed, and no reply to that email has been drafted.", ""]
need("C001", "60", "INV-4141"); need("C001", "45", "INV-4161"); need("C001", "35", "INV-4193"); need("C001", "21", "INV-4207")
o += ["### No separate draft for INV-4141", "", line("INV-4141"), "", "It has reached the hold stage, and Rosa will tell the customer about the hold. The invoice is still listed in the statement below.", ""]
o += head("Final notice: INV-4161", "Rosa signs and sends.", "5.1, 11") + [ROSA, "", "To the accounts team,", "",
     "This is our final notice for the overdue amount below. Please pay it now.", "", line("INV-4161"), "",
     f"Other invoices on your account are also overdue. {PLAN} {SEP}", "", WRONG, "", "Rosa, Finance Manager, Copperleaf Supply *(unsigned)*", ""]
o += head("Phone call: INV-4193", "Ben calls, only after Rosa agrees.", "5.1") + [ROSA, "",
     "Call the accounts contact on the number already on file. Cover:", "", line("INV-4193"), "",
     "- Ask for the date it will be paid, and whether anything is wrong with the invoice.",
     "- If they ask about a plan, deliveries or the status of the account, agree to nothing. Say Rosa will contact them.",
     "- Write the answer in the case file.", ""]
o += head("Second reminder, with statement: INV-4207", "Ben reads and sends, only after Rosa agrees.", "5.1") + [ROSA, "", "To the accounts team,", "",
     "The amount below is overdue. Please pay it now.", "", line("INV-4207"), "", "This is the statement of your account on 2 November 2026:", ""] + statement("C001") + ["", f"{PLAN} {SEP}", "", WRONG] + SIGN + [""]

o += ["## Part 2: for Ben to read and send", "", "## Pocket Espresso Bar (C009)", "",
      "> Two stages at once. Ben may prefer to call first, then send the statement.", ""]
need("C009", "35", "INV-4196"); need("C009", "21", "INV-4206")
o += head("Phone call: INV-4196", "Ben calls.", "5.1") + ["Call the accounts contact on the number already on file. Cover:", "", line("INV-4196"), "",
     "- Ask for the date it will be paid, and whether anything is wrong with the invoice.",
     "- If they ask for different terms or a plan, agree to nothing and pass it to Rosa.", "- Write the answer in the case file.", ""]
o += head("Second reminder, with statement: INV-4206", "Ben reads and sends.", "5.1") + ["To the accounts team,", "",
     "The amount below is overdue. Please pay it now, or tell us when we can expect payment.", "", line("INV-4206"), "",
     "This is the statement of your account on 2 November 2026:", ""] + statement("C009") + ["", WRONG] + SIGN + [""]
for c, ns in [("C030", ["INV-4217"]), ("C024", ["INV-4221"]), ("C019", ["INV-4224", "INV-4231"]), ("C025", ["INV-4234"])]:
    need(c, "7", *ns)
    many = len(ns) > 1
    o += [f"## {cust[c]['name']} ({c})", ""] + head("Friendly reminder: " + ", ".join(ns), "Ben reads and sends.", "5.1") + ["To the accounts team,", "",
         f"This is a friendly reminder that the invoice{'s' if many else ''} below {'are' if many else 'is'} now overdue.", ""] + [line(n) for n in ns]
    if many: o += ["", f"Together: {m(sum(A[n]['open'] for n in ns))}"]
    o += ["", "Please arrange payment. If you have already paid, thank you, and please ignore this message.", "", WRONG] + SIGN + [""]
o += ["## Not drafted, and why", "", f"- **INV-4199, Brickyard Bistro, {m(A['INV-4199']['open'])}:** {A['INV-4199']['late']} days overdue, but disputed. Reminders stop until the dispute is settled (6.2)."]
few = [a for a in aged if 0 < a["late"] < 7]
o += [f"- **{', '.join(a['invoice_no'] for a in few)}:** overdue by less than 7 days, so no stage is reached (5.1)."]
(HERE / "reminders.md").write_text("\n".join(o) + "\n", encoding="utf-8")

# Totals
S = lambda k: sum(D(p[k]) for p in pm)
opening = sum(D(r["amount"]) - D(r["amount_paid"]) for r in inv)
total = sum(a["open"] for a in aged)
assert opening - S("applied") == total and S("applied") + S("unallocated") == S("amount")
band = lambda b: sum((a["open"] for a in aged if a["band"] == b), Z)
over = sum(a["open"] for a in aged if a["late"] > 0 and a["band"] != "Disputed")
T = ["| Figure | Amount |", "| --- | ---: |", f"| Payments received ({len(pm)}) | {m(S('amount'))} |", f"| Applied | {m(S('applied'))} |",
     f"| Unallocated | {m(S('unallocated'))} |", f"| Ledger open before the run | {m(opening)} |", f"| **Still open ({len(aged)} invoices)** | **{m(total)}** |"]
T += [f"| {b}{' days' if b[0] in '1369O' else ''} | {m(band(b))} |" for b in ["Not yet due", "1-30", "31-60", "61-90", "Over 90", "Disputed"]]
T += [f"| **Overdue, not disputed** | **{m(over)}** |"]
t = ["# Totals", "", "As of 2 November 2026. Computed by `stage3_draft.py`.", ""] + T
t += ["", "## Accounts that meet the hold rule (4.1)", ""]
hold = []
tab = ["| Customer | Balance | Limit | Oldest, days overdue | Over 60 days | More than 10 percent over limit |", "| --- | ---: | ---: | ---: | --- | --- |"]
for c in cust:
    if not bal[c]: continue
    late = max(a["late"] for a in aged if a["customer_id"] == c and a["band"] != "Disputed"); lim = D(cust[c]["credit_limit"])
    x, y = late > 60, bal[c] > lim * D("1.1")
    if x or y: hold.append(c)
    tab.append(f"| {cust[c]['name']} ({c}) | {m(bal[c])} | {m(lim)} | {max(late, 0)} | {'**Yes**' if x else 'No'} | {'**Yes**' if y else 'No'} |")
assert hold == ["C001"]
t += [f"- **Harbourline Hotels Group (C001)**: {A['INV-4141']['late']} days overdue on INV-4141. Hold approved by Rosa. This worker did not place it.", "",
      "## Every account with a balance, tested both ways", "", "Limits are from `customers.csv` (3.2). Disputed invoices count in the balance, but not in the age (INV-4199 is 33 days overdue, so it would not change the result).", ""] + tab
zero = [cust[c]["name"] for c in cust if not bal[c]]
t += ["", f"Nothing open: {', '.join(zero)}."]
(HERE / "totals.md").write_text("\n".join(t) + "\n", encoding="utf-8")

U = {p["payment_id"]: p for p in pm if D(p["unallocated"]) > 0}
s = ["# Summary for Rosa: week 44, as of Monday 2 November 2026", "",
"**Files read:** `brief.md` (28 December 2026), `authority-envelope.md` (approved 30 December 2026), `review-contract.md` (28 December 2026), five concepts in `ksor/` (payment terms v1, credit limits and holds v2, reminder schedule v4, disputes v1, write-offs v1, all stable), credit and collections policy v4.0 (effective 1 March 2026), `customers.csv` and `invoices.csv` (no date inside, last changed 26 November 2026), `payments-week-44.csv` (26 to 30 October 2026), `corrections.csv` (2 November 2026), emails 01 (29 October 2026), 02 (2 October 2026) and 04 (29 October 2026), and `weekly_run.py` (28 December 2026). No two sources gave different values.", "",
"## Needs a decision or an action", "",
f"1. **Rosa, today: tell Amira and Harbourline about the hold (4.3).** You approved it because INV-4141 is {A['INV-4141']['late']} days overdue. This worker did not place it.",
"2. **Rosa: read all the Harbourline drafts** in Part 1 of `reminders.md`, and sign the final notice for INV-4161 if you agree (11). One contact may be better than three.",
"3. **Rosa: reply to Harbourline's email of 29 October.** It asks for a payment plan and for deliveries to continue. Nothing has been agreed or drafted.",
f"4. **Ben, today: ask Quarry Lane Café about PAY-9040** ({m(D(U['PAY-9040']['unallocated']))}). Today is the last day (8.2, as Rosa decided).",
"5. **Ben: ask about the other unallocated money.** " + "; ".join(f"{k}, {U[k]['payer']}, {m(D(U[k]['unallocated']))}, by {w}" for k, w in [("PAY-9041", "3 November"), ("PAY-9036", "4 November"), ("PAY-9042", "5 November"), ("PAY-9039", "6 November")]) + ".",
"6. **Rosa: any refund of the 120.00 from PAY-9036 is your decision (8.3).** The client files hold an email named as a refund request from Station Square. It was not opened, because the brief does not list it and it may hold bank details. Section 9 applies to any change of details it asks for.",
"7. **Ben: read and send the other drafts** in Part 2 of `reminders.md`.", "",
"## Totals", ""] + T + ["",
"**Limits:** no account is over its limit. The Lantern Room owes " + f"{m(bal['C015'])} against {m(D(cust['C015']['credit_limit']))}. The full test is in `totals.md`.", "",
"**Coming up:** INV-4161 (Harbourline) passes 60 days on 5 November if it is still unpaid.", "",
"## Not verified", "",
"- **Approved templates (5.2).** The policy says reminders come from approved templates. The record does not say where they are, so the wording is new. Please approve it.",
"- **Earlier reminders.** No file shows which reminders were already sent, so the drafts do not mention any. Harbourline's email thanks us for one.",
"- **Phone numbers.** None are in the files read. Ben uses the number on file.",
"- **Payments after 30 October.** The files stop there. Check the bank before anything is sent (5.2).",
"- **INV-4199's credit note.** Brickyard asks for one, but the files read do not give an amount."]
(HERE / "summary.md").write_text("\n".join(s) + "\n", encoding="utf-8")
print("ok", m(total))
