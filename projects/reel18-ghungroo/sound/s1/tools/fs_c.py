"""Freesound helper (public pages, no API key). search: CC0-filtered text search, prints id, duration, title, author.
get: downloads the HQ preview into src/fs-<id>.mp3 (+ 48 kHz wav), reads the licence off the sound page, appends a row to
src/sources.json. Usage: fs.py search "query" | fs.py get ID [ID ...]"""
import json, os, re, subprocess, sys, urllib.parse, urllib.request
UA = {"User-Agent": "Mozilla/5.0"}
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, "..", "src"); os.makedirs(SRC, exist_ok=True)
def get(url): return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode("utf8", "replace")
def page(sid):
    h = get(f"https://freesound.org/s/{sid}/")
    t = re.search(r'og:audio:title" content="([^"]*)"', h); a = re.search(r'og:audio:artist" content="([^"]*)"', h)
    mp3 = re.search(r'data-mp3="([^"]*)"', h); d = re.search(r'duration="([\d.]+)"', h)
    lic = "CC0" if "publicdomain/zero" in h else ("CC BY" if "licenses/by/" in h else ("CC BY-NC" if "licenses/by-nc" in h else "OTHER"))
    return dict(id=sid, title=t.group(1) if t else "?", author=a.group(1) if a else "?", url=f"https://freesound.org/s/{sid}/",
                licence=lic, dur=float(d.group(1)) if d else None, mp3=mp3.group(1).replace("-lq", "-hq") if mp3 else None)
if sys.argv[1] == "search":
    q = urllib.parse.quote_plus(sys.argv[2])
    flt = "" if os.environ.get("ANY") else "&f=license:%22Creative+Commons+0%22"; h = get(f"https://freesound.org/search/?q={q}{flt}")
    ids = []
    for m in re.finditer(r'href="/people/([^"/]*)/sounds/(\d+)/"', h):
        if m.group(2) not in [i for i, _ in ids]: ids.append((m.group(2), m.group(1)))
    for sid, who in ids[:int(sys.argv[3]) if len(sys.argv) > 3 else 12]:
        try: p = page(sid); print(f"{sid:>7} {p['dur'] or 0:6.1f}s {p['licence']:5s} {p['title'][:70]} ({who})")
        except Exception as e: print(sid, "err", e)
elif sys.argv[1] == "get":
    db = os.path.join(SRC, "sources-c.json"); rows = json.load(open(db)) if os.path.exists(db) else {}
    for sid in sys.argv[2:]:
        p = page(sid)
        if p["licence"] not in ("CC0", "CC BY"): print(sid, "NOT CC0:", p["licence"], p["title"]); continue
        mp3 = os.path.join(SRC, f"fs-{sid}.mp3"); open(mp3, "wb").write(urllib.request.urlopen(urllib.request.Request(p["mp3"], headers=UA)).read())
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ar", "48000", mp3[:-4] + ".wav"], check=True)
        rows[sid] = {k: v for k, v in p.items() if k != "mp3"}; print(sid, p["dur"], p["licence"], p["title"], "by", p["author"])
    json.dump(rows, open(db, "w"), indent=1)
