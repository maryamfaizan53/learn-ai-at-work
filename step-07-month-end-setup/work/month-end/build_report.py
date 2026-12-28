#!/usr/bin/env python3
"""Copperleaf month-end receivables report. Follows instructions.md exactly."""
import csv
import re
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
POLICY_VERSION = "4.0"


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main(run_date_str):
    run_date = datetime.strptime(run_date_str, "%Y-%m-%d").date()

    customers = {r["customer_id"]: r for r in load_csv(ROOT / "copperleaf/customers.csv")}
    name_to_id = {r["name"]: r["customer_id"] for r in customers.values()}
    invoices = {r["invoice_no"]: r for r in load_csv(ROOT / "copperleaf/invoices.csv")}
    payments = load_csv(ROOT / "copperleaf/payments-week-44.csv")
    corrections = load_csv(ROOT / "step-07-month-end-setup/work/month-end/corrections.csv")

    # Confirmed-by-person matches always apply (policy 8.1 + a person's check).
    confirmed = {}  # payment_id -> invoice_no
    for c in corrections:
        if c.get("payment_id"):
            confirmed[c["payment_id"]] = c["invoice_no"]

    applied = {inv_no: 0.0 for inv_no in invoices}
    unallocated = []
    to_confirm = []  # part payments and overpayments: applied here, but Ben confirms them (policy 8.1, 8.2)

    for p in payments:
        pid, payer, ref, amt = p["payment_id"], p["payer_name"], p["reference"].strip(), float(p["amount"])
        if pid in confirmed:
            inv_no = confirmed[pid]
            if inv_no in invoices:
                applied[inv_no] += amt
                continue
        inv_nos = re.findall(r"INV-\d+", ref)
        matched = False
        if len(inv_nos) == 1:
            inv_no = inv_nos[0]
            inv = invoices.get(inv_no)
            if inv is not None:
                cust_name = customers.get(inv["customer_id"], {}).get("name")
                open_amt = round(float(inv["amount"]) - float(inv["amount_paid"]), 2)
                if cust_name == payer and abs(amt - open_amt) < 0.005 and applied[inv_no] == 0.0:
                    applied[inv_no] += amt
                    matched = True
                elif cust_name == payer and open_amt > 0.005 and applied[inv_no] == 0.0:
                    applied[inv_no] += min(amt, open_amt)
                    matched = True
                    excess = round(amt - open_amt, 2)
                    if excess > 0:
                        to_confirm.append((pid, payer, amt, inv_no, f"overpayment: {excess:.2f} is unallocated"))
                        unallocated.append((pid, payer, excess, f"{ref} (excess of an overpayment)"))
                    else:
                        to_confirm.append((pid, payer, amt, inv_no, f"part payment: {-excess:.2f} stays open"))
        elif len(inv_nos) > 1:
            total_open = 0.0
            per_invoice_open = {}
            ok = True
            for inv_no in inv_nos:
                inv = invoices.get(inv_no)
                if inv is None or applied.get(inv_no, 0) != 0.0:
                    ok = False
                    continue
                cust_name = customers.get(inv["customer_id"], {}).get("name")
                if cust_name != payer:
                    ok = False
                open_amt = round(float(inv["amount"]) - float(inv["amount_paid"]), 2)
                per_invoice_open[inv_no] = open_amt
                total_open += open_amt
            if ok and abs(amt - total_open) < 0.01:
                for inv_no, open_amt in per_invoice_open.items():
                    applied[inv_no] += open_amt
                matched = True
        if not matched:
            unallocated.append((pid, payer, amt, ref))

    bands = {"Not yet due": [], "1-30": [], "31-60": [], "61-90": [], "Over 90": []}
    disputed_total = 0.0
    customer_balance = {}
    open_invoices = []

    for inv_no, inv in invoices.items():
        open_amt = round(float(inv["amount"]) - float(inv["amount_paid"]) - applied[inv_no], 2)
        if open_amt <= 0.005:
            continue
        cust_id = inv["customer_id"]
        cust_name = customers.get(cust_id, {}).get("name", "?")
        due = datetime.strptime(inv["due_date"], "%Y-%m-%d").date()
        days_overdue = (run_date - due).days
        disputed = inv["status"] == "Disputed"
        customer_balance.setdefault(cust_id, 0.0)
        customer_balance[cust_id] += open_amt
        if disputed:
            disputed_total += open_amt
            continue
        if days_overdue <= 0:
            band = "Not yet due"
        elif days_overdue <= 30:
            band = "1-30"
        elif days_overdue <= 60:
            band = "31-60"
        elif days_overdue <= 90:
            band = "61-90"
        else:
            band = "Over 90"
        bands[band].append(open_amt)
        open_invoices.append((inv_no, cust_id, cust_name, days_overdue, open_amt))

    total_open = sum(customer_balance.values())  # already includes the disputed invoices
    band_totals = {b: round(sum(v), 2) for b, v in bands.items()}

    top5 = sorted(customer_balance.items(), key=lambda kv: -kv[1])[:5]

    hold_list = []
    for cust_id, bal in customer_balance.items():
        limit = float(customers[cust_id]["credit_limit"])
        over_60 = any(d > 60 for _, cid, _, d, _ in open_invoices if cid == cust_id)
        over_limit_pct = bal > limit * 1.10
        if over_60 or over_limit_pct:
            reason = []
            if over_60:
                reason.append("invoice more than 60 days overdue")
            if over_limit_pct:
                reason.append("balance >10% over credit limit")
            hold_list.append((customers[cust_id]["name"], round(bal, 2), limit, ", ".join(reason)))

    final_notice = [(inv_no, cid, d, a) for inv_no, cid, name, d, a in open_invoices if d >= 45]

    out = []
    out.append(f"# Copperleaf month-end receivables report\n")
    out.append(f"Run date: {run_date.isoformat()}. ")
    out.append("Inputs: copperleaf/invoices.csv, copperleaf/payments-week-44.csv, copperleaf/customers.csv, "
                f"copperleaf/policies/credit-and-collections-policy.md (Version {POLICY_VERSION}), "
                "step-07-month-end-setup/work/month-end/corrections.csv.\n\n")
    out.append(f"**Total open (including disputed): {total_open:.2f}**\n\n")
    out.append("## Age bands\n\n")
    out.append("| Band | Total |\n|---|---|\n")
    for b in ["Not yet due", "1-30", "31-60", "61-90", "Over 90"]:
        out.append(f"| {b} | {band_totals[b]:.2f} |\n")
    out.append(f"\n**Disputed total: {disputed_total:.2f}**\n\n")
    out.append("## Unallocated payments\n\n")
    if unallocated:
        out.append(f"Total unallocated: {sum(a for _,_,a,_ in unallocated):.2f}\n\n")
        out.append("| Payment | Payer | Amount | Reference |\n|---|---|---|---|\n")
        for pid, payer, amt, ref in unallocated:
            out.append(f"| {pid} | {payer} | {amt:.2f} | {ref} |\n")
    else:
        out.append("None.\n")
    out.append("\n## Applied, for Ben to confirm\n\n")
    if to_confirm:
        out.append("| Payment | Payer | Amount | Invoice | Why |\n|---|---|---|---|---|\n")
        for pid, payer, amt, inv_no, why in to_confirm:
            out.append(f"| {pid} | {payer} | {amt:.2f} | {inv_no} | {why} |\n")
    else:
        out.append("None.\n")
    out.append("\n## Five largest balances\n\n")
    out.append("| Customer | Balance | Credit limit |\n|---|---|---|\n")
    for cust_id, bal in top5:
        out.append(f"| {customers[cust_id]['name']} | {bal:.2f} | {customers[cust_id]['credit_limit']} |\n")
    out.append("\n## Accounts meeting the hold rule (policy 4.1)\n\n")
    if hold_list:
        out.append("| Customer | Balance | Credit limit | Why |\n|---|---|---|---|\n")
        for name, bal, limit, reason in hold_list:
            out.append(f"| {name} | {bal:.2f} | {limit:.0f} | {reason} |\n")
    else:
        out.append("None.\n")
    out.append("\n## Invoices at the 45-day final-notice stage or beyond\n\n")
    if final_notice:
        out.append("| Invoice | Customer | Days overdue | Amount open |\n|---|---|---|---|\n")
        for inv_no, cid, d, a in final_notice:
            out.append(f"| {inv_no} | {customers[cid]['name']} | {d} | {a:.2f} |\n")
    else:
        out.append("None.\n")

    report_path = Path(__file__).resolve().parent / "october-report.md"
    report_path.write_text("".join(out), encoding="utf-8")
    print(f"Wrote {report_path}")


if __name__ == "__main__":
    run_date_arg = sys.argv[1] if len(sys.argv) > 1 else "2026-11-02"
    main(run_date_arg)
