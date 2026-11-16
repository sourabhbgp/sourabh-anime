"""Freesound CC0 search (site HTML, generic User-Agent): python3 fs_search.py "query" [n]
Prints id, author, title, duration, preview url."""
import re, sys, urllib.request, urllib.parse, html
UA = {"User-Agent": "Mozilla/5.0"}
q, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 12
url = "https://freesound.org/search/?" + urllib.parse.urlencode({"q": q, "f": 'license:"Creative Commons 0"'})
h = urllib.request.urlopen(urllib.request.Request(url, headers=UA)).read().decode()
seen = []
for m in re.finditer(r'data-mp3="([^"]+)"', h):
    seg = h[max(0, m.start() - 3000): m.start() + 3000]
    mp3 = m.group(1)
    sid = re.search(r"/(\d+)_(\d+)-", mp3)
    if not sid or sid.group(1) in seen: continue
    seen.append(sid.group(1))
    t = re.search(r'data-title="([^"]*)"', seg) or re.search(r'title="([^"]{3,120})"', seg)
    d = re.search(r'data-duration="([\d.]+)"', seg)
    print(sid.group(1), sid.group(2), "|", html.unescape(t.group(1)) if t else "?", "|", d.group(1)[:5] if d else "?", "|", mp3.replace("-lq.mp3", "-hq.mp3"))
    if len(seen) >= n: break
