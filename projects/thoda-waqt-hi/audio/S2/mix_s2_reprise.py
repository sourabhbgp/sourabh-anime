"""Thoda Waqt, Scene 2: SCRATCH music = the reference reel's Snehithane reprise (Sourabh 2026-11-17; private, not
licensed: final music is done in Edits at the very end). Written by the Scene 2 motion builder.

On top of S2-FINAL-norain's stems (stems-norain: voice, room, fx and Scene 1's 3 s ring-out fade, all unchanged):
- the clip audio/S1/music-cands/11-ref-harrykehl-PRIVATE.wav (28.68 s; Scene 1 plays it from its 11.82 s and ends
  inside its loud main passage) enters again from its OPENING (its quieter, sparser first section) very softly on his
  turn (8.363), low under her face, the door, her steps, the sit and the silence;
- the clip's own drop-out (sound ends 13.04, true digital silence to 15.685) falls after his fingers let go; that
  silent gap is lengthened by 0.415 s (inserting digital silence inside silence: no audible join) so its full part
  re-enters exactly on head_to_shoulder (24.463), with a gentle rise;
- held low through his two catches and ducked under them (900 to 2400 Hz, -10 dB), rising only after them;
- still playing at the end (track 21.98 at 30.76). No loop was needed.
Levels: the clip normalised to speech loudness, then dB under speech (to_speech, as mix_s2.py). Master: Scene 1's.
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2_reprise.py
Out:  S2-FINAL-reprise.wav/.mp3, stems-reprise/music2.wav
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
SR = 48000
T = json.loads((HERE / "timing.json").read_text())
B = T["beats"]
N = int(round(T["total"] * SR))
MASTER_DB = json.loads((HERE.parent / "S1" / "timing.json").read_text())["master_gain_db"]
CLIP = HERE.parent / "S1" / "music-cands" / "11-ref-harrykehl-PRIVATE.wav"
IN_AT = B["his_turn"]                 # 8.363
GAP_AT, GAP_END = 14.0, 15.685        # inside the clip's digital silence (13.041 to 15.685)
FULL_AT = B["head_to_shoulder"]       # 24.463


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f",
                                         "f32le", "-"], capture_output=True, check=True).stdout,
                         np.float32).reshape(-1, 2).copy()


def write(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def lufs(x):
    tmp = HERE / "_lvl_reprise.wav"
    write(tmp, x)
    o = subprocess.run(["ffmpeg", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True,
                       text=True).stderr
    tmp.unlink()
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def db(x):
    return 10 ** (np.asarray(x) / 20)


t = np.arange(N) / SR
clip = load(CLIP)
clip = clip * db(-18.0 - lufs(clip))                       # speech loudness (SPEECH_LUFS of mix_s2.py)
ins = int(round((FULL_AT - IN_AT - GAP_END) * SR))         # 0.415 s of silence to add
g = int(GAP_AT * SR)
assert np.abs(clip[g - SR // 2:g + SR // 2]).max() < 1e-3, "the insert point is not silent"
track = np.concatenate([clip[:g], np.zeros((ins, 2), np.float32), clip[g:]])
mus = np.zeros((N, 2), np.float32)
i0 = int(round(IN_AT * SR))
n = min(N - i0, len(track))
mus[i0:i0 + n] = track[:n]

# the level, dB under speech (slow, never a step)
pts = [(0, -90), (IN_AT, -36), (IN_AT + 2.5, -27), (B["her_face"], -27), (B["she_sits"], -28), (B["silence"][1], -28),
       (B["hand_lifts"], -27), (FULL_AT - 0.05, -28), (B["catch_2"] + 0.7, -27), (B["catch_2"] + 2.2, -22),
       (T["total"], -22)]   # the full part enters low and rises only after his two catches (they stay on top)
gdb = np.interp(t, *zip(*pts))
k = int(0.3 * SR)
gdb = np.convolve(np.pad(gdb, k, mode="edge"), np.ones(k) / k, mode="same")[k:-k]   # edge-padded: no lift at the ends
mus = (mus.T * db(gdb)).T
# room for his catches: 900 to 2400 Hz down 8 dB (as Scene 1)
sos = signal.butter(2, [900, 2400], "bandpass", fs=SR, output="sos")
band = signal.sosfiltfilt(sos, mus, axis=0).astype(np.float32)
w = np.zeros(N)
for a in (B["catch_1"], B["catch_2"]):
    w[int((a - 0.1) * SR):int((a + 0.6) * SR)] = 1.0
w = np.convolve(w, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
mus = mus - (band.T * w * (1 - db(-10))).T
write(HERE / "stems-reprise" / "music2.wav", mus)

st = {n_: load(HERE / "stems-norain" / f"{n_}.wav")[:N] for n_ in ["voice", "room", "fx", "music"]}
mix = st["voice"] + st["room"] + st["fx"] + st["music"] + mus
mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
pre = HERE / "_premix_reprise.wav"
write(pre, mix)
out = HERE / "S2-FINAL-reprise.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
y = load(out)
y[:240] *= np.linspace(0, 1, 240)[:, None]
write(out, y)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)
print("done", out, "inserted silence", ins / SR, "s; track time at the end", (N - i0 - ins) / SR)
