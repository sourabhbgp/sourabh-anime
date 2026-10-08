#!/usr/bin/env python3
"""Reel numbers for @sourabh.anime from Meta's official API (read-only).

  reel MEDIA_ID_OR_URL [--write]
  recent [N] [--write]          newest N reels (default 4)

Prints a markdown table. --write adds a dated "### Reading N" block at the end
of the Readings section of docs/analytics.md and a row to its Log table; old
readings are never changed. Data can lag up to 48 h; a metric the API does not
return yet shows as empty, never as 0. Stdlib only.
"""

import argparse
import datetime as dt
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ig_api as api  # noqa: E402

ANALYTICS = os.path.join(api.REPO, "docs", "analytics.md")
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
METRICS = ["views", "reach", "likes", "comments", "shares", "saved", "total_interactions",
           "ig_reels_avg_watch_time", "ig_reels_video_view_total_time"]
FIELDS = "id,shortcode,caption,timestamp,permalink,media_product_type"


def metric_values(media_id, token):
    def parse(resp):
        out = {}
        for m in resp.get("data", []):
            vals = m.get("values") or []
            v = vals[0].get("value") if vals else (m.get("total_value") or {}).get("value")
            out[m.get("name")] = v
        return out
    try:
        return parse(api.get(f"{media_id}/insights", token, metric=",".join(METRICS)))
    except api.GraphError:
        out = {}  # one unsupported metric fails the whole call: ask one by one
        for m in METRICS:
            try:
                out.update(parse(api.get(f"{media_id}/insights", token, retries=1, metric=m)))
            except api.GraphError:
                out[m] = None
        return out


def reel_row(media, token):
    vals = metric_values(media["id"], token)
    ts = dt.datetime.strptime(media["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
    caption = (media.get("caption") or "").strip()
    return {"media": media, "vals": vals, "posted": ts.astimezone(IST),
            "age_h": (dt.datetime.now(dt.timezone.utc) - ts).total_seconds() / 3600,
            "first": caption.splitlines()[0] if caption else ""}


def n(v):
    return "" if v is None else f"{v:,}"


def pct(v, views):
    if v is None:
        return ""
    return f"{v:,} ({100 * v / views:.1f}%)" if views else f"{v:,}"


def age(h):
    return f"{h:.0f} h" if h < 48 else f"{h / 24:.1f} days"


def table(rows):
    head = "| | " + " | ".join(f"{r['media'].get('shortcode') or r['media']['id']}" for r in rows) + " |"
    lines = [head, "|---|" + "---|" * len(rows)]

    def add(label, fn):
        lines.append(f"| {label} | " + " | ".join(fn(r) for r in rows) + " |")

    add("Caption first line", lambda r: r["first"][:60].replace("|", "/"))
    add("Posted (IST)", lambda r: r["posted"].strftime("%Y-%m-%d %H:%M"))
    add("Age at reading", lambda r: age(r["age_h"]))
    add("Views", lambda r: n(r["vals"].get("views")))
    add("Reach", lambda r: n(r["vals"].get("reach")))
    for key, label in (("likes", "Likes"), ("shares", "Shares"), ("saved", "Saves"), ("comments", "Comments")):
        add(f"{label} (per view)", lambda r, k=key: pct(r["vals"].get(k), r["vals"].get("views")))
    add("Total interactions", lambda r: n(r["vals"].get("total_interactions")))
    add("Avg watch (s)", lambda r: "" if r["vals"].get("ig_reels_avg_watch_time") is None
        else f"{r['vals']['ig_reels_avg_watch_time'] / 1000:.1f}")
    add("Total watch time (h)", lambda r: "" if r["vals"].get("ig_reels_video_view_total_time") is None
        else f"{r['vals']['ig_reels_video_view_total_time'] / 3_600_000:,.0f}")
    add("Link", lambda r: r["media"].get("permalink", ""))
    return "\n".join(lines)


def notes(rows):
    out = []
    young = [r for r in rows if r["age_h"] < 48]
    if young:
        out.append(f"Under 48 h old ({', '.join(r['media'].get('shortcode', '') for r in young)}): "
                   "numbers can still lag (Meta: up to 48 h).")
    if any(v is None for r in rows for v in r["vals"].values()):
        out.append("Empty cells: the API returned no value yet (not 0).")
    out.append("Source: Graph API v26.0 media insights (avg watch converted from ms; total watch time in hours). "
               "Follows and profile visits per reel are not in the API.")
    return out


def write_reading(rows, followers):
    text = open(ANALYTICS, encoding="utf-8").read()
    nums = [int(x) for x in re.findall(r"^### Reading (\d+):", text, re.M)]
    num = max(nums, default=0) + 1
    now = dt.datetime.now(IST)
    codes = ", ".join(r["media"].get("shortcode") or r["media"]["id"] for r in rows)
    block = (f"### Reading {num}: {now:%Y-%m-%d} about {now.strftime('%-I %p').lower()} IST "
             f"(Graph API, {len(rows)} reel{'s' if len(rows) != 1 else ''})\n\n"
             + table(rows) + "\n\n"
             + f"Account at reading: {followers:,} followers.\n\n"
             + "".join(f"{x}\n\n" for x in notes(rows)))
    marker = "## What we learned so far"
    if marker not in text:
        api.die(f"'{marker}' not found in docs/analytics.md; not writing.")
    text = text.replace(marker, block + marker, 1)
    log_row = f"| {now:%Y-%m-%d} | Reading {num} (Graph API, ig_insights.py): {codes} |\n"
    m = re.search(r"^## Log\n.*?\n(?=\n|\Z)", text, re.S | re.M)
    if not m:
        api.die("Log table not found in docs/analytics.md; reading block written nowhere.")
    end = m.end()
    text = text[:end] + log_row + text[end:]
    with open(ANALYTICS, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"\nWrote Reading {num} and a Log row to docs/analytics.md")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("reel")
    p.add_argument("media")
    p.add_argument("--write", action="store_true")
    p = sub.add_parser("recent")
    p.add_argument("n", nargs="?", type=int, default=4)
    p.add_argument("--write", action="store_true")
    args = ap.parse_args()

    env = api.load_env()
    token = env["FB_PAGE_TOKEN"]
    try:
        if args.cmd == "reel":
            items = [api.get(api.media_id_from(args.media, env), token, fields=FIELDS)]
        else:
            d = api.get(f"{env['IG_USER_ID']}/media", token, fields=FIELDS, limit=max(args.n * 2, 10))
            items = [m for m in d.get("data", []) if m.get("media_product_type") == "REELS"][:args.n]
        rows = [reel_row(m, token) for m in items]
        followers = api.get(env["IG_USER_ID"], token, fields="followers_count").get("followers_count", 0)
    except api.GraphError as e:
        api.die(f"API error: {e}")
    if not rows:
        api.die("No reels found.")
    print(table(rows))
    print()
    for x in notes(rows):
        print(x)
    print(f"Account: {followers:,} followers.")
    if args.write:
        write_reading(rows, followers)


if __name__ == "__main__":
    main()
