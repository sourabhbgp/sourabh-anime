"""Lip chart for builder3's lines (E1 try, E3 lines): scripts/lipflap.py on the v3b voice stem (reel clock), 30 fps,
gated to each line, mapped to the four drawn mouths: 0 closed, 1 slightly parted, 2 open "aa", 3 rounded "o".
Never open more than 4 frames. E1 try (her broken try at his name) is capped: the exhale and the 'S...' only part the
lips (1), the 'Sau...' is a small round o. Writes states.json. Run: ../../../H/py make_states_e.py"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
PROJ = HERE.parents[3]
FPS = 30
STEM = PROJ / "audio/V3/stems-v3b/voice.wav"
flap = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(STEM), str(FPS)],
                                 capture_output=True, check=True, text=True).stdout)["states"]
# line: (face, gate start, gate end, rounded-vowel windows, max state outside the o windows)
LINES = {
    "E1try": ("e13", 92.86, 95.46, [(94.58, 94.80)], 1),                     # (exhales) S... Sau...
    "E2": ("e32", 107.91, 111.40, [(108.60, 108.78), (110.21, 110.40), (111.00, 111.14)], 2),  # (laughs softly) Tumne kaha tha na... aake pehnunga.
    "E3laugh": ("e33a", 114.81, 115.81, [], 2),                              # (a small soft laugh)
    "E3": ("e33c", 120.91, 122.76, [(121.30, 121.50), (122.14, 122.32), (122.50, 122.72)], 2),  # Bajne do, beta. Tum khao.
}
out = {}
for lid, (face, a, b, O, cap) in LINES.items():
    n0, n1 = round(a * FPS) - 2, round(b * FPS) + 2
    m = []
    for n in range(n0, n1):
        t = n / FPS
        s = flap[n] if 0 <= n < len(flap) else 0
        if not (a <= t <= b):
            s = 0
        o = any(x <= t < y for x, y in O)
        if o and s >= 1:
            s = 3
        elif s >= 2:
            s = min(2, cap)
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
