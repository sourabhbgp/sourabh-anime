"""Shot 4 lip sync chart: scripts/lipflap.py on his line AS PLACED in the final voice stem (pause stretched to the
mix), mapped to the four drawn mouths by the vowel heard. Writes states.json (scene frame -> mouth 0..3).
mouths: 0 closed, 1 slightly parted, 2 small "aa", 3 small rounded "o".
Run: ../../../../../.venv-parler/bin/python make_states.py"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
FPS, START, LEN = 24, 6.456, 3.75          # the line's place in the scene (audio/S1/timing.json)
STEM = ROOT / "projects/thoda-waqt-hi/audio/S1/stems-music-06-ref-snehithane-PRIVATE-trim/voice.wav"
tmp = HERE / "work"; tmp.mkdir(exist_ok=True)
seg = tmp / "him-placed.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(START), "-t", str(LEN), "-i", str(STEM), str(seg)], check=True)
flap = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(seg), str(FPS)],
                                 capture_output=True, check=True, text=True).stdout)["states"]
# words by scene time (from the stem's loudness): open shapes take the word's vowel
O_WORDS = [(6.60, 6.96, "Tumne"), (9.40, 10.2, "jaogi")]          # rounded "o"
AA_WORDS = [(6.96, 7.70, "kaha tha"), (8.45, 9.40, "kabhi chhodkar nahi")]


def vowel(t):
    return 3 if any(a <= t < b for a, b, _ in O_WORDS) else 2


m = []
for i, s in enumerate(flap):
    t = START + i / FPS
    m.append(0 if s == 0 else 1 if s == 1 else vowel(t))
run = 0                                   # never open (2/3) more than 4 frames: then 2 frames slightly parted
i = 0
while i < len(m):
    run = run + 1 if m[i] >= 2 else 0
    if run > 4:
        m[i] = 1
        if i + 1 < len(m) and m[i + 1] >= 2:
            m[i + 1] = 1
        run = 0
        i += 2
        continue
    i += 1
f0 = round(START * FPS)
chart = {"fps": FPS, "first_frame": f0, "note": "scene frame = first_frame + index; 0 closed, 1 slight, 2 aa, 3 o; "
         "every other frame of shot 4 is closed (0)", "states": m}
(HERE / "states.json").write_text(json.dumps(chart))
print(" ".join(f"{(f0 + i) / FPS:.2f}:{x}" for i, x in enumerate(m)))
