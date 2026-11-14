#!/usr/bin/env python3
"""Run after `python3 tools/to_wide.py b-s7 s8`: re-aims the inline screen quads, glow polygons and end-card band of
b-s7 and s8 (they sit inline in the composition, so the map's src/place cannot reach them). Idempotent only after to_wide."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); COPY = os.path.abspath(os.path.join(HERE, "../../.."))
D = json.load(open(f"{HERE}/patch_data.json"))
def sub(t, old, new, label, count=1):
    if old not in t: sys.exit(f"patch miss: {label}: {old[:70]}")
    return t.replace(old, new, count)
def mat(t, old_m, new_m, label): return sub(t, old_m, new_m, label)

def b_s7(t):
    # a: game on his monitor
    t = mat(t, "matrix3d(-0.21588753,-0.38792129,0,-0.00037649727,-0.069503549,0.25644208,0,-4.7281326e-05,0,0,1,0,1337,927,0,1)", D["a"]["matrix"], "a")
    t = sub(t, 'style="width:394px;transform:' + D["a"]["matrix"], 'style="width:2133px;transform:' + D["a"]["matrix"], "a w")
    t = sub(t, 'id="b-s7-apan" style="left:-760px"', 'id="b-s7-apan" style="left:0px"', "a pan")
    t = sub(t, 'id="b-s7-afl" style="left:240px"', 'id="b-s7-afl" style="left:1000px"', "a flash")
    t = sub(t, '<div class="et" style="font-size:62px">', '<div class="et" style="font-size:200px;left:0;right:0;text-align:center">', "a elim")
    t = sub(t, "1012,1630 1106,1623 1176,1688 1078,1704", D["a"]["poly"], "a poly")
    t = sub(t, 'cx="1093" cy="1661" rx="170" ry="110"', 'cx="%d" cy="%d" rx="%d" ry="%d"' % tuple(D["a"]["ell"]), "a ell")
    # b: the voice-note phone
    t = mat(t, "matrix3d(0.60328005,-0.18102971,0,-1.3982605e-05,0.27307985,0.35964226,0,-9.2622351e-05,0,0,1,0,291.8875,1280.8625,0,1)", D["b"]["matrix"], "b")
    # c: frozen at the desk, game behind
    t = mat(t, "matrix3d(-0.14785919,-0.33725181,0,-0.00035249412,0.053004808,0.36551282,0,3.6057693e-05,0,0,1,0,1253,830,0,1)", D["c"]["matrix"], "c")
    t = sub(t, 'style="width:586px;transform:' + D["c"]["matrix"], 'style="width:2133px;transform:' + D["c"]["matrix"], "c w")
    t = sub(t, 'id="b-s7-cpan" style="left:-620px"', 'id="b-s7-cpan" style="left:0px"', "c pan")
    t = sub(t, 'id="b-s7-cfl" style="left:380px"', 'id="b-s7-cfl" style="left:1000px"', "c flash")
    t = sub(t, '<div class="et" style="font-size:107px">', '<div class="et" style="font-size:200px;left:0;right:0;text-align:center">', "c elim")
    t = sub(t, "1010,1474 1093,1471 1170,1517 1086,1529", D["c"]["poly"], "c poly")
    t = sub(t, 'cx="1090" cy="1498" rx="170" ry="110"', 'cx="%d" cy="%d" rx="%d" ry="%d"' % tuple(D["c"]["ell"]), "c ell")
    # h: guilt, the dead game
    t = mat(t, "matrix3d(-0.19776431,-0.33805094,0,-0.00035003959,0.0074242398,0.28934343,0,5.0505029e-06,0,0,1,0,1304,850,0,1)", D["h"]["matrix"], "h")
    t = sub(t, 'style="width:524px;transform:' + D["h"]["matrix"], 'style="width:2133px;transform:' + D["h"]["matrix"], "h w")
    t = sub(t, 'id="b-s7-hpan" style="left:-660px"', 'id="b-s7-hpan" style="left:0px"', "h pan")
    t = sub(t, 'id="b-s7-hfl" style="left:340px"', 'id="b-s7-hfl" style="left:1000px"', "h flash")
    t = sub(t, '<div class="et" style="font-size:90px">', '<div class="et" style="font-size:200px;left:0;right:0;text-align:center">', "h elim")
    return t

def s8(t):
    old = "matrix3d(0.052653786,-0.12979268,0,-0.00013059444,-0.016046682,0.27083516,0,-9.1174333e-06,0,0,1,0,1308,850,0,1)"
    t = mat(t, old, D["gu"]["matrix"], "gu")
    t = sub(t, 'style="transform:' + D["gu"]["matrix"], 'style="width:2133px;transform:' + D["gu"]["matrix"], "gu w")
    t = sub(t, 'style="left:-200px"', 'style="left:0px"', "gu img")
    # end card on the left of the 16:9 frame: darken from the left, not a horizontal band
    t = re.sub(r"(\.grad\s*\{[^}]*?background:)[^;]*?;", r"\1 linear-gradient(90deg, rgba(5,6,14,.66) 0%, rgba(5,6,14,.58) 46%, rgba(5,6,14,0) 72%);", t, count=1, flags=re.S)
    return t

for sid, fn in (("b-s7", b_s7), ("s8", s8)):
    p = f"{COPY}/video/wide/{sid}.html"
    t = fn(open(p).read()); open(p, "w").write(t); print("patched", sid)
