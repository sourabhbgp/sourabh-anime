"""Scene 1 lip sync chart: scripts/lipflap.py on the voice stem of the approved mix (audio/S1/stems/voice.wav, starts at
reel 5.50, same clock as S1-mix.wav), 30 fps, gated per line (only the speaker on screen moves), mapped to the four drawn
mouths by the vowel heard. mouths: 0 closed, 1 slightly parted, 2 open "aa", 3 rounded "o".
Writes states.json: {line id: {"face": face id, "first": reel frame, "states": [...]}}.
Run: ../../H/py make_states.py"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
PROJ = HERE.parents[2]
FPS = 30
T0 = 5.5
STEM = PROJ / "audio/S1/stems/voice.wav"
TJ = json.load(open(PROJ / "audio/S1/timing.json"))
LINES = {l["id"]: l for l in TJ["lines"]}
flap = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(STEM), str(FPS)],
                                 capture_output=True, check=True, text=True).stdout)["states"]
# which face shows each line (lines over a back or with no face are not charted: S1-l1a over S1-01, S1-l3 his back)
FACES = {"S1-l1b": "m02a", "S1-l2": "b02b", "S1-l4": "m04", "S1-l5": "b06", "S1-l6": "m07"}
O = {"S1-l1b": [(10.24, 10.40)], "S1-l2": [(12.50, 12.72), (16.70, 16.90)],
     "S1-l4": [(23.25, 23.62), (24.34, 24.66)], "S1-l5": [(29.83, 30.05), (30.54, 30.68), (31.74, 31.92)],
     "S1-l6": [(33.63, 33.84)]}
out = {}
for lid, face in FACES.items():
    L = LINES[lid]
    a, b = L["start"], L["end"]
    n0, n1 = round(a * FPS) - 2, round(b * FPS) + 2
    m = []
    for n in range(n0, n1):
        i = round((n / FPS - T0) * FPS)
        s = flap[i] if 0 <= i < len(flap) else 0
        t = n / FPS
        if not (a - 1.5 / FPS <= t <= b + 1 / FPS):
            s = 0
        if s >= 2:
            s = 3 if any(x <= t < y for x, y in O[lid]) else 2
        m.append(s)
    run, i = 0, 0                     # never open (2/3) more than 4 frames, then 2 frames slight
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
