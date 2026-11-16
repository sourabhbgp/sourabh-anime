"""S2 shot 2 lip sync chart (Mom at the door in S2-11b): scripts/lipflap.py on her line AS PLACED in the final voice
stem (audio/S2/stems-norain/voice.wav, unchanged in the reprise mix), mapped to the four drawn mouths by the vowel
heard. Writes states.json (scene frame -> mouth 0..3). mouths: 0 closed, 1 slightly parted, 2 small "aa", 3 small "o".
Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/S2/step2/lipsync/make_states.py"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
FPS, START, LEN = 24, 5.50, 2.30          # her line 5.70 to 7.51 (audio/S2/timing.json), padded
STEM = ROOT / "projects/thoda-waqt-hi/audio/S2/stems-norain/voice.wav"
seg = HERE / "mom-placed.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(START), "-t", str(LEN), "-i", str(STEM), str(seg)], check=True)
flap = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(seg), str(FPS)],
                                 capture_output=True, check=True, text=True).stdout)["states"]
# "Raat bhar | soya nahi?" by the stem's loudness: Raat 5.79-5.96, bhar 6.20-6.42, pause, so 6.79-7.00, ya 7.00-7.10,
# na 7.12-7.25, hi 7.29-7.40. The rounded "o" only on "so"; every other open shape is a small "aa".
O_WORDS = [(6.78, 7.00, "so")]


def vowel(t):
    return 3 if any(a <= t < b for a, b, _ in O_WORDS) else 2


m = [0 if s == 0 else 1 if s == 1 else vowel(START + i / FPS) for i, s in enumerate(flap)]
run, i = 0, 0                             # never open (2/3) more than 4 frames: then 2 frames slightly parted
while i < len(m):
    run = run + 1 if m[i] >= 2 else 0
    if run > 4:
        m[i] = 1
        if i + 1 < len(m) and m[i + 1] >= 2:
            m[i + 1] = 1
        run, i = 0, i + 2
        continue
    i += 1
f0 = round(START * FPS)
chart = {"fps": FPS, "first_frame": f0, "plate": "S2-11b",
         "note": "scene frame = first_frame + index (24 fps); 0 closed, 1 slight, 2 aa, 3 o; outside the chart the "
                 "plate's own closed mouth shows", "states": m}
(HERE / "states.json").write_text(json.dumps(chart))
print(" ".join(f"{(f0 + i) / FPS:.2f}:{x}" for i, x in enumerate(m)))
