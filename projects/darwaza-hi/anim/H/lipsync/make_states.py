"""H-01 lip sync chart: scripts/lipflap.py on the voice stem of the approved mix (audio/H/stems/voice.wav, same
clock as H-mix.wav), 30 fps, mapped to the four drawn mouths by the vowel heard.
mouths: 0 closed smile, 1 slightly parted, 2 open "aa", 3 rounded "o". Writes states.json (frame -> mouth).
Run: ../../../../../.venv-parler/bin/python make_states.py"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
FPS = 30
STEM = ROOT / "projects/darwaza-hi/audio/H/stems/voice.wav"
flap = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(STEM), str(FPS)],
                                 capture_output=True, check=True, text=True).stdout)["states"]
LINE = (0.68, 3.42)                     # timing.json: "Sourabh? Aayi beta, aayi!"
O_WORDS = [(0.64, 0.92, "Sau-")]        # rounded "o"; the rest is "aa" (rabh, the gasp, aayi, beta, aayi)


def vowel(t):
    return 3 if any(a <= t < b for a, b, _ in O_WORDS) else 2


m = []
for i, s in enumerate(flap):
    t = i / FPS
    if not (LINE[0] - 1.5 / FPS <= t <= LINE[1] + 1 / FPS):
        s = 0                            # nothing outside her line (bell, footsteps) moves the mouth
    m.append(0 if s == 0 else 1 if s == 1 else vowel(t))
for i in range(len(m)):                  # the "S" of Sourabh: teeth together, lips slightly parted
    if 0.72 <= i / FPS < 0.82 and m[i] == 0:
        m[i] = 1
run, i = 0, 0                            # anime flap: never open (2/3) more than 4 frames, then 2 frames slight
while i < len(m):
    run = run + 1 if m[i] >= 2 else 0
    if run > 4:
        m[i] = 1
        if i + 1 < len(m) and m[i + 1] >= 2:
            m[i + 1] = 1
        run, i = 0, i + 2
        continue
    i += 1
(HERE / "states.json").write_text(json.dumps({"fps": FPS, "first_frame": 0, "states": m,
                                              "note": "0 closed smile, 1 slight, 2 aa, 3 o"}))
print(" ".join(f"{i/FPS:.2f}:{x}" for i, x in enumerate(m) if 18 <= i <= 105))
