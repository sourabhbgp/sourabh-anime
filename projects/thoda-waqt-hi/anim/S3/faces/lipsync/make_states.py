"""S3 shot 2 lip sync chart (his "Haan maa, rakh do." on S3-01b, the close profile at the grille): scripts/lipflap.py
on his line AS PLACED in the final voice stem (audio/S3/stems/voice.wav, 45.6 s, the S3 clock), mapped to the four
drawn mouths. Writes states.json (scene frame at 24 fps -> mouth 0..3): 0 closed, 1 slightly parted, 2 small "aa",
3 small "o". State 0 is PASTED (the plate's own mouth is open, teeth showing: it must never show in silence).
Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/S3/faces/lipsync/make_states.py"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
FPS, START, LEN = 24, 3.125, 1.75         # his line 3.35 to 4.656 (audio/S3/timing.json), padded
STEM = ROOT / "projects/thoda-waqt-hi/audio/S3/stems/voice.wav"
seg = HERE / "him-placed.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(START), "-t", str(LEN), "-i", str(STEM), str(seg)], check=True)
flap = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(seg), str(FPS)],
                                 capture_output=True, check=True, text=True).stdout)["states"]
# By the stem's loudness: Haan 3.40-3.60, maa 3.62-3.88, pause 3.95-4.18, rakh 4.20-4.45, do 4.48-4.66.
# The rounded "o" only on "do"; every other open shape a small "aa". "maa" starts on M: the lips close one frame.
O_WORDS = [(4.47, 4.70, "do")]
M_CLOSE = [3.60]                          # the M of "maa": closed on the frame covering it, slight the next


def vowel(t):
    return 3 if any(a <= t < b for a, b, _ in O_WORDS) else 2


m = [0 if s == 0 else 1 if s == 1 else vowel(START + i / FPS) for i, s in enumerate(flap)]
for tm in M_CLOSE:
    i = int(round((tm - START) * FPS))
    m[i], m[i + 1] = 0, 1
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
last = max(i for i, x in enumerate(m) if x)   # "do" still sounds to 4.63: one slightly parted frame as it closes
if last + 1 < len(m):
    m[last + 1] = 1
f0 = round(START * FPS)
chart = {"fps": FPS, "first_frame": f0, "plate": "S3-01b",
         "note": "scene frame = first_frame + index (24 fps; 30 fps uses the covering 24 fps frame); 0 closed, "
                 "1 slight, 2 aa, 3 o; outside the chart the CLOSED mouth (state 0) is pasted on the whole shot",
         "states": m}
(HERE / "states.json").write_text(json.dumps(chart))
print(" ".join(f"{(f0 + i) / FPS:.2f}:{x}" for i, x in enumerate(m)))
