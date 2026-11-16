"""Thoda Waqt, Scene 2 round 2 (AUDIO-BRIEF-S2-MUSIC2.md, Sourabh 2026-11-17): Scene 1's ring-out ends at the cut.

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2_r2.py
In:   stems-A/ (approved: voice, room, fx unchanged; music = Scene 1's ring-out), timing.json.
Out:  S2-FINAL-R2-nomusic.wav/.mp3 (the ring-out fades out over 1.0 s from the cut, equal-power, then only drizzle
      and room), S1S2-join-R2-nomusic.mp3 (Scene 1's last 8 s into it), stems-R2-nomusic/music.wav.
No new music cue: the Snehithane file is a 28.68 s excerpt and Scene 1 already plays all of it (report in the brief's
reply). Master gain and limiter are Scene 1's.
"""
import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "S1"
SR = 48000
MASTER_DB = json.loads((S1 / "timing.json").read_text())["master_gain_db"]
S1_CUT = json.loads((S1 / "timing.json").read_text())["total"]
T = json.loads((HERE / "timing.json").read_text())
N = int(round(T["total"] * SR))
TAIL = 1.0  # Sourabh: at most about 1 s of tail after the cut


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f",
                                         "f32le", "-"], capture_output=True, check=True).stdout,
                         np.float32).reshape(-1, 2).copy()


def write(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


st = {n: load(HERE / "stems-A" / f"{n}.wav")[:N] for n in ["voice", "room", "fx", "music"]}
ring = st["music"].copy()
nf = int(TAIL * SR)
ring[:nf] *= (np.cos(np.linspace(0, np.pi / 2, nf)) ** 2)[:, None]  # smooth equal-power-shaped fade, no step
ring[nf:] = 0.0
write(HERE / "stems-R2-nomusic" / "music.wav", ring)
mix = st["voice"] + st["room"] + st["fx"] + ring
mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
pre = HERE / "_premix.wav"
write(pre, mix)
out = HERE / "S2-FINAL-R2-nomusic.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
# the join (as mix_s2.py): Scene 1's final to its cut, 10 ms equal-power de-click
s1 = load(S1 / "S1-FINAL-snehithane.wav")
c, n = int(round(S1_CUT * SR)), int(0.010 * SR)
s1 = s1[c - int(8.0 * SR) - n // 2:c + n // 2]
s2 = np.concatenate([np.zeros((n // 2, 2), np.float32), load(out)])
u = np.linspace(0, 1, n)[:, None]
j = np.concatenate([s1[:-n], s1[-n:] * np.cos(u * np.pi / 2) + s2[:n] * np.sin(u * np.pi / 2), s2[n:]])
write(HERE / "_join.wav", j)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "_join.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                str(HERE / "S1S2-join-R2-nomusic.mp3")], check=True)
(HERE / "_join.wav").unlink()
y = load(out)
y[:240] *= np.linspace(0, 1, 240)[:, None]  # the scene alone starts mid-note: no click
write(out, y)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)
print("done", out)
