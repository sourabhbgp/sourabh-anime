"""cues-s6-r7.json = r6's cues with the new piano; first proves that voices and effects are r6's. bash ../s6/run.sh check_s6_r7.py"""
import json, glob, numpy as np, soundfile as sf
C = json.load(open("../s6-r6/cues-s6-r6.json"))
for f in sorted(glob.glob("stems/*.wav")):
    a, b = sf.read(f)[0], sf.read("../s6-r6/" + f)[0]; e = abs(a - b).max(1) > 1e-7; q = np.flatnonzero(e) / 48000; print(f, "same" if not len(q) else "differs %.2f to %.2f" % (q[0], q[-1]))
C["_"] = C["_"].replace("round 6", "round 7").replace("s6-r6", "s6-r7"); C["music"]["piece"] = "Schubert, Andantino D959 (Pitman). Runs on from scene 5 (20.40 s long now), file 96.84 at 0.00; one hidden step back of 3.50 s at 4.94, under Papa's \"Khud?\" (C sharp chord at file 101.78 > C sharp chord at 98.28); from there as r6: stops dead at 16.75 (file 110.09, on the ringing C sharp chord, just before the home chord)"
json.dump(C, open("cues-s6-r7.json", "w"), indent=1, ensure_ascii=False)
