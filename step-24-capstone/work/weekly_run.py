#!/usr/bin/env python3
"""Copperleaf weekly receivables run. Does the arithmetic for work/brief.md.

Usage: python3 weekly_run.py OUTPUT_FOLDER [YYYY-MM-DD]
Writes payment-matches.csv, aged-invoices.csv, reminders.md and totals.md. Sends nothing.
"""
import csv
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(sys.argv[1]).resolve()
TODAY = date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else date(2026, 11, 2)
STAGES = [(61, "60"), (45, "45"), (35, "35"), (21, "21"), (7, "7")]  # hold needs MORE than 60 days (policy 4.1)
ACTION = {
    "60": ("Hold recommended", "4.1, 4.3, 5.1", "Ben proposes, Rosa approves"),
    "45": ("Final notice", "5.1, 11", "Rosa signs and sends"),
    "35": ("Phone call", "5.1", "Ben calls"),
    "21": ("Second reminder, with statement", "5.1", "Ben reads and sends"),
    "7": ("Friendly reminder", "5.1", "Ben reads and sends"),
}


# What customers have told us (information only, policy 10.3). Shown to the person who decides.
TOLD_US = {
    "C001": "On 29 October Harbourline wrote that it expects to pay everything by the end of November, or would like a plan in two halves, November and December (emails/01). That is their statement, not an agreed plan. Only a written plan can support lifting a hold (4.4).",
}


def rows(path):
    with open(ROOT / path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, header, data):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


def day(d):
    return f"{d.day} {d:%B %Y}"


customers = {r["customer_id"]: r for r in rows("copperleaf/customers.csv")}
invoices = {r["invoice_no"]: r for r in rows("copperleaf/invoices.csv")}
payments = rows("copperleaf/payments-week-44.csv")
confirmed = {r["payment_id"]: r["invoice_no"] for r in rows("step-07-month-end-setup/work/month-end/corrections.csv")}
name = lambda inv: customers[invoices[inv]["customer_id"]]["name"]
left = {n: Decimal(r["amount"]) - Decimal(r["amount_paid"]) for n, r in invoices.items()}
opening = sum(left.values())
ZERO = Decimal("0.00")

# Stage 1: match. Exact matches go first, so a repeat never takes an invoice from the payment that fits it.
matches = []
for p in payments:
    pid, amt = p["payment_id"], Decimal(p["amount"])
    refs = [confirmed[pid]] if pid in confirmed else re.findall(r"INV-\d+", p["reference"])
    known = [r for r in refs if r in invoices]
    result, reason, sec, applied = "needs a person", "", "8.1, 8.2", ZERO
    if not refs:
        reason = "The reference names no invoice" + ("" if p["payer_name"] in {c["name"] for c in customers.values()} else ", and the payer is not a customer")
    elif len(known) != len(refs):
        reason = f"{refs[0]} is not in the ledger"
    elif any(name(r) != p["payer_name"] for r in known):
        reason = "The payer is not the invoice's customer"
    elif invoices[known[0]]["status"] == "Paid":
        reason = f"{known[0]} was already paid before this week"
    elif left[known[0]] == 0:
        first = next(m[0] for m in matches if known[0] in m[3])
        reason = f"{known[0]} was cleared by {first} this week. Likely a duplicate"
    else:
        due = sum(left[r] for r in known)
        if amt == due:
            result, sec = "matched", "8.1"
            reason = "Confirmed by a person in corrections.csv" if pid in confirmed else (
                "Pays both invoices in full, as the remittance says" if len(known) > 1 else "Payer, invoice and amount agree")
            for r in known:
                left[r] = ZERO
            applied = amt
        elif len(known) == 1 and amt < due:
            result, reason, applied = "proposed", f"Part payment. {due - amt} stays open", amt
            left[known[0]] -= amt
        elif len(known) == 1:
            result, reason, applied, sec = "proposed", f"Overpayment. {amt - due} is unallocated", due, "8.1, 8.2, 8.3"
            left[known[0]] = ZERO
    matches.append([pid, p["payer_name"], amt, " ".join(refs), applied, amt - applied, result, reason, sec])
order = {"needs a person": 0, "proposed": 1, "matched": 2}
write("payment-matches.csv", ["payment_id", "payer", "amount", "invoice_no", "applied", "unallocated", "result", "reason", "policy_section"],
      sorted(matches, key=lambda m: (order[m[6]], m[0])))

# Stage 2: age what is still open.
aged = []
for n, r in invoices.items():
    if left[n] <= 0:
        continue
    late = (TODAY - date.fromisoformat(r["due_date"])).days
    if r["status"] == "Disputed":
        band, stage = "Disputed", "none (6.2)"
    else:
        band = "Not yet due" if late <= 0 else "1-30" if late <= 30 else "31-60" if late <= 60 else "61-90" if late <= 90 else "Over 90"
        stage = next((s for d, s in STAGES if late >= d), "none")
    aged.append([n, r["customer_id"], name(n), r["due_date"], left[n], late, band, stage])
aged.sort(key=lambda a: -a[5])
write("aged-invoices.csv", ["invoice_no", "customer_id", "customer", "due_date", "open", "days_overdue", "band", "stage"], aged)

balance, bands = {}, {}
for a in aged:
    balance[a[1]] = balance.get(a[1], ZERO) + a[4]
    bands[a[6]] = bands.get(a[6], ZERO) + a[4]
