#!/usr/bin/env python3
"""Stage 2 only: age what is still open after the checked matches in payment-matches.csv.
Writes aged-invoices.csv next to this script. Drafts nothing."""
import csv
from datetime import date
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TODAY = date(2026, 11, 2)
CONFIRMED = {"PAY-9035", "PAY-9036", "PAY-9038"}  # proposed matches the person confirmed, see record.md
Z = D("0.00")

def rows(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

cust = {r["customer_id"]: r for r in rows(ROOT / "copperleaf/customers.csv")}
inv = {r["invoice_no"]: r for r in rows(ROOT / "copperleaf/invoices.csv")}
left = {n: D(r["amount"]) - D(r["amount_paid"]) for n, r in inv.items()}
opening, applied = sum(left.values()), Z
for m in rows(HERE / "payment-matches.csv"):
    if m["result"] == "matched" or m["payment_id"] in CONFIRMED:
        rest = D(m["applied"])
        applied += rest
        for n in m["invoice_no"].split():
            use = min(rest, left[n]); left[n] -= use; rest -= use
        assert rest == 0, m
    else:
        assert D(m["applied"]) == 0, m

def band(late):
    return ("Not yet due" if late <= 0 else "1-30" if late <= 30 else "31-60" if late <= 60
            else "61-90" if late <= 90 else "Over 90")

def stage(late):  # reminder-schedule.md version 4: the hold is on day 61, day 60 only prepares it
    return ("60" if late > 60 else "45 (day 60: prepare hold proposal)" if late == 60 else "45" if late >= 45
            else "35" if late >= 35 else "21" if late >= 21 else "7" if late >= 7 else "none")

out = []
for n, r in inv.items():
    if left[n] > 0:
        late = (TODAY - date.fromisoformat(r["due_date"])).days
        b, s = ("Disputed", "none (6.2)") if r["status"] == "Disputed" else (band(late), stage(late))
        out.append([n, r["customer_id"], cust[r["customer_id"]]["name"], r["due_date"], left[n], late, b, s])
out.sort(key=lambda a: (-a[5], a[0]))
with open(HERE / "aged-invoices.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("invoice_no customer_id customer due_date open days_overdue band stage".split())
    w.writerows(out)

total = sum(a[4] for a in out)
assert total == opening - applied
print("open", total, "invoices", len(out))
for b in ["Not yet due", "1-30", "31-60", "61-90", "Over 90", "Disputed"]:
    x = [a[4] for a in out if a[6] == b]; print(b, len(x), sum(x, Z))
print("overdue, not disputed", sum((a[4] for a in out if a[5] > 0 and a[6] != "Disputed"), Z))
for c in cust:
    bal, lim = sum((a[4] for a in out if a[1] == c), Z), D(cust[c]["credit_limit"])
    old = [a[0] for a in out if a[1] == c and a[7] == "60"]
    if old or bal > lim: print("LIMIT/HOLD", c, cust[c]["name"], bal, lim, "over 60:", old, "over 110%:", bal > lim * D("1.1"))
