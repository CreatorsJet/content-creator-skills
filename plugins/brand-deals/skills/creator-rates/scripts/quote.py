#!/usr/bin/env python3
"""Build a line-item quote for a creator brand deal.

Example:
  python quote.py --item "Instagram Reel" 600 --item "Story x3" 250 \
    --usage-months 3 --exclusivity-months 2 --exclusivity-rate 0.15 \
    --raw --bundle-discount 0.10 --currency USD

Creation = sum of item prices. Usage, exclusivity and raw footage are computed
on the creation fee. The bundle discount applies to the subtotal. Rates are
editable rules of thumb, not market data.
"""
import argparse
import sys


def money(value, currency):
    symbols = {"USD": "$", "EUR": "€", "GBP": "£", "CAD": "CA$", "AUD": "A$"}
    sym = symbols.get(currency.upper())
    sign = "-" if value < 0 else ""
    amount = f"{abs(value):,.0f}"
    return f"{sign}{sym}{amount}" if sym else f"{sign}{amount} {currency.upper()}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--item", nargs=2, action="append", metavar=("NAME", "PRICE"), required=True,
                    help="deliverable and its creation price; repeat for each deliverable")
    ap.add_argument("--usage-months", type=int, default=0, help="months of paid usage / whitelisting")
    ap.add_argument("--usage-rate", type=float, default=0.30, help="share of the creation fee per usage month (default 0.30)")
    ap.add_argument("--exclusivity-months", type=int, default=0)
    ap.add_argument("--exclusivity-rate", type=float, default=0.15,
                    help="share of the creation fee per exclusivity month (0.10 narrow ... 0.30 broad)")
    ap.add_argument("--raw", action="store_true", help="include raw footage")
    ap.add_argument("--raw-rate", type=float, default=0.50)
    ap.add_argument("--extra", nargs=2, action="append", metavar=("NAME", "PRICE"), default=[],
                    help="flat extra (rush, revisions, link in bio)")
    ap.add_argument("--bundle-discount", type=float, default=0.0, help="e.g. 0.10 for 10%% off the subtotal")
    ap.add_argument("--currency", default="USD")
    a = ap.parse_args()

    try:
        items = [(name, float(price)) for name, price in a.item]
        extras = [(name, float(price)) for name, price in a.extra]
    except ValueError:
        sys.exit("Prices must be numbers.")
    if any(p < 0 for _, p in items + extras):
        sys.exit("Prices must be positive.")
    if not 0 <= a.bundle_discount < 0.5:
        sys.exit("--bundle-discount should be between 0 and 0.5.")

    creation = sum(p for _, p in items)
    rows = [(f"Creation: {n}", p) for n, p in items]
    if a.usage_months:
        rows.append((f"Paid usage / whitelisting: {a.usage_months} mo × {a.usage_rate:.0%}",
                     creation * a.usage_rate * a.usage_months))
    if a.exclusivity_months:
        rows.append((f"Exclusivity: {a.exclusivity_months} mo × {a.exclusivity_rate:.0%}",
                     creation * a.exclusivity_rate * a.exclusivity_months))
    if a.raw:
        rows.append((f"Raw footage ({a.raw_rate:.0%})", creation * a.raw_rate))
    rows += [(f"Extra: {n}", p) for n, p in extras]
    subtotal = sum(v for _, v in rows)
    if a.bundle_discount:
        rows.append((f"Bundle discount ({a.bundle_discount:.0%})", -subtotal * a.bundle_discount))
    total = sum(v for _, v in rows)

    print("| Line | Amount |")
    print("|---|---:|")
    for name, value in rows:
        print(f"| {name} | {money(round(value), a.currency)} |")
    print(f"| **Total** | **{money(round(total), a.currency)}** |")


if __name__ == "__main__":
    main()
