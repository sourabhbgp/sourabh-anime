"""Freesound CC0 search (site HTML, generic User-Agent): python fs_search.py "query" [n] [maxdur]"""
import sys, re, urllib.request, urllib.parse, html
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12; mx = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
url = "https://freesound.org/search/?" + urllib.parse.urlencode({"q": q, "f": 'license:"Creative Commons 0"'})
t = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA})).read().decode()
k = 0
for blk in t.split('data-sound-id="')[1:]:
    g = lambda a: (re.search(a + r'="([^"]*)"', blk) or [None, ""])[1]
    d = float(g("data-duration") or 0)
    if d > mx: continue
    print(blk.split('"')[0], f'{d:6.1f}s', g("data-username"), "|", html.unescape(g("data-title")), "|", g("data-mp3").replace("-lq.mp3", "-hq.mp3"), "dl", g("data-num-downloads"))
    k += 1
    if k >= n: break
