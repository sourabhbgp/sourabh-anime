"""Thoda Waqt, Scene 2: the morning WITHOUT rain (Sourabh 2026-11-17) and the cut moved to 36.42.

Written by the Scene 2 motion builder; mix_s2.py, mix_s2_r2.py (the audio agent's) are untouched.
- Voice and fx: the approved stems-A, unchanged (her steps, door, bangles, bed, cloth, her line, his breaths).
- Room: rebuilt by running mix_s2.py's own code up to its FOLEY section (same sources, seeds and levels; checked to
  reproduce stems-A/room.wav when the drizzle is kept), then:
    * the DRIZZLE bed is dropped (the rain has stopped);
    * the after-rain DRIPS (eaves, leaves) are kept only early and sparse: 3 dB under their old level to 4.0 s, then
      thinning (cosine) to none by 12.0 s;
    * the room air and the far crow stay at their levels.
  (There is no scooter in the approved mix; nothing new is added.)
- Music: Scene 1's ring-out continues from Scene 1's music stem at the NEW cut (36.42, Scene 1's last shot is 1.75 s
  longer), fading over 3.0 s (cos^2), so nothing repeats across the cut.
- Master: Scene 1's gain and limiter (as mix_s2_r2.py).
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2_norain.py
Out:  S2-FINAL-norain.wav/.mp3, stems-norain/ (voice, room, fx, music)
"""
import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NEW_CUT = 36.42
FADE = 3.0
DRIP_FULL, DRIP_GONE, DRIP_DB = 4.0, 12.0, -3.0

src = (HERE / "mix_s2.py").read_text()
head = src.split("# ================================================================ FOLEY")[0]
g = {"__file__": str(HERE / "mix_s2.py"), "__name__": "mix_s2_head"}
exec(compile(head, "mix_s2_head", "exec"), g)
SR, N, t, db, env, place, load, write = g["SR"], g["N"], g["t"], g["db"], g["env"], g["place"], g["load"], g["write"]
LINE_END, END, B = g["LINE_END"], g["END"], g["B"]


def build_room(drizzle=True, drips_env=None):
    drp = g["drp"] if drips_env is None else (g["drp"].T * drips_env).T
    amb = ((g["drz"].T * (db(-32) * env([(0, 0), (END, 0)]))).T if drizzle else 0) + (drp.T * db(-26.5)).T \
        + (g["air"].T * (db(-46) * g["drift"](13, 2, 5))).T
    amb = (amb.T * env([(0, 0.0), (4.9, 0.0), (5.5, -3.0), (LINE_END + 0.3, -3.0), (LINE_END + 1.0, 0.0), (END, 0.0)],
                       0.3)).T * db(g["ROOM_REL"])
    amb = np.asarray(amb, np.float32)
    place(amb, g["crow"], B["far_crow"], -33, -0.55)
    return amb


st = {n: load(HERE / "stems-A" / f"{n}.wav")[:N] for n in ["voice", "room", "fx"]}
check = build_room(True)
res = 20 * np.log10(np.sqrt(np.mean((check - st["room"]) ** 2)) / np.sqrt(np.mean(st["room"] ** 2)) + 1e-12)
print(f"rebuilt room vs stems-A/room.wav: residual {res:.1f} dB")
assert res < -40, "the rebuilt room does not match the approved stem"

u = np.clip((t - DRIP_FULL) / (DRIP_GONE - DRIP_FULL), 0, 1)
drips_env = (db(DRIP_DB) * np.cos(u * np.pi / 2) ** 2).astype(np.float32)
room = build_room(False, drips_env)

ring = np.zeros((N, 2), np.float32)
s1m = load(HERE.parent / "S1" / "stems-music-06-ref-snehithane-PRIVATE-trim" / "music.wav", start=NEW_CUT)
ring[:min(N, len(s1m))] = s1m[:N]
nf = int(FADE * SR)
ring[:nf] *= (np.cos(np.linspace(0, np.pi / 2, nf)) ** 2)[:, None]
ring[nf:] = 0.0

sd = HERE / "stems-norain"
for name, x in [("voice", st["voice"]), ("room", room), ("fx", st["fx"]), ("music", ring)]:
    write(sd / f"{name}.wav", x)
mix = st["voice"] + room + st["fx"] + ring
mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
pre = HERE / "_premix_norain.wav"
write(pre, mix)
out = HERE / "S2-FINAL-norain.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={g['MASTER_DB']:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
y = load(out)
y[:240] *= np.linspace(0, 1, 240)[:, None]   # the scene alone starts mid-note: no click (the join has its own de-click)
write(out, y)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)
print("done", out)
