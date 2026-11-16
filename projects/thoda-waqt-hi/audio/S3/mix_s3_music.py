"""Thoda Waqt, Scene 3: the music, "Simple Duet" (Kevin MacLeod, CC BY 4.0), over the approved no-music v2 mix.

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S3/mix_s3_music.py
In:   stems/ (voice, room, fx: mix_s3.py's pre-master stems, unchanged), timing.json, the track
      ../music-cands-film/p2-simple-duet.mp3.
Out:  S3-FINAL-music.wav/.mp3, stems-music/music.wav (pre-master scale), music.json (the cue plan as built).
      The no-music master S3-FINAL.wav is untouched.

Brief: ../../AUDIO-BRIEF-S3-MUSIC.md (Sourabh 2026-11-17: from Scene 3 on, Simple Duet is the only music).
Bar grid (librosa beat track, .venv-parler): beat ~1.0 s, piano intro 0:00 to 0:17.5, near-silent dip 0:18 to 0:20.5,
violin enters 0:21.1, sub-phrase dip ~0:30.5 to 0:31.0, next phrase 0:31.44; the lift: soft dip 2:22 to 2:27.7, full
entry on the 2:28.42 onset, a sub-phrase end ~2:34.
The cue (scene time = t, source = file time); one track, so the pieces share key and tempo:
  M1 the main passage, source = t + 1.9: in at 13.4 (1 s of room after the stop) on the end of the piano intro, sad and
     low; the track's own near-silent dip falls under the knock and his breath; the violin enters (source 21.1) on the
     3B-to-3C dissolve (19.2): warmer with the new day; ducked under Friend A; out on its sub-phrase end (source 31.0)
     inside the 3D dissolve.
  M2 the lift, source = t + 116.82: fades in on its own soft dip under the 3D dissolve, its full entry (2:28.42) lands
     on the smile (31.6), kept small; thins from the rain start (34.1) to nothing by 37.0 (its sub-phrase end ~2:34):
     the held breath, the blanket and the catch are dry.
  M3 the main passage again, source = t - 10.16: it resumes exactly where M1 paused (the 0:31.44 phrase) on the 3F
     dissolve (41.6), gently, and is still playing at the scene end (source 35.44 at 45.6) to carry into Scene 4.
Levels are dB vs speech (the track is levelled to -18 LUFS = SPEECH_LUFS over the whole file, as the stems); the
master gain and limiter are Scene 1's (mix_s3.py).
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
AU = HERE.parent
TRACK = AU / "music-cands-film" / "p2-simple-duet.mp3"
SR = 48000
SPEECH_LUFS = -18.0
T = json.loads((HERE / "timing.json").read_text())
MASTER_DB = T["master_gain_db"]
END = T["total"]
N = int(round(END * SR))
t = np.arange(N) / SR
B = T["beats"]


def load(p, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy().reshape(-1, 2)


def write(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def db(x):
    return 10 ** (np.asarray(x) / 20)


def lufs_file(p):
    o = subprocess.run(["ffmpeg", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def ramp(a, b):
    """0 before a, 1 after b, equal-power (qsin) between."""
    x = np.clip((t - a) / max(b - a, 1e-6), 0, 1)
    return (np.sin(x * np.pi / 2) ** 2).astype(np.float32)


# ================================================================ the track, levelled to speech loudness
TRACK_GAIN = SPEECH_LUFS - lufs_file(TRACK)
src = load(TRACK) * db(TRACK_GAIN)


def piece(offset, a, b):
    """the track laid so that source = scene + offset, from scene a to b (raw, envelope applied later)."""
    out = np.zeros((N, 2), np.float32)
    i0, i1 = int(round(a * SR)), min(N, int(round(b * SR)))
    s0 = int(round((a + offset) * SR))
    n = min(i1 - i0, len(src) - s0)
    out[i0:i0 + n] = src[s0:s0 + n]
    return out


def env(points):
    ts, ds = zip(*points)
    return db(np.interp(t, ts, ds)).astype(np.float32)


# ================================================================ the cue plan
LINE_A = next(L for L in T["lines"] if L["id"] == "04-frienda")
A_ON, A_END = LINE_A["voice_on"], LINE_A["end"]           # 23.15 to 26.33
SMILE = 31.60                                             # S3-08b in at 31.64 (timing-shots-v2), laugh burst 31.47

PLAN = {
    "M1": dict(offset=1.9, a=13.2, b=30.2,
               note="main passage: piano intro end, its own dip, violin in on the 3C dissolve, out on its 0:31.0 dip",
               env=[(13.2, -60), (13.4, -40), (15.6, -18), (16.6, -18),        # in after 1 s of room, under the knock
                    (18.4, -20), (19.2, -17), (20.4, -15),                     # violin with the new day, warmer
                    (A_ON - 0.35, -15), (A_ON + 0.15, -21),                    # duck under Friend A's line
                    (A_END, -21), (A_END + 1.0, -16),                          # back slowly after it
                    (28.0, -16), (29.0, -24), (29.6, -40), (30.2, -80)]),      # out on its sub-phrase dip
    "M2": dict(offset=148.42 - SMILE, a=27.9, b=37.4,
               note="the lift: its soft dip under the 3D dissolve, full entry on the smile, gone by the held breath",
               env=[(27.9, -60), (28.6, -22), (29.6, -12), (31.2, -12),        # the dip is ~16 dB under its full part
                    (31.6, -18), (33.4, -17),                                   # full entry on the smile, kept small
                    (34.1, -21), (35.2, -28), (36.3, -40), (37.0, -70), (37.4, -90)]),  # thins with the rain
    "M3": dict(offset=31.44 - 41.60, a=40.9, b=END,
               note="main passage resumes where M1 paused (0:31.44 phrase) on the 3F dissolve; still playing at the end",
               env=[(40.9, -60), (41.3, -34), (42.4, -21), (44.0, -19), (END, -18)]),
}
CARVE_DB = -2.5   # 1 to 4 kHz of the music under every line and his breaths (sound-mix: carve, do not duck harder)

music = np.zeros((N, 2), np.float32)
for k, p in PLAN.items():
    x = piece(p["offset"], p["a"], p["b"])
    x = (x.T * env(p["env"])).T
    music += x

# the 1 to 4 kHz carve under Friend A's line (the only line with music under it) and the long breath in 3B
mask = np.maximum(ramp(A_ON - 0.3, A_ON) * (1 - ramp(A_END, A_END + 0.6)),
                  ramp(B["long_breath"] - 0.2, B["long_breath"]) * (1 - ramp(B["long_breath"] + 1.2, B["long_breath"] + 1.8)))
band = signal.sosfiltfilt(signal.butter(2, [1000, 4000], "bandpass", fs=SR, output="sos"), music, axis=0).astype(np.float32)
music = music + (band.T * ((db(CARVE_DB) - 1) * mask)).T

# ================================================================ the mix (stems unchanged) and Scene 1's bus
st = {n: load(HERE / "stems" / f"{n}.wav")[:N] for n in ["voice", "room", "fx"]}
mix = st["voice"] + st["room"] + st["fx"] + music
fi_n, fo_n = int(0.30 * SR), int(0.05 * SR)                              # mix_s3.py's file edges
mix[:fi_n] *= (np.sin(np.linspace(0, np.pi / 2, fi_n)) ** 2)[:, None]
mix[-fo_n:] *= np.linspace(1, 0, fo_n)[:, None]
write(HERE / "stems-music" / "music.wav", music)
pre = HERE / "_premix_m.wav"
write(pre, mix)
out = HERE / "S3-FINAL-music.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)
(HERE / "music.json").write_text(json.dumps({
    "track": "Simple Duet, Kevin MacLeod (incompetech.com), CC BY 4.0", "file": "../music-cands-film/p2-simple-duet.mp3",
    "track_gain_db": round(TRACK_GAIN, 2), "levels": "dB vs speech (-18 LUFS)", "carve_1_4k_db": CARVE_DB,
    "pieces": {k: {**{kk: v for kk, v in p.items() if kk != "env"},
                   "source_in": round(p["a"] + p["offset"], 2), "source_out": round(p["b"] + p["offset"], 2),
                   "env": p["env"]} for k, p in PLAN.items()},
}, indent=1))
print("written", out)
