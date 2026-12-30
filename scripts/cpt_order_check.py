#!/usr/bin/env python3
"""
Unfinity CPT Lab Order Cost Checker (2027)
Zero-dependency Python 3 CLI that parses 5-digit CPT codes from a doctor's lab requisition,
MyChart paste, or EOB bill and compares official CMS CY2026 Q4V1 Medicare CLFS limits
against verified US cash-pay blood work totals.

Usage:
  python3 scripts/cpt_order_check.py "80053, 85025, 80061, 84443, 83036, 82306" --bill 340
  python3 scripts/cpt_order_check.py --file mychart_order.txt --state NY
  python3 scripts/cpt_order_check.py "84403, 84402, 82670, 84270, 85025, 80053, 84153" --live
"""
import argparse, csv, json, os, re, sys, urllib.parse, urllib.request

CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "us-cpt-medicare-vs-cash-pay-2027.csv")

def load_local():
    rows = {}
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows[r["cpt_code"]] = r
    return rows

def extract_codes(text):
    seen, out = set(), []
    for tok in re.findall(r"\b\d{5}\b", text):
        if (tok == "36415" or tok.startswith("8")) and tok not in seen:
            seen.add(tok)
            out.append(tok)
    return out

def main():
    p = argparse.ArgumentParser(description="Compare US blood test CPT codes against CMS Medicare CLFS and cash-pay prices.")
    p.add_argument("codes", nargs="?", default="", help="Comma-separated CPT codes or pasted lab order text")
    p.add_argument("--file", help="Read CPT codes from a text file")
    p.add_argument("--state", default="TX", help="2-letter US state code (default: TX)")
    p.add_argument("--bill", type=float, default=None, help="Optional quoted lab bill / EOB amount in USD")
    p.add_argument("--deductible", type=float, default=None, help="Optional remaining annual deductible in USD")
    p.add_argument("--live", action="store_true", help="Query live Unfinity API (https://unfinity.co/api/v1/cpt-lookup) for exact basket & split-order math")
    args = p.parse_args()

    raw = open(args.file, encoding="utf-8").read() if args.file else args.codes
    if not raw.strip():
        p.error("Provide CPT codes or --file")

    if args.live:
        qs = {"codes": ",".join(extract_codes(raw)), "state": args.state.upper()}
        if args.bill:
            qs["bill"] = str(args.bill)
        if args.deductible is not None:
            qs["deductible"] = str(args.deductible)
        url = "https://unfinity.co/api/v1/cpt-lookup?" + urllib.parse.urlencode(qs)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "UnfinityCptCli/1.2"}), timeout=20) as r:
            print(json.dumps(json.loads(r.read().decode()), indent=2))
        return

    data = load_local()
    codes = extract_codes(raw)
    matched = [c for c in codes if c in data and c != "36415"]
    unknown = [c for c in codes if c not in data]
    venipuncture = float(data["36415"]["cms_medicare_rate_usd"])

    med_sum = sum(float(data[c]["cms_medicare_rate_usd"]) for c in matched)
    med_total = round(med_sum + (venipuncture if matched else 0.0), 2)
    is_ny = args.state.upper() in ("NY", "NJ")
    col = "lowest_cash_all_in_ny_usd" if is_ny else "lowest_cash_all_in_tx_usd"
    prov_col = "lowest_cash_provider_ny" if is_ny else "lowest_cash_provider_tx"

    print(f"Unfinity CPT Order Breakdown ({args.state.upper()} | CMS CY2026 Q4V1)")
    print("-" * 78)
    print(f"{'CPT':<7} {'Test':<38} {'Medicare':>10} {'1-Test Cash':>12} {'Provider'}")
    print("-" * 78)
    for c in matched:
        r = data[c]
        cash = r[col] or "N/A"
        print(f"{c:<7} {r['test_name'][:37]:<38} ${float(r['cms_medicare_rate_usd']):>8.2f} {('$'+cash) if cash!='N/A' else 'N/A':>12} {r[prov_col]}")
    print("-" * 78)
    print(f"Official CMS Medicare CLFS (incl. CPT 36415 draw ${venipuncture:.2f}): ${med_total:.2f}")
    if unknown:
        print("Unmatched codes outside 54-code catalog:", ", ".join(unknown))
    print(f"Full multi-test basket & deductible math: https://unfinity.co/cpt?codes={','.join(matched)}&state={args.state.upper()}")

if __name__ == "__main__":
    main()