holds = []
for c, b in balance.items():
    limit = Decimal(customers[c]["credit_limit"])
    why = [f"{a[0]} is {a[5]} days overdue" for a in aged if a[1] == c and a[7] == "60"]
    if b > limit * Decimal("1.1"):
        why.append(f"balance {b:,.2f} is more than 10 percent over the limit of {limit:,.2f}")
    if why:
        holds.append((c, customers[c]["name"], b, limit, "; ".join(why)))

total = lambda i: sum(m[i] for m in matches)
t = ["# Totals", "", f"As of {day(TODAY)}. Computed by `weekly_run.py`.", "", "| Figure | Amount |", "| --- | ---: |",
     f"| Payments received ({len(payments)}) | {total(2):,.2f} |", f"| Applied, including proposed | {total(4):,.2f} |",
     f"| Unallocated | {total(5):,.2f} |", f"| Ledger open before the run | {opening:,.2f} |",
     f"| **Still open ({len(aged)} invoices)** | **{sum(balance.values()):,.2f}** |"]
for b in ["Not yet due", "1-30", "31-60", "61-90", "Over 90", "Disputed"]:
    t.append(f"| {b}{'' if b in ('Not yet due', 'Disputed') else ' days'} | {bands.get(b, ZERO):,.2f} |")
t.append(f"| **Overdue, not disputed** | **{sum(v for k, v in bands.items() if k not in ('Not yet due', 'Disputed')):,.2f}** |")
t += ["", "## Accounts that meet the hold rule (policy 4.1)", ""]
t += [f"- **{h[1]} ({h[0]})**: balance {h[2]:,.2f}, limit {h[3]:,.2f}. {h[4]}." for h in holds] or ["None."]
(OUT / "totals.md").write_text("\n".join(t) + "\n", encoding="utf-8")

# Stage 3: draft, one section per customer, highest stage first.
due = [a for a in aged if a[7] in ACTION]
o = ["# Drafts for the week", "", f"As of {day(TODAY)}. **DRAFT, NOT SENT.** A person reads and sends every message (policy 5.3).", ""]
for c in dict.fromkeys(a[1] for a in due):
    mine = [a for a in due if a[1] == c]
    o += [f"## {customers[c]['name']} ({c})", ""]
    if len({a[7] for a in mine}) > 1:
        o += ["> This customer has reached more than one stage. Read these together, and decide whether to make one contact instead of several.", ""]
    if c in TOLD_US:
        o += [f"> {TOLD_US[c]}", ""]
    for s in [x for _, x in STAGES]:
        inv = [a for a in mine if a[7] == s]
        if not inv:
            continue
        act, sec, who = ACTION[s]
        wait = c in {h[0] for h in holds} and s != "60"
        o += [f"### {act} ({', '.join(a[0] for a in inv)})", "", f"*DRAFT, NOT SENT. {who}. Policy {sec}.*", ""]
        if wait:
            o += ["**Wait for Rosa's decision on the hold before using this.**", ""]
        lines = [f"- {a[0]}: {a[4]:,.2f}, due {day(date.fromisoformat(a[3]))}, {a[5]} days overdue" for a in inv]
        if s == "60":
            o += ["For Rosa's decision, not for the customer:", ""] + lines + ["", "No new orders would be delivered on credit while the hold is in place (4.2). It can be lifted when the cause is cleared or a written payment plan is agreed (4.4)."]
            if Decimal(customers[c]["credit_limit"]) > 10000:
                o += ["", f"The credit limit is {Decimal(customers[c]['credit_limit']):,.2f}, so Amira is told the same day (4.3)."]
        elif s == "35":
            o += ["Call the accounts contact on the number already on file. Cover:", ""] + lines + ["", "Ask when it will be paid and whether anything is wrong with the invoice. Write the answer in the case file."]
        else:
            opener = {"45": "This is our final notice for the overdue amount below. Please pay it now, or contact us today to agree what happens next. If an invoice becomes more than 60 days overdue, our policy is to place the account on hold.",
                      "21": "This is a second-stage reminder for the overdue amount below. Please let us know when we can expect payment. A statement of your account follows.",
                      "7": "This is a friendly reminder that the amount below is now overdue. If you have already paid, please ignore this message and accept our thanks."}[s]
            if wait and s == "45":
                opener = "This is our final notice for the overdue amount below. Please pay it now, or contact us today to agree what happens next. We will write to you separately about the status of your account."
            o += ["To the accounts team,", "", opener, ""] + lines
            if s == "21":
                o += ["", "| Open invoice | Due | Open |", "| --- | --- | ---: |"] + [f"| {a[0]} | {day(date.fromisoformat(a[3]))} | {a[4]:,.2f} |" for a in aged if a[1] == c] + [f"| **Balance** | | **{balance[c]:,.2f}** |"]
            o += ["", "If something is wrong with an invoice, tell us and we will look into it.", "", "Rosa, Finance Manager, Copperleaf Supply *(unsigned)*" if s == "45" else "Copperleaf Supply accounts"]
        o.append("")
(OUT / "reminders.md").write_text("\n".join(o).rstrip() + "\n", encoding="utf-8")
print((OUT / "totals.md").read_text(encoding="utf-8"))
