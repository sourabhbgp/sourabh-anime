"""Lip sync chart for builder2's on-screen lines (S1, S2): scripts/lipflap.py on the v3b voice stem
(audio/V3/stems-v3b/voice.wav, reel clock), 30 fps, gated to each line (only the face on screen moves), mapped to the
four drawn mouths: 0 closed, 1 slightly parted, 2 open "aa", 3 rounded "o" (on the rounded vowels listed in O).
Never open more than 4 frames. Laughs keep lipflap's own pulses. Writes states.json {line: {face, first, states}}.
Run: ../../H/py make_states.py"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
PROJ = HERE.parents[2]
FPS = 30
STEM = PROJ / "audio/V3/stems-v3b/voice.wav"
flap = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(STEM), str(FPS)],
                                 capture_output=True, check=True, text=True).stdout)["states"]
# line: (face, gate start, gate end, rounded-vowel windows)
LINES = {
    "S1b": ("m02a", 10.45, 12.75, [(11.90, 12.10)]),                       # Wahan ki thand alag hoti hai, beta.
    "S1c": ("b02b", 13.33, 16.83, [(14.11, 14.35), (16.05, 16.30)]),       # (laughs) Mummy... kaun pehnega?
    "S1e": ("m07", 20.80, 24.85, [(21.40, 21.62)]),                         # (laughs) Mudna nahi! ...
    "S2b": ("m03b", 34.88, 38.70, [(36.95, 37.10), (37.96, 38.16)]),       # (laughs softly) Ghanti baji toh laga... tum aa gaye.
    "S2e": ("m08a", 50.93, 54.38, [(52.20, 52.33), (53.38, 53.62)]),       # Bilkul theek hoon, beta. Abhi so ke uthi thi.
}
out = {}
for lid, (face, a, b, O) in LINES.items():
    n0, n1 = round(a * FPS) - 2, round(b * FPS) + 2
    m = []
    for n in range(n0, n1):
        t = n / FPS
        s = flap[n] if 0 <= n < len(flap) else 0
        if not (a <= t <= b):
            s = 0
        if s >= 2:
            s = 3 if any(x <= t < y for x, y in O) else 2
        m.append(s)
    run, i = 0, 0
    while i < len(m):
        run = run + 1 if m[i] >= 2 else 0
        if run > 4:
            m[i] = 1
            if i + 1 < len(m) and m[i + 1] >= 2:
                m[i + 1] = 1
            run, i = 0, i + 2
            continue
        i += 1
    out[lid] = {"face": face, "first": n0, "states": m}
    print(lid, face, n0, "".join(str(x) for x in m))
(HERE / "states.json").write_text(json.dumps({"fps": FPS, "lines": out,
                                              "note": "0 closed, 1 slight, 2 aa, 3 o; first = reel frame"}))
