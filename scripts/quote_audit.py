#!/usr/bin/env python3
"""
Unfinity Offline Private Itemized Self-Pay Lab Quote Auditor (2027, CC BY 4.0)

Runs 100% locally with zero network calls and zero dependencies outside Python's
standard library. Parses an itemized self-pay lab quote (hospital Good Faith Estimate,
clinic cash sheet, or Quest/Labcorp cart), strips patient headers and ICD-10 diagnosis
lines locally, audits complete-order totals like-for-like against verified 2027 US cash-pay
lab prices and official CMS Medicare CLFS rates, flags single-test bait traps and assay
differences, and links to https://unfinity.co/quote-check for interactive SKU continuation.

Usage:
  python3 scripts/quote_audit.py --demo --state TX
  python3 scripts/quote_audit.py --file my_quote.txt --state CA
  cat my_quote.txt | python3 scripts/quote_audit.py --state NY
"""

import argparse
import csv
import pathlib
import re
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRICES_CSV = ROOT / "data" / "us-cash-bloodwork-prices-2027.csv"
PROVIDERS_CSV = ROOT / "data" / "us-lab-providers-2027.csv"
CPT_CSV = ROOT / "data" / "us-cpt-medicare-vs-cash-pay-2027.csv"
VENIPUNCTURE_MEDICARE_USD = 9.34

DEMO_QUOTE = """\
Patient Name: Sample Patient
DOB: 01/15/1985
80053 Comprehensive Metabolic Panel (CMP) - $89.00
85025 CBC with Differential - $64.00
80061 Lipid Panel - $78.00
84443 TSH - $68.00
83036 Hemoglobin A1c - $59.00
82306 Vitamin D, 25-Hydroxy - $102.00
36415 Venipuncture / Blood Draw Fee - $25.00
Estimated Self-Pay Total: $485.00
"""

PII_OR_HEADER_RES = [
    re.compile(r"^\s*(?:patient|name|dob|date\s+of\s+birth|mrn|account\s*#?|order\s*#?|req(?:uisition)?\s*#?|invoice\s*#?|quote\s*#?|member\s*id|policy\s*#?|ssn|phone|email|address|ordering\s+(?:provider|physician|doctor)|diagnosis|icd-?10)", re.I),
    re.compile(r"^\s*[A-TV-Z]\d{2}(?:\.[0-9A-Z]{1,4})?(?:\s*[-:,]\s*[a-z\s]+)?$", re.I),
    re.compile(r"^\s*(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}-\d{2}-\d{2})\s*$"),
    re.compile(r"@[a-z0-9.-]+\.[a-z]{2,}", re.I),
    re.compile(r"\b\d{3}[-.)\s]+\d{3}[-.\s]+\d{4}\b"),
]
SUMMARY_TOTAL_RE = re.compile(r"^\s*(?:estimated\s+)?(?:self[- ]?pay\s+|cash\s+|patient\s+|grand\s+|order\s+|quote\s+)?(?:total|subtotal|amount\s+due|balance\s+due|your\s+cost)\b", re.I)
DISCOUNT_RE = re.compile(r"\b(?:discount|prompt[- ]?pay|self[- ]?pay\s+adjustment|coupon|credit)\b", re.I)
FEE_RE = re.compile(r"\b(?:36415|venipuncture|blood\s+draw|draw\s+fee|phlebotomy|collection\s+fee|specimen\s+(?:collection|handling)|requisition\s+fee|physician\s+(?:order|review|oversight)?\s*fee|order\s+fee|facility\s+fee)\b", re.I)

