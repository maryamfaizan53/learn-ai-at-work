#!/usr/bin/env python3
"""Stage 1 only: match the week's payments. Reads three client files and corrections.csv.
Writes payment-matches.csv next to this script. Does not age invoices or draft anything."""
import csv, re
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

def rows(p):
    with open(ROOT / p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

cust = {r["customer_id"]: r["name"] for r in rows("copperleaf/customers.csv")}
inv = {r["invoice_no"]: r for r in rows("copperleaf/invoices.csv")}
pays = rows("copperleaf/payments-week-44.csv")
conf = {r["payment_id"]: r for r in rows("step-09-month-end-setup/work/month-end/corrections.csv")}
left = {n: D(r["amount"]) - D(r["amount_paid"]) for n, r in inv.items()}
opening, Z = sum(left.values()), D("0.00")
cleared, out = {}, []

for p in pays:  # the file is in date order, so the earlier payment takes the invoice
    pid, amt, payer = p["payment_id"], D(p["amount"]), p["payer_name"]
    refs = [conf[pid]["invoice_no"]] if pid in conf else re.findall(r"INV-\d+", p["reference"])
    applied, result, sec = Z, "needs a person", "8.1, 8.2"
    if not refs:
        why = f"Reference '{p['reference']}' names no invoice"
        if payer not in cust.values():
            why += ", and the payer is not in the customer list"
    elif any(r not in inv for r in refs):
        why = f"{refs[0]} is not in the ledger"
    elif any(cust[inv[r]["customer_id"]] != payer for r in refs):
        why = "The payer is not the invoice's customer"
    elif any(inv[r]["status"] == "Disputed" for r in refs):
        why = "The invoice is disputed"
    elif inv[refs[0]]["status"] == "Paid":
        why = f"{refs[0]} was already paid in full before this week"
    elif any(left[r] == 0 for r in refs):
        why = f"{refs[0]} was cleared by {cleared[refs[0]]} this week. Same payer, reference and amount, so it looks like a duplicate"
    else:
        due = sum(left[r] for r in refs)
        applied = min(amt, due)
        if len(refs) > 1:
            assert amt == due
            result, sec = "proposed", "8.1"
            why = "Combined payment: " + " + ".join(f"{r} {left[r]}" for r in refs) + ". Agrees to the cent with the customer's remittance (emails/04). Ben to confirm"
        elif amt == due:
            result, sec = "matched", "8.1"
            why = f"Confirmed by {conf[pid]['confirmed_by']} on {conf[pid]['date']} (corrections.csv). Payer and amount agree" if pid in conf else "Payer, invoice and amount agree"
        elif amt < due:
            result, sec, why = "proposed", "8.1", f"Part payment. {due - amt} stays open on {refs[0]}. Ben to confirm"
        else:
            result, sec, why = "proposed", "8.1, 8.2, 8.3", f"Overpayment. Clears {refs[0]}, and {amt - due} is unallocated. Ben to confirm"
        rest = applied
        for r in refs:
            use = min(rest, left[r]); left[r] -= use; rest -= use
            if left[r] == 0: cleared[r] = pid
    out.append([pid, payer, amt, " ".join(refs), applied, amt - applied, result, why, sec])

rank = {"needs a person": 0, "proposed": 1, "matched": 2}
out.sort(key=lambda m: (rank[m[6]], m[0]))
with open(HERE / "payment-matches.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("payment_id payer amount invoice_no applied unallocated result reason policy_section".split())
    w.writerows(out)

S = lambda i, k=None: sum((m[i] for m in out if k in (None, m[6])), Z)
assert len({m[0] for m in out}) == len(pays) == len(out)
assert opening - S(4) == sum(left.values()) and min(left.values()) >= 0
for k in rank: print(k, sum(m[6] == k for m in out), S(2, k), "applied", S(4, k), "unallocated", S(5, k))
print("received", S(2), "applied", S(4), "unallocated", S(5), "opening", opening, "open after", sum(left.values()), "invoices", sum(v > 0 for v in left.values()))
