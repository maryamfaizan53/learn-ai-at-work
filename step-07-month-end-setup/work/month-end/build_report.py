"""Build Copperleaf's month-end receivables report.

Follows instructions.md in this folder. Usage, from the repo root:

    python3 step-07-month-end-setup/work/month-end/build_report.py 2026-11-02

Reads the Copperleaf files and corrections.csv, writes october-report.md
next to this script, and changes nothing else.
"""

import csv
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # repo root: work/month-end -> work -> step folder -> root

INVOICES = ROOT / "copperleaf" / "invoices.csv"
PAYMENTS = ROOT / "copperleaf" / "payments-week-44.csv"
CUSTOMERS = ROOT / "copperleaf" / "customers.csv"
POLICY = ROOT / "copperleaf" / "policies" / "credit-and-collections-policy.md"
CORRECTIONS = HERE / "corrections.csv"
OUTPUT = HERE / "october-report.md"

BANDS = ["Not yet due", "1-30", "31-60", "61-90", "Over 90"]
HOLD_DAYS = 60          # policy 4.1: more than 60 days overdue
HOLD_OVER_LIMIT = Decimal("1.10")  # policy 4.1: more than 10 percent over the limit
FINAL_NOTICE_DAYS = 45  # policy 5.1


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def money(x):
    return f"{x:,.2f}"


def band_for(days):
    # 0 days overdue means due today, which is not yet late.
    if days <= 0:
        return "Not yet due"
    if days <= 30:
        return "1-30"
    if days <= 60:
        return "31-60"
    if days <= 90:
        return "61-90"
    return "Over 90"


def policy_version():
    # The report must say which policy it followed, so read it, don't assume it.
    m = re.search(r"\|\s*Version\s*\|\s*([^|]+?)\s*\|", POLICY.read_text(encoding="utf-8"))
    return m.group(1) if m else "UNKNOWN - check the policy file"