ALIAS_RULES = [
    (re.compile(r"\b(?:1,25[- ]?dihydroxy|calcitriol|active\s+vitamin\s*d|82652)\b", re.I), "calcitriol-active-vitamin-d"),
    (re.compile(r"\b(?:25[- ]?(?:oh|hydroxy)|vitamin\s*d(?:\s*,?\s*total)?|vit\s*d\b|82306)\b", re.I), "vitamin-d"),
    (re.compile(r"\b(?:magnesium\s*,?\s*rbc|rbc\s+magnesium)\b", re.I), "magnesium-rbc"),
    (re.compile(r"\b(?:magnesium\s*,?\s*serum|serum\s+magnesium|\bmagnesium\b|83735)\b", re.I), "magnesium-serum"),
    (re.compile(r"\b(?:apo\s*-?\s*b|apolipoprotein\s*b|82172)\b", re.I), "apob"),
    (re.compile(r"\b(?:lp\s*\(\s*a\s*\)|lipoprotein\s*\(\s*a\s*\)|83695)\b", re.I), "lpa"),
    (re.compile(r"\b(?:hs[- ]?crp|high[- ]?sensitivity\s+crp|cardiac\s+crp|86141)\b", re.I), "hs-crp"),
    (re.compile(r"\b(?:homocysteine|83090)\b", re.I), "homocysteine"),
    (re.compile(r"\b(?:lipid\s+panel|cholesterol\s+panel|80061)\b", re.I), "lipid-panel"),
    (re.compile(r"\b(?:comprehensive\s+metabolic|cmp(?:-?14)?|chem[- ]?14|80053)\b", re.I), "cmp"),
    (re.compile(r"\b(?:basic\s+metabolic|bmp(?:-?[78])?|80048)\b", re.I), "bmp"),
    (re.compile(r"\b(?:complete\s+blood\s+count|cbc(?:\s*(?:w\/|with|without|\/)\s*diff(?:erential)?)?|85025|85027)\b", re.I), "cbc"),
    (re.compile(r"\b(?:hemoglobin\s*a1c|hgb\s*a1c|hba1c|a1c\b|83036)\b", re.I), "hba1c"),
    (re.compile(r"\b(?:fasting\s+insulin|\binsulin\b|83525)\b", re.I), "fasting-insulin"),
    (re.compile(r"\b(?:tpo\s+antibod|thyroid\s+peroxidase|86376)\b", re.I), "tpo-antibodies"),
    (re.compile(r"\b(?:free\s*t3|ft3\b|84481)\b", re.I), "free-t3"),
    (re.compile(r"\b(?:free\s*t4|ft4\b|84439)\b", re.I), "free-t4"),
    (re.compile(r"\b(?:tsh\b|thyroid\s+stimulating|84443)\b", re.I), "tsh"),
    (re.compile(r"\b(?:free\s+(?:&|\+|and)?\s*(?:total\s+)?testosterone|testosterone\s*,?\s*free|free\s*t\b|84402)\b", re.I), "free-testosterone"),
    (re.compile(r"\b(?:total\s+testosterone|testosterone\s*,?\s*total|\btestosterone\b|84403)\b", re.I), "total-testosterone"),
    (re.compile(r"\b(?:estradiol|\be2\b|82670)\b", re.I), "estradiol"),
    (re.compile(r"\b(?:shbg\b|sex\s+hormone\s+binding|84270)\b", re.I), "shbg"),
    (re.compile(r"\b(?:psa\b|prostate\s+specific\s+antigen|84153)\b", re.I), "psa"),
    (re.compile(r"\b(?:ferritin|82728)\b", re.I), "ferritin"),
    (re.compile(r"\b(?:iron\s*(?:&|\+|and|\/)\s*tibc|iron\s+panel|83540)\b", re.I), "iron-tibc"),
    (re.compile(r"\b(?:vitamin\s*b[- ]?12|vit\s*b12|cobalamin|82607)\b", re.I), "vitamin-b12"),
    (re.compile(r"\b(?:folate|folic\s+acid|82746)\b", re.I), "folate"),
    (re.compile(r"\b(?:uric\s+acid|84550)\b", re.I), "uric-acid"),
]


def extract_amounts(line: str):
    out = []
    pat = re.compile(r"(\(\s*\$?\s*\d{1,4}(?:,\d{3})*(?:\.\d{1,2})?\s*\)|-\$\d{1,4}(?:,\d{3})*(?:\.\d{1,2})?|\$\s*\d{1,4}(?:,\d{3})*(?:\.\d{1,2})?|(?:^|[\s\t|:-])(\d{1,4}\.\d{2})(?=$|\s))")
    for m in pat.finditer(line):
        raw = m.group(0).strip()
        neg = raw.startswith("(") or raw.startswith("-$")
        val = float(re.sub(r"[^0-9.]", "", raw))
        out.append((round(val, 2), neg))
    return out


