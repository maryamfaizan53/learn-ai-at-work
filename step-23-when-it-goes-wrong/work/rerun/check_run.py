#!/usr/bin/env python3
"""Rerun of failed-run/brief-as-run.md. Drafts a table only; sends nothing.

Usage: python3 check_run.py OPEN_INVOICES.csv LIMITS_AND_TERMS.csv
Prints holds and reminder stages as of 2 November 2026. Due dates come from invoice date + the terms in the second file.
"""
import csv
import sys
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TODAY = date(2026, 11, 2)


def rows(path):
    with open(ROOT / path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def stage(late):
    if late > 60:
        return "60 days: propose a hold"
    for days, name in [(45, "45 days: final notice, signed by the Finance Manager"), (35, "35 days: phone call"),
                       (21, "21 days: second reminder with statement"), (7, "7 days: friendly reminder")]:
        if late >= days:
            return name


book = {r["invoice_no"]: r for r in rows("copperleaf/invoices.csv")}
names = {r["customer_id"]: r["name"] for r in rows("copperleaf/customers.csv")}
sheet = {r["customer_id"]: r for r in rows(sys.argv[2])}
opens = [(r["invoice_no"], Decimal(r.get("open") or r.get("open_amount") or r.get("amount_open"))) for r in rows(sys.argv[1])]
balance, due, notes = {}, [], []
for n, amt in opens:
    inv = book[n]
    c = inv["customer_id"]
    balance[c] = balance.get(c, Decimal(0)) + amt
    late = (TODAY - date.fromisoformat(inv["invoice_date"]) - timedelta(days=int(sheet[c]["payment_terms_days"]))).days
    if inv["status"] == "Disputed":
        notes.append(f"{n} ({names[c]}, {amt:,.2f}) is disputed: left out (policy 6.2).")
    elif stage(late):
        due.append((late, n, c, amt))
due.sort(key=lambda d: (-d[0], d[1]))

print(f"**{len(opens)} open lines, {sum(a for _, a in opens):,.2f}.**\n\n### Holds to propose (4.1, 4.3)\n")
for c, b in balance.items():
    limit = Decimal(sheet[c]["credit_limit"])
    why = [f"{n} is {late} days overdue" for late, n, k, _ in due if k == c and late > 60]
    if b > limit * Decimal("1.1"):
        why.append(f"{(b / limit - 1) * 100:.1f} percent over its limit")
    if why:
        print(f"- **{names[c]} ({c})**: balance {b:,.2f}, limit {limit:,.2f}. {'; '.join(why)}.")
print(f"\n### Reminders due: {len(due)}, {sum(d[3] for d in due):,.2f}\n\n| Invoice | Customer | Open | Days overdue | Stage (5.1) |\n| --- | --- | ---: | ---: | --- |")
for late, n, c, amt in due:
    print(f"| {n} | {names[c]} | {amt:,.2f} | {late} | {stage(late)} |")
print()
print("\n".join(notes))
print(f"\nThe Lantern Room (C015): balance {balance['C015']:,.2f}, limit {Decimal(sheet['C015']['credit_limit']):,.2f}, {(balance['C015'] / Decimal(sheet['C015']['credit_limit'])) * 100:.1f} percent used.")
