#!/usr/bin/env python3
"""Live Instagram numbers for @sourabh.anime from Meta's official API (read-only, saves nothing).

  reels                     every reel: all metrics + derived rates (markdown table)
  account [--days N]        account numbers per UTC day, last N days (default 14, max 89)
  audience                  age, gender, country, city shares; hours followers are online (IST)
  comments CODE_OR_URL      one reel's comments as JSON (for Claude to read; Devanagari, never shown raw)
  raw PATH [key=value ...]  any other Graph API GET, printed as JSON

The reel skill's "how to read" lives in .claude/skills/reel-analytics/SKILL.md. Stdlib only.
"""

import argparse
import datetime as dt
import json
import os
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ig_api as api  # noqa: E402

UTC = dt.timezone.utc
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
DAY = dt.timedelta(days=1)

# Posted reels: shortcode -> (name, length in seconds of the posted MP4). Add a line after each post.
REELS = {
    "Dd1YqObzf8E": ("R1 fridge", 42.7),
    "Dd4Av1eB_ID": ("R2 AC 16", 68.4),
    "Dd6VjCxPx7D": ("R3 fridge remake", 79.7),
    "DeCEQO_u4qh": ("R4 birthday p1", 140.8),
    "DeO4Y9MNYS-": ("R4 birthday p2", 131.2),
    "DebxpeVD1oh": ("R5 kurta", 64.0),
    "De1Ztc8NJf2": ("R6 agli diwali", 122.0),
    "DfHvknKOuh_": ("R7 nani ghost TRIAL", 155.0),
    "DfZg3n7Mp2G": ("R9 anjaan aadmi", 29.6),
    "DfhYOhANsIk": ("R8 totli zabaan", 149.7),
    "Df4VH8itQuh": ("R10 time heals TRIAL", 139.9),
    "DgPRg6eNMK4": ("CS01 naya boss TRIAL", 45.9),
}
REEL_METRICS = ["views", "reach", "likes", "comments", "shares", "saved", "total_interactions", "reposts",
                "ig_reels_avg_watch_time", "ig_reels_video_view_total_time", "reels_skip_rate", "total_views"]
DAY_TOTALS = ["accounts_engaged", "likes", "comments", "saves", "shares", "reposts", "profile_views",
              "website_clicks"]


def insights(path, token, metrics, **params):
    """{metric: value or {"total", "by"}}. A failed batch is retried one metric at a time."""
    def parse(resp):
        out = {}
        for m in resp.get("data", []):
            tv = m.get("total_value")
            if tv is not None:
                res = (tv.get("breakdowns") or [{}])[0].get("results")
                if res:
                    out[m["name"]] = {"total": tv.get("value"),
                                      "by": {"|".join(r["dimension_values"]): r["value"] for r in res}}
                elif "value" in tv:
                    out[m["name"]] = tv["value"]
            elif m.get("values"):
                out[m["name"]] = m["values"] if len(m["values"]) > 1 else m["values"][0]["value"]
        return out

    try:
        return parse(api.get(path, token, metric=",".join(metrics), **params))
    except api.GraphError:
        out = {}
        for m in metrics:
            try:
                out.update(parse(api.get(path, token, retries=1, metric=m, **params)))
            except api.GraphError:
                pass
        return out


def fmt(v, d=0):
    return "" if v is None else f"{v:,.{d}f}"


def per(part, whole, k=1000):
    return part * k / whole if isinstance(part, (int, float)) and whole else None


