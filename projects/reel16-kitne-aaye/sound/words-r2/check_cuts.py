"""Finished cuts beside the old line: audible length, pitch, level, words' parts. bash ../s6/run.sh check_cuts.py"""
import glob, sys
from meas import *
for k in O:
    o = None
    for n in [f"old-{k}"] + sorted(os.path.basename(f)[:-4] for f in glob.glob(f"cuts/{k}-*.wav")):
        r = look(f"cuts/{n}.wav", 0, 99); o = o or r; S = r["S"]; seg = []; e = [r["a"]] + [q for g in r["gaps"] if g[1]-g[0] > .25 for q in g] + [r["b"]]
        p = S.to_pitch_ac(time_step=.01, pitch_floor=75, pitch_ceiling=500); t = p.xs(); F = p.selected_array["frequency"]
        for a, b in zip(e[::2], e[1::2]): v = F[(t >= a)&(t <= b)&(F > 0)]; seg.append(f"{a:.2f}-{b:.2f} {np.median(v):.0f} Hz")
        print(f"{n:7} len {r['len']:.2f} ({r['len']-o['len']:+.2f}) f0 {r['f0']:.0f} ({12*np.log2(r['f0']/o['f0']):+.1f}) spread {r['sp']:.1f} voiced {r['voiced']:.2f} hnr {r['hnr']:.1f} LUFS {r['lufs']:.1f} |", " | ".join(seg))
