#!/usr/bin/env python3
"""
Unfinity Repeat Blood Work Break-Even CLI (CC BY 4.0)
Compare Year-1 intro pricing vs Year-2+ steady-state repeatable cash-pay blood work
(1x, 2x, 3x, 4x, or 6x/year) against Function Health, Superpower, and Mito Health.

Usage:
  python3 scripts/repeat_breakeven.py --protocol trt-quarterly --state TX --draws 4
  python3 scripts/repeat_breakeven.py --tests cbc,cmp,total-testosterone,free-testosterone,estradiol --state NY --draws 4
"""
import argparse, json, urllib.parse, urllib.request

def main():
    p = argparse.ArgumentParser(description="Compare repeat US blood work orders vs annual memberships")
    p.add_argument("--protocol", default="", help="trt-quarterly, thyroid-titration, glp1-metabolic, apob-lipids, iron-vitamin-d, longevity-biannual")
    p.add_argument("--tests", default="", help="Comma-separated biomarker slugs (e.g. cbc,cmp,hba1c,apob)")
    p.add_argument("--state", default="TX", help="2-letter US state code (e.g. TX, CA, NY, NJ, RI)")
    p.add_argument("--draws", type=int, default=4, choices=[1, 2, 3, 4, 6], help="Draws per year")
    args = p.parse_args()

    q = {"state": args.state.upper(), "draws": str(args.draws)}
    if args.protocol:
        q["protocol"] = args.protocol
    if args.tests:
        q["tests"] = args.tests

    url = "https://unfinity.co/api/v1/repeat-schedule?" + urllib.parse.urlencode(q)
    with urllib.request.urlopen(url, timeout=15) as r:
        d = json.loads(r.read().decode())

    print(d.get("verdictHeadline", ""))
    print(d.get("verdictSummary", ""))
    print("\nCadence crossover (Year-2+ steady-state annual total):")
    for row in d.get("crossoverTable", []):
        print(
            f"  {row['label']:8s} | PAYG: {row.get('bestPaygProviderName') or 'n/a'} ${row.get('bestPaygSteadyAnnualUsd')} "
            f"| Function: ${row.get('functionEffectiveAnnualUsd')} (+{row.get('functionUncoveredDraws')} extra) "
            f"| Superpower: ${row.get('superpowerSteadyAnnualUsd')} | Winner: {row['cheapestRouteLabel']}"
        )
    if d.get("introTraps"):
        print("\nIntro-offer & extra-draw traps:")
        for t in d["introTraps"][:3]:
            print(f"  - {t['providerName']}: {t['message']}")

if __name__ == "__main__":
    main()