def cmd_reels(env, token, args):
    now = dt.datetime.now(UTC)
    media = api.get(f"{env['IG_USER_ID']}/media", token, limit=100,
                    fields="id,shortcode,timestamp,media_product_type").get("data", [])
    cols = ["Reel", "Posted", "Age h", "Views", "Reach", "Skip %", "Avg watch s", "Completion %", "Views/reach",
            "Shares/1k", "Saves/1k", "Likes/1k", "Comments/1k", "Reposts/1k"]
    print("| " + " | ".join(cols) + " |\n|" + "---|" * len(cols))
    for m in sorted((x for x in media if x.get("media_product_type") == "REELS"), key=lambda x: x["timestamp"]):
        i = insights(f"{m['id']}/insights", token, REEL_METRICS)
        name, length = REELS.get(m["shortcode"], (m["shortcode"], None))
        age = (now - dt.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")).total_seconds() / 3600
        reach, avg = i.get("reach"), i.get("ig_reels_avg_watch_time")
        avg_s = avg / 1000 if isinstance(avg, (int, float)) else None
        row = [name + (" *" if age < 48 else ""), m["timestamp"][:10], fmt(age), fmt(i.get("views")), fmt(reach),
               fmt(i.get("reels_skip_rate"), 1), fmt(avg_s, 1), fmt(per(avg_s, length, 100)),
               fmt(per(i.get("views"), reach, 1), 2)]
        row += [fmt(per(i.get(k), reach), 1) for k in ["shares", "saved", "likes", "comments", "reposts"]]
        print("| " + " | ".join(row) + " |")
        if args.json:
            print(json.dumps({"shortcode": m["shortcode"], **i}))
    print("\n* under 48 h old: numbers still moving. Empty cell = API returned nothing yet, not 0.")


def cmd_account(env, token, args):
    path = f"{env['IG_USER_ID']}/insights"
    today = dt.datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
    cols = ["UTC day", "Views", "Non-follower %", "Reach", "Engaged", "Profile views", "Follows", "Unfollows",
            "Shares", "Saves", "Reposts"]
    print("| " + " | ".join(cols) + " |\n|" + "---|" * len(cols))
    for k in range(args.days, -1, -1):
        d = today - k * DAY
        w = dict(period="day", metric_type="total_value", since=int(d.timestamp()), until=int((d + DAY).timestamp()))
        t = insights(path, token, DAY_TOTALS, **w)
        v = insights(path, token, ["views"], breakdown="follow_type", **w).get("views") or {}
        r = insights(path, token, ["reach"], breakdown="follow_type", **w).get("reach") or {}
        f = (insights(path, token, ["follows_and_unfollows"], breakdown="follow_type", **w)
             .get("follows_and_unfollows") or {}).get("by", {})
        by = v.get("by", {}) if isinstance(v, dict) else {}
        print("| " + " | ".join([str(d.date()) + (" (so far)" if k == 0 else ""), fmt(v.get("total")),
                                 fmt(per(by.get("NON_FOLLOWER"), sum(by.values()), 100), 1), fmt(r.get("total")),
                                 fmt(t.get("accounts_engaged")), fmt(t.get("profile_views")),
                                 fmt(f.get("FOLLOWER")), fmt(f.get("NON_FOLLOWER")), fmt(t.get("shares")),
                                 fmt(t.get("saves")), fmt(t.get("reposts"))]) + " |")
    print("\nEmpty Follows/Unfollows on the last 2 days = Meta lag (about 48 h), filled later.")


def cmd_audience(env, token, args):
    path = f"{env['IG_USER_ID']}/insights"
    acct = api.get(env["IG_USER_ID"], token, fields="followers_count,media_count")
    print(f"{acct.get('followers_count', 0):,} followers. Shares of the people Meta could profile (top 45 per table).\n")
    for metric in ["follower_demographics", "reached_audience_demographics", "engaged_audience_demographics"]:
        for bd in ["age", "gender", "country", "city"]:
            got = insights(path, token, [metric], period="lifetime", metric_type="total_value",
                           timeframe="this_month", breakdown=bd).get(metric)
            label = f"{metric.replace('_demographics', '')} {bd} (30 d)"
            if not got:
                print(f"- {label}: not returned")
                continue
            total = sum(got["by"].values())
            top = sorted(got["by"].items(), key=lambda kv: -kv[1])[:8]
            print(f"- {label}, n={total:,}: " + ", ".join(f"{k} {v * 100 / total:.0f}%" for k, v in top))
    pt = ZoneInfo("America/Los_Angeles")  # online_followers hour keys are Pacific time
    day = (dt.datetime.now(pt) - 2 * DAY).replace(hour=0, minute=0, second=0, microsecond=0)
    hours = insights(path, token, ["online_followers"], period="lifetime", since=int(day.timestamp()),
                     until=int((day + DAY).timestamp())).get("online_followers")
    if isinstance(hours, list):
        hours = hours[-1].get("value")
    if hours:
        top = sorted(hours, key=lambda h: -hours[h])[:4]
        low = sorted(hours, key=lambda h: hours[h])[:3]
        ist = lambda h: (day + dt.timedelta(hours=int(h))).astimezone(IST).strftime("%H:%M")  # noqa: E731
        print(f"\nFollowers online ({day.date()}): most at {', '.join(ist(h) for h in top)} IST; "
              f"fewest at {', '.join(ist(h) for h in low)} IST")


def cmd_comments(env, token, args):
    mid = api.media_id_from(args.media, env)
    data, after, limit = [], None, 50
    for _ in range(1000):  # every page, not just the first
        params = dict(limit=limit, fields="text,timestamp,like_count,replies{text,timestamp,like_count}")
        if after:
            params["after"] = after
        try:
            page = api.get(f"{mid}/comments", token, **params)
        except api.GraphError as e:
            if e.code == 1 and limit > 10:  # "reduce the amount of data": smaller pages
                limit //= 2
                continue
            raise
        data += page.get("data", [])
        after = page.get("paging", {}).get("cursors", {}).get("after")
        if not page.get("paging", {}).get("next") or not after:
            break
    print(json.dumps(data, ensure_ascii=False, indent=1))


def cmd_raw(env, token, args):
    params = dict(kv.split("=", 1) for kv in args.params)
    print(json.dumps(api.get(args.path.replace("{ig}", env["IG_USER_ID"]), token, **params), indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("reels").add_argument("--json", action="store_true", help="also print every raw metric")
    sub.add_parser("account").add_argument("--days", type=int, default=14)
    sub.add_parser("audience")
    sub.add_parser("comments").add_argument("media")
    p = sub.add_parser("raw")
    p.add_argument("path", help="e.g. {ig}/insights or MEDIA_ID/insights")
    p.add_argument("params", nargs="*")
    args = ap.parse_args()
    if args.cmd == "account" and not 0 <= args.days <= 89:
        api.die("--days must be 0 to 89 (Meta keeps 90 days of account data)")
    env = api.load_env()
    try:
        globals()[f"cmd_{args.cmd}"](env, env["FB_PAGE_TOKEN"], args)
    except api.GraphError as e:
        api.die(f"API error: {e}")


if __name__ == "__main__":
    main()
