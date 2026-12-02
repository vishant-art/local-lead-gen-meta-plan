#!/usr/bin/env python3
"""Two small checks for a Meta plan for brands that sell in stores or by appointment.

  budget   Splits a monthly budget across campaigns and prints the expected result range for
           each from a cost-per-result range you give. Grows the budget month by month.
  overlap  Reads store locations (name, lat, lon) and a radius, and lists every pair of stores
           whose radius circles overlap, so you can watch or merge those ad sets.

Offline, standard library only. No tokens needed.

Examples:
  python3 plan_calc.py budget --plan examples/plan.csv --budget 500000 --months 3 --growth 0.2
  python3 plan_calc.py overlap --stores examples/stores.csv --radius-km 10

plan.csv columns:   campaign, share, cost_low, cost_high, result, source
  share is a fraction of the budget (0.15); cost_low/high are cost per result;
  source says where the cost range came from ("account data 30 days", "first estimate").
stores.csv columns: store, lat, lon
"""
import argparse, csv, math, sys


def money(x):
    return f"{x:,.0f}"


def cmd_budget(a):
    rows = list(csv.DictReader(open(a.plan)))
    if not rows:
        sys.exit("plan file is empty")
    missing = {"campaign", "share", "cost_low", "cost_high"} - set(rows[0])
    if missing:
        sys.exit(f"plan file is missing column(s): {', '.join(sorted(missing))}. "
                 "Needed: campaign, share, cost_low, cost_high, result, source")
    total_share = sum(float(r["share"]) for r in rows)
    if abs(total_share - 1) > 0.001:
        print(f"WARNING: shares add up to {total_share:.3f}, not 1.0. Fix the plan before you show it.\n")
    budget = a.budget
    for month in range(1, a.months + 1):
        print(f"## Month {month}: budget {money(budget)}\n")
        print("| Campaign | Share | Budget | Cost per result | Expected results | Result | Source |")
        print("|---|---|---|---|---|---|---|")
        for r in rows:
            b = budget * float(r["share"])
            lo, hi = float(r["cost_low"]), float(r["cost_high"])
            res = f"{math.floor(b / hi):,}-{math.floor(b / lo):,}" if lo and hi else "-"
            print(f"| {r['campaign']} | {float(r['share']) * 100:g}% | {money(b)} | {money(lo)}-{money(hi)} | {res} | "
                  f"{r.get('result', '')} | {r.get('source', '')} |")
        print(f"\nDaily: about {money(budget / 30)} a day.\n")
        budget *= 1 + a.growth
    print("Expected results are a range: budget / highest cost to budget / lowest cost. Label which ranges are")
    print("first estimates. Do not round a range into one number in the client plan.")


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))


def cmd_overlap(a):
    stores = [(r["store"], float(r["lat"]), float(r["lon"])) for r in csv.DictReader(open(a.stores))]
    r = a.radius_km
    pairs = []
    for i in range(len(stores)):
        for j in range(i + 1, len(stores)):
            d = km(stores[i][1:], stores[j][1:])
            if d < 2 * r:
                # share of one circle covered by the other (equal radii lens area / circle area)
                lens = 2 * r * r * math.acos(d / (2 * r)) - (d / 2) * math.sqrt(4 * r * r - d * d)
                pairs.append((stores[i][0], stores[j][0], d, lens / (math.pi * r * r)))
    print(f"{len(stores)} stores, radius {r:g} km. Overlapping pairs: {len(pairs)}\n")
    if pairs:
        print("| Store A | Store B | Distance km | Area shared |")
        print("|---|---|---|---|")
        for x, y, d, s in sorted(pairs, key=lambda p: -p[3]):
            print(f"| {x} | {y} | {d:.1f} | {s:.0%} |")
        print("\nOverlapping ad sets bid against each other for the same people. Watch cost per result on these")
        print("pairs for 3-7 days; if it rises, merge each pair into one ad set or shrink the radius.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("budget", help="split a budget and print expected result ranges")
    b.add_argument("--plan", required=True)
    b.add_argument("--budget", type=float, required=True, help="first month's total budget")
    b.add_argument("--months", type=int, default=3)
    b.add_argument("--growth", type=float, default=0.0, help="month-on-month budget growth, e.g. 0.2")
    o = sub.add_parser("overlap", help="list store pairs whose radius circles overlap")
    o.add_argument("--stores", required=True)
    o.add_argument("--radius-km", type=float, default=10)
    a = p.parse_args()
    cmd_budget(a) if a.cmd == "budget" else cmd_overlap(a)


if __name__ == "__main__":
    main()
