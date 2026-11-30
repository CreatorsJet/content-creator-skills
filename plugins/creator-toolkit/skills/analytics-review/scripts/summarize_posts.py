#!/usr/bin/env python3
"""Summarize a creator's post-level analytics CSV.

Usage:
  python summarize_posts.py posts.csv [--metric views] [--top 0.2]

Finds common columns by name (case-insensitive, any language-neutral variants
listed below), then prints medians, rates per 1,000 views, and the top and
bottom share of posts ranked by --metric (default: views) and by engagement
per 1,000 views. Numbers like "12,400", "12.4K" or "1.2M" are understood.
Standard library only.
"""
import argparse
import csv
import re
import statistics
import sys

ALIASES = {
    "date": ["date", "published", "publish time", "video publish time", "post time", "posted", "created"],
    "title": ["title", "video title", "caption", "description", "post", "name", "content"],
    "views": ["views", "plays", "video views", "impressions", "reach"],
    "likes": ["likes", "like", "reactions"],
    "comments": ["comments", "comment"],
    "shares": ["shares", "share", "sends", "reposts"],
    "saves": ["saves", "save", "favorites", "bookmarks"],
    "follows": ["follows", "followers gained", "new followers", "subscribers", "subscribers gained", "follows gained"],
    "watch_time": ["watch time", "watch time (hours)", "total watch time", "average view duration", "avg watch time"],
}

NUM = re.compile(r"^\s*([-+]?[\d.,]+)\s*([kKmM]?)\s*%?\s*$")


def parse_num(raw):
    if raw is None:
        return None
    s = str(raw).strip().replace(" ", "").replace(" ", "")
    if not s:
        return None
    m = NUM.match(s)
    if not m:
        return None
    number, suffix = m.groups()
    if number.count(",") and number.count("."):
        number = number.replace(",", "")
    elif number.count(",") == 1 and len(number.split(",")[1]) != 3:
        number = number.replace(",", ".")
    else:
        number = number.replace(",", "")
    try:
        value = float(number)
    except ValueError:
        return None
    return value * {"k": 1e3, "m": 1e6}.get(suffix.lower(), 1)


def map_columns(header):
    found = {}
    lowered = {h: h.strip().lower() for h in header}
    for key, names in ALIASES.items():
        for h, low in lowered.items():
            if low in names and key not in found:
                found[key] = h
    for key, names in ALIASES.items():  # loose match second
        if key in found:
            continue
        for h, low in lowered.items():
            if h in found.values():
                continue
            if any(n in low for n in names):
                found[key] = h
                break
    return found


def fmt(x):
    if x is None:
        return "-"
    if abs(x) >= 1000:
        return f"{x:,.0f}"
    return f"{x:.1f}" if x % 1 else f"{x:.0f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--metric", default="views", help="column key to rank by (default views)")
    ap.add_argument("--top", type=float, default=0.2, help="share of posts in top/bottom groups (default 0.2)")
    a = ap.parse_args()

    with open(a.path, encoding="utf-8-sig", newline="") as fh:
        sample = fh.read(4096)
        fh.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        except csv.Error:
            dialect = csv.excel
        rows = list(csv.DictReader(fh, dialect=dialect))
    if not rows:
        sys.exit("The CSV has no rows.")
    cols = map_columns(rows[0].keys())
    print("Columns found: " + ", ".join(f"{k}={v!r}" for k, v in cols.items()))
    if "views" not in cols:
        sys.exit("No views column found. Rename the views column to 'views' and run again.")

    metrics = [k for k in ("views", "likes", "comments", "shares", "saves", "follows", "watch_time") if k in cols]
    posts = []
    for r in rows:
        p = {"date": r.get(cols.get("date", ""), ""), "title": (r.get(cols.get("title", ""), "") or "")[:60]}
        for k in metrics:
            p[k] = parse_num(r.get(cols[k]))
        if p["views"] and p["views"] > 0:
            posts.append(p)
    # Drop YouTube-style "Total" rows
    posts = [p for p in posts
             if str(p["title"]).strip().lower() not in ("total", "totals")
             and str(p["date"]).strip().lower() not in ("total", "totals")]
    n = len(posts)
    if n == 0:
        sys.exit("No rows with views > 0.")
    print(f"Posts with views: {n}" + ("  (fewer than 15: treat patterns as signals to test)" if n < 15 else ""))

    eng_keys = [k for k in ("likes", "comments", "shares", "saves") if k in metrics]
    for p in posts:
        for k in metrics:
            if k != "views" and p.get(k) is not None:
                p[f"{k}_per_1k"] = p[k] / p["views"] * 1000
        eng = sum(p[k] for k in eng_keys if p.get(k) is not None)
        p["eng_per_1k"] = eng / p["views"] * 1000 if eng_keys else None

    print("\n| Metric | Median | Median per 1K views |")
    print("|---|---:|---:|")
    for k in metrics:
        vals = [p[k] for p in posts if p.get(k) is not None]
        per = [p[f"{k}_per_1k"] for p in posts if p.get(f"{k}_per_1k") is not None]
        print(f"| {k} | {fmt(statistics.median(vals)) if vals else '-'} | {fmt(statistics.median(per)) if per else '-'} |")
    if eng_keys:
        e = [p["eng_per_1k"] for p in posts if p["eng_per_1k"] is not None]
        print(f"| engagement ({'+'.join(eng_keys)}) | | {fmt(statistics.median(e))} |")

    rank_key = a.metric if a.metric in metrics else "views"
    if a.metric not in metrics:
        print(f"\n(--metric {a.metric!r} not found; ranking by views)")
    k_n = max(1, round(n * a.top))

    def table(title, items):
        print(f"\n### {title}")
        print("| Date | Title | Views | " + " | ".join(f"{k}/1K" for k in eng_keys + (["follows"] if "follows" in metrics else [])) + " |")
        print("|---|---|---:|" + "---:|" * (len(eng_keys) + (1 if "follows" in metrics else 0)))
        for p in items:
            per = [fmt(p.get(f"{k}_per_1k")) for k in eng_keys + (["follows"] if "follows" in metrics else [])]
            title_txt = str(p["title"]).replace("|", "/")
            print(f"| {p['date']} | {title_txt} | {fmt(p['views'])} | " + " | ".join(per) + " |")

    ranked = sorted(posts, key=lambda p: p.get(rank_key) or 0, reverse=True)
    table(f"Top {k_n} by {rank_key}", ranked[:k_n])
    table(f"Bottom {k_n} by {rank_key}", ranked[-k_n:])
    if eng_keys:
        by_eng = sorted(posts, key=lambda p: p["eng_per_1k"] or 0, reverse=True)
        table(f"Top {k_n} by engagement per 1K views", by_eng[:k_n])

    med = statistics.median([p["views"] for p in posts])
    outliers = [p for p in posts if p["views"] > 5 * med]
    if outliers:
        print(f"\nOutliers (>5x median views): {len(outliers)} post(s). Judge them separately; they distort averages.")


if __name__ == "__main__":
    main()
