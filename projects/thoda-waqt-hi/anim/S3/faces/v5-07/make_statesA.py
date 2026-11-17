"""Friend A's lip chart on the NEW S3-07a/b/c: scripts/lipflap.py on his line AS PLACED in the final voice stem
(audio/S3/stems/voice.wav, the S3 clock; his line 23.15 to 26.33, the only voice then), 24 fps, mapped to A's four
mouths (mouthsA/: 0 closed, 1 slight, 2 aa, 3 wide = the drawn mouth). Never open (2/3) more than 4 frames running:
then 2 frames slight. Outside the chart: closed (A's drawn mouth is open; it must never show in silence).
Run: .venv-parler/bin/python v5-07/make_statesA.py  -> ../lipsync/statesA.json"""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
FPS, START, LEN = 24, 22.95, 3.6
seg = HERE / "A-placed.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(START), "-t", str(LEN), "-i",
                str(ROOT / "projects/thoda-waqt-hi/audio/S3/stems/voice.wav"), str(seg)], check=True)
m = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(seg), str(FPS)],
                              capture_output=True, check=True, text=True).stdout)["states"]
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
f0 = round(START * FPS)
(HERE.parent / "lipsync" / "statesA.json").write_text(json.dumps(
    {"fps": FPS, "first_frame": f0, "plates": ["S3-07a", "S3-07b", "S3-07c"], "who": "friend A",
     "note": "scene frame = first_frame + index; 0 closed, 1 slight, 2 aa, 3 wide; outside: closed", "states": m}))
print(" ".join(f"{(f0 + i) / FPS:.2f}:{x}" for i, x in enumerate(m) if x))