def load_data():
    providers = {}
    with open(PROVIDERS_CSV, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            providers[row["slug"]] = {
                "slug": row["slug"],
                "name": row["name"],
                "kind": row["kind"],
                "lab_network": row["lab_network"],
                "order_fee_usd": float(row["order_fee_usd"] or 0),
                "waived_over": float(row["order_fee_waived_over_usd"]) if row.get("order_fee_waived_over_usd") else None,
                "ny_nj_surcharge": float(row["ny_nj_surcharge_usd"] or 0),
                "unavailable": set(s for s in (row.get("unavailable_states") or "").split("|") if s),
                "url": row["url"],
            }

    quotes_by_slug = defaultdict(dict)
    slug_by_cpt = {}
    name_by_slug = {}
    with open(PRICES_CSV, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            slug = row["biomarker_slug"]
            name_by_slug[slug] = row["biomarker_name"]
            if row.get("cpt_code") and row["cpt_code"] not in slug_by_cpt:
                slug_by_cpt[row["cpt_code"]] = slug
            quotes_by_slug[slug][row["provider_slug"]] = {
                "product_name": row["product_name"],
                "base_price_usd": float(row["base_price_usd"]),
            }

    medicare_by_cpt = {}
    with open(CPT_CSV, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            medicare_by_cpt[row["cpt_code"]] = float(row["cms_medicare_limit_usd"])

    return providers, quotes_by_slug, slug_by_cpt, name_by_slug, medicare_by_cpt


def audit_quote(raw_text: str, state: str, allow_at_home: bool, include_memberships: bool):
    providers, quotes_by_slug, slug_by_cpt, name_by_slug, medicare_by_cpt = load_data()
    state = state.strip().upper()
    matched, unmatched, fees, discounts = [], [], [], []
    stated_total = None
    ignored = 0

    for line in (l.strip() for l in raw_text.splitlines() if l.strip()):
        if SUMMARY_TOTAL_RE.match(line):
            amts = extract_amounts(line)
            if amts and "subtotal" not in line.lower():
                stated_total = amts[-1][0]
            continue
        if any(r.search(line) for r in PII_OR_HEADER_RES):
            ignored += 1
            continue

        amts = extract_amounts(line)
        price, is_neg = amts[-1] if amts else (None, False)
        cpts = re.findall(r"\b(?:36415|8\d{4})\b", line)
        cpt = cpts[0] if cpts else None
        clean_label = re.sub(r"\(\s*\$?\s*\d{1,4}(?:,\d{3})*(?:\.\d{1,2})?\s*\)|-?\$\s*\d{1,4}(?:,\d{3})*(?:\.\d{1,2})?", "", line).strip(" -:\t|")

        if DISCOUNT_RE.search(clean_label) or (is_neg and not cpt):
            discounts.append((clean_label, abs(price or 0.0)))
            continue
        if cpt == "36415" or FEE_RE.search(clean_label):
            fees.append((clean_label, price or 0.0))
            continue

        # Distinct clinical exclusions (never conflate Total T3/T4 with Free T3/T4)
        if cpt in ("84480", "84436") or re.search(r"\btotal\s*t[34]\b", clean_label, re.I):
            unmatched.append((clean_label, cpt, price, "Total T3/T4 is distinct from Free T3/T4 (held out)."))
            continue

        slug = slug_by_cpt.get(cpt) if cpt else None
        if cpt == "83735" and re.search(r"\brbc\b", clean_label, re.I):
            slug = "magnesium-rbc"
        if not slug:
            for pat, target in ALIAS_RULES:
                if pat.search(clean_label) and target in quotes_by_slug:
                    slug = target
                    break

        if not slug:
            if price is not None or cpt:
                unmatched.append((clean_label, cpt, price, "Not in standard 72-test self-pay catalog (held out)."))
            else:
                ignored += 1
            continue

        assay_flags = []
        if re.search(r"\b(?:lc\s*/?\s*ms|ultrasensitive|sensitive)\b", clean_label, re.I) and slug in ("estradiol", "total-testosterone", "free-testosterone"):
            assay_flags.append("Requires LC/MS-MS or sensitive assay confirmation")
        if re.search(r"\b(?:equilibrium\s+dialysis|ultrafiltration)\b", clean_label, re.I) and slug == "free-testosterone":
            assay_flags.append("Requires Equilibrium Dialysis Free T confirmation")

        matched.append({
            "label": clean_label,
            "cpt": cpt,
            "slug": slug,
            "name": name_by_slug.get(slug, slug),
            "price": price,
            "assay_flags": assay_flags,
        })

    matched_sub = round(sum(m["price"] or 0.0 for m in matched), 2)
    unmatched_sub = round(sum(u[2] or 0.0 for u in unmatched), 2)
    fee_sub = round(sum(f[1] for f in fees), 2)
    disc_sub = round(sum(d[1] for d in discounts), 2)
    computed_total = round(max(0.0, matched_sub + unmatched_sub + fee_sub - disc_sub), 2)
    quote_total = computed_total if computed_total > 0 else stated_total

    seen_cpts = {m["cpt"] for m in matched if m["cpt"] in medicare_by_cpt}
    medicare_total = round(sum(medicare_by_cpt[c] for c in seen_cpts) + (VENIPUNCTURE_MEDICARE_USD if seen_cpts else 0.0), 2)

    print(f"=== Unfinity Private Offline Lab Quote Audit ({state}) ===")
    print(f"Parsed locally (0 bytes uploaded): {len(matched)} matched tests, {len(unmatched)} held-out tests, {len(fees)} fees, {ignored} header/ID lines ignored.")
    if quote_total is not None:
        ratio = f" ({quote_total / medicare_total:.1f}x Medicare)" if medicare_total > 0 and not unmatched else ""
        print(f"Your quote all-in: ${quote_total:.2f}{ratio} | CMS Medicare CLFS floor: ${medicare_total:.2f}")

    if unmatched:
        print("\n[!] HELD-OUT ITEMS (excluded so no partial total misleads you):")
        for lbl, cpt, pr, reason in unmatched:
            pstr = f" (${pr:.2f})" if pr is not None else ""
            print(f"  - {lbl}{f' [CPT {cpt}]' if cpt else ''}{pstr}: {reason}")

    req_slugs = list(dict.fromkeys(m["slug"] for m in matched))
    genuine, verify, higher, incomplete, traps = [], [], [], [], []

    for pslug, prov in providers.items():
        if state in prov["unavailable"]:
            continue
        is_at_home = "at-home" in prov["lab_network"].lower() or "mail-in" in prov["lab_network"].lower()
        is_membership = prov["kind"] == "membership"
        if is_membership and not include_memberships:
            continue

        covered = []
        missing = []
        subtotal = 0.0
        assay_notes = []
        bait = None

        for m in matched:
            q = quotes_by_slug[m["slug"]].get(pslug)
            if not q:
                missing.append(m["name"])
                continue
            covered.append((m["name"], q["product_name"], q["base_price_usd"]))
            subtotal += q["base_price_usd"]
            if m["price"] is not None and m["price"] - q["base_price_usd"] >= 3.0:
                diff = m["price"] - q["base_price_usd"]
                if not bait or diff > bait[3]:
                    bait = (m["name"], q["base_price_usd"], m["price"], diff)
            for af in m["assay_flags"]:
                if not re.search(r"lc\s*/?\s*ms|sensitive|dialysis", q["product_name"], re.I):
                    assay_notes.append(f"{m['name']}: {af} (SKU: {q['product_name']})")

        if not covered:
            continue

        fee = prov["order_fee_usd"]
        if prov["waived_over"] and subtotal >= prov["waived_over"]:
            fee = 0.0
        surcharge = prov["ny_nj_surcharge"] if state in ("NY", "NJ") else 0.0
        total = round(subtotal + fee + surcharge, 2)

        entry = (total, prov, covered, missing, fee, surcharge, assay_notes)
        if missing or unmatched:
            incomplete.append(entry)
            if bait:
                miss_list = missing + [u[0] for u in unmatched]
                traps.append(f"{prov['name']} prices {bait[0]} at ${bait[1]:.2f} (below your ${bait[2]:.2f} line), but its ${total:.2f} total omits {', '.join(miss_list)}.")
        elif (is_at_home and not allow_at_home) or assay_notes:
            verify.append(entry)
        elif quote_total is not None and total >= quote_total:
            higher.append(entry)
            if bait:
                traps.append(f"{prov['name']} prices {bait[0]} at ${bait[1]:.2f} (below your ${bait[2]:.2f} line), but with all {len(req_slugs)} tests and its ${fee:.2f} fee the complete order is ${total:.2f} (+${total - quote_total:.2f} more than your quote).")
        else:
            genuine.append(entry)

    genuine.sort(key=lambda x: x[0])
    verify.sort(key=lambda x: x[0])
    higher.sort(key=lambda x: x[0])

    if traps:
        print("\n[!] SINGLE-TEST PRICE TRAPS CAUGHT:")
        for t in traps[:3]:
            print(f"  - {t}")

    if unmatched:
        print("\nVERDICT: Cannot confirm a complete-order switch because your quote includes uncataloged tests above.")
    elif genuine and quote_total is not None:
        best = genuine[0]
        save = round(quote_total - best[0], 2)
        pct = round((save / quote_total) * 100)
        print(f"\nVERDICT: YES - the exact same complete order costs ${save:.2f} less ({pct}%) in {state} via {best[1]['name']} (${best[0]:.2f} all-in).")
        print("\nGenuine like-for-like complete matches:")
        for total, prov, covered, _, fee, surcharge, _ in genuine[:6]:
            print(f"  - {prov['name']}: ${total:.2f} all-in (fee ${fee:.2f}, saves ${quote_total - total:.2f}) | {prov['url']}")
    elif verify and quote_total is not None:
        print("\nVERDICT: Verify assay or specimen differences before switching:")
        for total, prov, _, _, fee, _, notes in verify[:4]:
            print(f"  - {prov['name']}: ${total:.2f} all-in | {'; '.join(notes) or 'At-home kit (not venous draw)'}")
    elif higher and quote_total is not None:
        best = higher[0]
        print(f"\nVERDICT: KEEP YOUR CURRENT QUOTE - lowest verified like-for-like cash order is {best[1]['name']} at ${best[0]:.2f} (+${best[0] - quote_total:.2f} more).")
    else:
        print(f"\nVERDICT: No single direct-access lab covers all {len(req_slugs)} tests in {state}.")

    print("\nInteractive in-browser private quote checker & per-SKU continuation:")
    print("  https://unfinity.co/quote-check")


def main():
    p = argparse.ArgumentParser(description="Unfinity offline private itemized self-pay lab quote auditor")
    p.add_argument("--file", help="Path to local text file containing an itemized self-pay lab quote")
    p.add_argument("--state", default="TX", help="2-letter US state code (default: TX)")
    p.add_argument("--demo", action="store_true", help="Run on the built-in $485 hospital Good Faith Estimate sample")
    p.add_argument("--allow-at-home", action="store_true", help="Allow at-home finger-prick blood spot kits")
    p.add_argument("--include-memberships", action="store_true", help="Include annual lab memberships")
    args = p.parse_args()

    if args.demo:
        raw = DEMO_QUOTE
    elif args.file:
        raw = pathlib.Path(args.file).read_text(encoding="utf-8")
    elif not sys.stdin.isatty():
        raw = sys.stdin.read()
    else:
        p.error("Provide --demo, --file <quote.txt>, or pipe quote text via stdin.")

    audit_quote(raw, args.state, args.allow_at_home, args.include_memberships)


if __name__ == "__main__":
    main()
