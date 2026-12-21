"""Pitch / level every 60 ms with the word under it. bash ../s6/run.sh contour.py names..."""
import sys, json, numpy as np
from meas import *
for n in sys.argv[1:]:
    sp = O[n[4:]] if n.startswith("old-") else spec(n); r = look(*sp); S = r["S"]; p = S.to_pitch_ac(time_step=.01, pitch_floor=70, pitch_ceiling=500); t = p.xs()+r["a0"]; F = p.selected_array["frequency"]; I = S.to_intensity(100, .01)
    try: W = json.load(open(sp[0]+".words.json"))
    except FileNotFoundError: W = []
    out, last = "", None
    for q in np.arange(r["a"], r["b"], .06):
        j = (t >= q)&(t < q+.06)&(F > 0); w = next((x[0] for x in W if x[1] <= q+.03 < x[2]), "")
        if w != last: out += f" <{w}>"; last = w
        out += f" {np.median(F[j]):.0f}" if j.sum() > 1 else " --"
    print(n, f"{r['a']:.2f}-{r['b']:.2f}", out)
