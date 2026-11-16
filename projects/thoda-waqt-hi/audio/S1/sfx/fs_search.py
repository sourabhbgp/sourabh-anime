"""Freesound web search, CC0 only. Prints: id user | duration | title | lq preview url. Usage: fs_search.py "query" [n]"""
import re, sys, urllib.request, urllib.parse, html
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
url = "https://freesound.org/search/?" + urllib.parse.urlencode({"q": q, "f": 'license:"Creative Commons 0"'})
page = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (generic audio client)"})).read().decode()
done = set()
for m in re.finditer(r'(https://cdn\.freesound\.org/previews/\d+/(\d+)_(\d+)-lq\.mp3)', page):
    u, sid, uid = m.groups()
    if sid in done: continue
    done.add(sid)
    win = page[m.start(): m.start() + 6000]
    t = re.search(r'/sounds/' + sid + r'/"[^>]*>\s*([^<]+?)\s*<', page)
    d = re.search(r'data-duration="([\d.]+)"', page[max(0, m.start()-2000): m.start()+2000])
    print(f"{sid}_{uid} | {float(d.group(1)) if d else 0:6.1f}s | {html.unescape(t.group(1)) if t else '?'} | {u}")
    if len(done) >= n: break