def main():
    if len(sys.argv) != 2:
        sys.exit("Give the run date, for example: build_report.py 2026-11-02")
    run_date = date.fromisoformat(sys.argv[1])

    customers = {c["customer_id"]: c for c in read_csv(CUSTOMERS)}
    name_to_id = {c["name"].strip().lower(): cid for cid, c in customers.items()}

    invoices = {}
    for r in read_csv(INVOICES):
        r["open"] = Decimal(r["amount"]) - Decimal(r["amount_paid"])
        invoices[r["invoice_no"]] = r

    # Payments in the order received, so a second payment for the same invoice
    # finds it already paid and is held as a duplicate, not applied twice.
    payments = sorted(read_csv(PAYMENTS), key=lambda p: (p["date_received"], p["payment_id"]))
    corrections = {c["payment_id"]: c for c in read_csv(CORRECTIONS)}

    applied = []      # (payment, invoice_no, how)
    unallocated = []  # (payment, reason)

    for p in payments:
        amount = Decimal(p["amount"])
        payer_id = name_to_id.get(p["payer_name"].strip().lower())

        # A person's confirmed match wins over the automatic rule (policy 8.1).
        if p["payment_id"] in corrections:
            c = corrections[p["payment_id"]]
            inv = invoices.get(c["invoice_no"])
            if inv is None or inv["open"] <= 0:
                unallocated.append((p, f"corrections.csv names {c['invoice_no']}, which is not open: check the correction"))
                continue
            if amount > inv["open"]:
                unallocated.append((p, f"corrections.csv names {c['invoice_no']}, but the payment is more than its open amount: check the correction"))
                continue
            inv["open"] -= amount
            applied.append((p, c["invoice_no"], f"correction confirmed by {c['confirmed_by']} on {c['date']}"))
            continue

        refs = re.findall(r"INV-\d+", p["reference"])
        if payer_id is None:
            unallocated.append((p, "payer is not a Copperleaf customer"))
            continue
        if len(refs) == 0:
            unallocated.append((p, f"no invoice number in the reference '{p['reference']}'"))
            continue
        if len(refs) > 1:
            unallocated.append((p, f"reference names {len(refs)} invoices ({' '.join(refs)}); a payment is applied to one invoice only unless a person confirms"))
            continue
        inv = invoices.get(refs[0])
        if inv is None:
            unallocated.append((p, f"{refs[0]} is not a Copperleaf invoice"))
            continue
        if inv["customer_id"] != payer_id:
            unallocated.append((p, f"{refs[0]} belongs to another customer"))
            continue
        if inv["status"] == "Disputed":
            unallocated.append((p, f"{refs[0]} is disputed"))
            continue
        if inv["open"] <= 0:
            reason = "already paid in the ledger" if inv["status"] == "Paid" else "already paid by an earlier payment this week (duplicate)"
            unallocated.append((p, f"{refs[0]} is {reason}"))
            continue
        if amount != inv["open"]:
            kind = "less" if amount < inv["open"] else "more"
            unallocated.append((p, f"payment is {kind} than the {money(inv['open'])} open on {refs[0]}"))
            continue
        inv["open"] = Decimal("0")
        applied.append((p, refs[0], "payer, reference and amount match"))

    open_invs = [i for i in invoices.values() if i["open"] > 0]
    for i in open_invs:
        i["days"] = (run_date - date.fromisoformat(i["due_date"])).days
        i["band"] = "Disputed" if i["status"] == "Disputed" else band_for(i["days"])

    total_open = sum((i["open"] for i in open_invs), Decimal("0"))
    band_totals = {b: sum((i["open"] for i in open_invs if i["band"] == b), Decimal("0")) for b in BANDS}
    disputed = [i for i in open_invs if i["band"] == "Disputed"]
    disputed_total = sum((i["open"] for i in disputed), Decimal("0"))
    unalloc_total = sum((Decimal(p["amount"]) for p, _ in unallocated), Decimal("0"))

    # Balance includes not-yet-due and disputed invoices (policy 3.1, Appendix B).
    balances = {}
    for i in open_invs:
        balances[i["customer_id"]] = balances.get(i["customer_id"], Decimal("0")) + i["open"]

    holds = []
    for cid, bal in balances.items():
        limit = Decimal(customers[cid]["credit_limit"])
        oldest = max((i for i in open_invs if i["customer_id"] == cid and i["band"] != "Disputed"),
                     key=lambda i: i["days"], default=None)
        reasons = []
        if oldest is not None and oldest["days"] > HOLD_DAYS:
            reasons.append(f"{oldest['invoice_no']} is {oldest['days']} days overdue")
        if bal > limit * HOLD_OVER_LIMIT:
            reasons.append(f"balance {money(bal)} is more than 10% over the {money(limit)} limit")
        if reasons:
            holds.append((cid, bal, limit, "; ".join(reasons)))

    final_notice = sorted((i for i in open_invs if i["band"] != "Disputed" and i["days"] >= FINAL_NOTICE_DAYS),
                          key=lambda i: -i["days"])

    # The check a person would do first: the bands and disputed must add up to the total.
    check_sum = sum(band_totals.values()) + disputed_total
    adds_up = check_sum == total_open

    L = []
    L.append("# Copperleaf Supply: month-end receivables report (October 2026)")
    L.append("")
    L.append("> **Draft for Rosa's review.** Prepared by the month-end setup. Nothing has been sent, no hold has been placed and no input file has been changed.")
    L.append("")
    L.append(f"- **Run date:** {run_date.isoformat()} (invoices aged as of this date)")
    L.append(f"- **Policy:** `copperleaf/policies/credit-and-collections-policy.md`, version {policy_version()}")
    L.append("- **Inputs:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv` (credit limits), "
             f"`step-07-month-end-setup/work/month-end/corrections.csv` ({len(corrections)} confirmed correction{'s' if len(corrections) != 1 else ''})")
    L.append(f"- **Payments:** {len(payments)} received; {len(applied)} applied; {len(unallocated)} unallocated")
    L.append("")
    L.append("## Totals")
    L.append("")
    L.append("| | Amount |")
    L.append("| --- | ---: |")
    L.append(f"| **Total open** | **{money(total_open)}** |")
    for b in BANDS:
        label = b if b == "Not yet due" else f"{b} days overdue"
        L.append(f"| {label} | {money(band_totals[b])} |")
    L.append(f"| Disputed (kept out of the bands) | {money(disputed_total)} |")
    L.append("")
    L.append(f"Check: the five bands plus disputed add up to {money(check_sum)}, "
             + ("which equals the total open." if adds_up else f"which does NOT equal the total open ({money(total_open)}). Stop and find out why."))
    L.append("")
    L.append("## Disputed invoices")
    L.append("")
    L.append("| Invoice | Customer | Due | Open |")
    L.append("| --- | --- | --- | ---: |")
    for i in disputed:
        L.append(f"| {i['invoice_no']} | {customers[i['customer_id']]['name']} | {i['due_date']} | {money(i['open'])} |")
    L.append("")
    L.append("## Unallocated payments (policy 8.1: need a person)")
    L.append("")
    L.append("| Payment | Received | Payer | Amount | Reference | Why it was not applied |")
    L.append("| --- | --- | --- | ---: | --- | --- |")
    for p, reason in unallocated:
        L.append(f"| {p['payment_id']} | {p['date_received']} | {p['payer_name']} | {money(Decimal(p['amount']))} | {p['reference']} | {reason} |")
    L.append(f"| | | **Total** | **{money(unalloc_total)}** | | |")
    L.append("")
    if corrections:
        L.append("## Corrections applied")
        L.append("")
        L.append("| Payment | Invoice | Confirmed by | Date | Note |")
        L.append("| --- | --- | --- | --- | --- |")
        for c in corrections.values():
            L.append(f"| {c['payment_id']} | {c['invoice_no']} | {c['confirmed_by']} | {c['date']} | {c['note']} |")
        L.append("")
    L.append("## Five largest balances against credit limits")
    L.append("")
    L.append("| Customer | Balance | Credit limit | Used |")
    L.append("| --- | ---: | ---: | ---: |")
    for cid, bal in sorted(balances.items(), key=lambda kv: -kv[1])[:5]:
        limit = Decimal(customers[cid]["credit_limit"])
        L.append(f"| {customers[cid]['name']} ({cid}) | {money(bal)} | {money(limit)} | {bal / limit:.0%} |")
    L.append("")
    L.append("## Accounts that meet the hold rule (policy 4.1)")
    L.append("")
    if holds:
        L.append("| Customer | Balance | Credit limit | Why |")
        L.append("| --- | ---: | ---: | --- |")
        for cid, bal, limit, why in holds:
            L.append(f"| {customers[cid]['name']} ({cid}) | {money(bal)} | {money(limit)} | {why} |")
        L.append("")
        L.append("A hold is proposed by Ben and approved by Rosa (policy 4.3); for a limit above 10,000 the Owner is told the same day. This report places no hold.")
    else:
        L.append("No account meets the hold rule.")
    L.append("")
    L.append("## Invoices at the final-notice stage (45 or more days overdue, policy 5.1)")
    L.append("")
    if final_notice:
        L.append("| Invoice | Customer | Due | Days overdue | Open | Note |")
        L.append("| --- | --- | --- | ---: | ---: | --- |")
        for i in final_notice:
            note = "also past the 60-day hold point" if i["days"] > HOLD_DAYS else ""
            L.append(f"| {i['invoice_no']} | {customers[i['customer_id']]['name']} | {i['due_date']} | {i['days']} | {money(i['open'])} | {note} |")
        L.append("")
        L.append("A final notice is drafted by Ben and signed and sent by Rosa (policy 11). This report sends nothing.")
    else:
        L.append("No invoice is at the final-notice stage.")
    L.append("")
    L.append("## Needs a person")
    L.append("")
    L.append(f"- {len(unallocated)} unallocated payments, {money(unalloc_total)} in total: Ben contacts each payer within 5 working days (policy 8.2) and records any confirmed match in `corrections.csv`.")
    L.append(f"- {len(holds)} account(s) meeting the hold rule: Ben proposes, Rosa approves.")
    L.append(f"- {len(final_notice)} invoice(s) at the final-notice stage: Rosa signs.")
    L.append("- Rosa reviews and approves this report before it is shared.")
    L.append("")

    OUTPUT.write_text("\n".join(L), encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    print(f"Total open {money(total_open)}; bands {', '.join(f'{b} {money(band_totals[b])}' for b in BANDS)}; "
          f"disputed {money(disputed_total)}; unallocated {money(unalloc_total)}; adds up: {adds_up}")


if __name__ == "__main__":
    main()
