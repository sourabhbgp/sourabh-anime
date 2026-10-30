"""Reel 07 horror score v1 (MUSIC-PLAN-v1.md): music cues added under the approved mix, voices and SFX untouched.

  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/music_v1.py

Reads out/upto-s10-audio-v2a.wav; writes out/upto-s10-audio-v2.wav, out/score-v1.wav (the music alone) and
out/music-compare.html with before/after clips per cue in out/music-compare/.
"""
import html
import re
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

H = Path(__file__).resolve().parent
P = H.parent
OUT = P / "out"
SRC = P / "media/sfx/score/src"
SR = 48000
BASE = OUT / "upto-s10-audio-v2a.wav"

# lines (global start, end): the score ducks 8 dB under each
LINES = [(56.66, 60.2), (60.41, 62.4), (74.73, 76.82), (80.44, 81.30), (118.09, 118.95), (120.19, 121.20)]
DUCK = -8.0


def db(g):
    return 10 ** (np.asarray(g) / 20.0)


def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, kind, fs=SR, output="sos"), x, axis=0)


def dec(path, a=0.0, b=None):
    af = f"atrim={a}" + (f":{b}" if b is not None else "") + ",asetpts=N/SR/TB"
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(path), "-af", af, "-ar", str(SR), "-ac", "2",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64).copy()


def lufs(x):
    tmp = OUT / "_m_lufs.wav"
    wavfile.write(tmp, SR, np.concatenate([np.zeros((SR // 2, 2)), x, np.zeros((SR // 2, 2))]).astype(np.float32))
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    tmp.unlink()
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])


def loudness(path):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = o[o.rfind("Summary"):]
    return (float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1)),
            float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s[s.find("True peak"):]).group(1)))


# cues: name, start, end (cut dead), source, source offset, filter, envelope [(global t, absolute LUFS in the final mix)]
# v1 tuning: first pass sat 8 to 10 dB too high (the scenes already carry their master gain): every bed lowered
CUES = [
    ("M1 S5 Mummy's steps", 45.60, 52.23, "bed/fs-333220.ogg", 20.0, ("lowpass", 2500),
     [(45.60, -80), (47.10, -50), (52.10, -42)]),
    ("M2 time passes + the silent call", 65.90, 84.44, "bed/fs-333220.ogg", 60.0, ("lowpass", 2500),
     [(65.90, -80), (67.40, -54), (68.90, -47), (70.60, -45), (77.30, -45), (84.30, -38)]),
    ("M3 S7 the breath and the build", 85.90, 92.48, "bed/fs-507741.ogg", 2.0, ("lowpass", 4000),
     [(85.90, -80), (86.60, -52), (89.80, -42), (92.40, -33)]),
    ("M4 S9 unpacking", 113.90, 122.98, "bed/fs-333220.ogg", 90.0, ("lowpass", 2500),
     [(113.90, -80), (115.40, -49), (122.90, -40)]),
    ("M5 S9 after the laugh", 123.60, 126.01, "bed/fs-507741.ogg", 70.0, ("lowpass", 800),
     [(123.60, -70), (124.10, -40), (125.90, -48)]),
    ("M6 S10 the bag", 136.30, 139.983, "bed/fs-507741.ogg", 20.0, ("lowpass", 3000),
     [(136.30, -70), (137.30, -40), (139.18, -24), (139.983, -30)]),
    ("M6 low bed under the swell", 136.30, 139.983, "bed/fs-333220.ogg", 150.0, ("lowpass", 600),
     [(136.30, -70), (137.80, -42), (139.18, -34), (139.983, -38)]),
]
HIT = ("M6 the final low hit (861798 at 3.75 s)", 139.18, "sting/fs-861798.ogg", 3.70, 4.70, -14.0)


def main():
    base = wavfile.read(BASE)[1].astype(np.float64) / 2 ** 31
    N = len(base)
    tt = np.arange(N) / SR
    duck = np.zeros(N)
    for a, b in LINES:
        duck = np.minimum(duck, np.interp(tt, [a - 0.25, a, b, b + 0.5], [0, DUCK, DUCK, 0]))
    music = np.zeros((N, 2))
    log = []
    for name, a, b, f, off, fl, env in CUES:
        n = int(round((b - a) * SR))
        x = dec(SRC / f, off, off + (b - a) + 0.1)[:n]
        x = filt(x, fl[0], fl[1])
        x = x * db(-lufs(x))  # 0 LUFS reference, so the envelope is absolute LUFS
        t = a + np.arange(len(x)) / SR
        e = np.interp(t, [p[0] for p in env], [p[1] for p in env])
        x = x * db(e)[:, None]
        x[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]  # cut dead
        i = int(round(a * SR))
        music[i:i + len(x)] += x
        log.append(f"{a:7.2f} to {b:7.2f}  {name}  ({f} from {off} s, {fl[0]} {fl[1]})")
    name, t0, f, a, b, g = HIT
    x = filt(dec(SRC / f, a, b), "lowpass", 1500)
    W = int(0.05 * SR)
    r50 = 20 * np.log10(max(np.sqrt((x.mean(1)[i:i + W] ** 2).mean()) for i in range(0, len(x) - W, 240)))
    x = x * db(g - r50)
    i = int(round(t0 * SR))
    x = x[: N - i]
    x[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))[:, None]
    music[i:i + len(x)] += x
    log.append(f"{t0:7.2f}          {name}  ({g} dBFS at 50 ms), ring to the hard cut")
    music *= db(duck)[:, None]
    wavfile.write(OUT / "score-v1.wav", SR, music.astype(np.float32))
    mix = base + music
    pre = OUT / "_m_pre.wav"
    wavfile.write(pre, SR, mix.astype(np.float32))
    out = OUT / "upto-s10-audio-v2.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(pre), "-af",
                    "aresample=192000,alimiter=limit=0.79:level=disabled:attack=1:release=150,aresample=48000",
                    "-c:a", "pcm_s24le", str(out)], check=True)
    pre.unlink()
    print("\n".join(log))
    print("before", loudness(BASE), "after", loudness(out))
    # the compare page: before/after per cue (2 s before the cue to 1.5 s after it)
    d = OUT / "music-compare"
    d.mkdir(exist_ok=True)
    rows = []
    for k, (name, a, b, *_r) in enumerate(CUES[:-1] + [(HIT[0], 136.3, 139.983)]):
        s, e = max(0, a - 2.0), min(N / SR, b + 1.5)
        for tag, src in (("before", BASE), ("after", out)):
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-ss", f"{s:.2f}", "-to", f"{e:.2f}", "-i", str(src),
                            "-c:a", "libmp3lame", "-b:a", "192k", str(d / f"cue{k + 1}-{tag}.mp3")], check=True)
        rows.append(f"<tr><td><b>{html.escape(name)}</b><br><small>{a:.2f} to {b:.2f} s (clip from {s:.1f})</small></td>"
                    f"<td><audio controls preload='none' src='music-compare/cue{k + 1}-before.mp3'></audio></td>"
                    f"<td><audio controls preload='none' src='music-compare/cue{k + 1}-after.mp3'></audio></td></tr>")
    (OUT / "music-compare.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Reel 07 score v1</title>
<style>body{{font:15px system-ui;margin:16px;background:#111;color:#eee}}table{{border-collapse:collapse;width:100%}}
td{{padding:8px;border-bottom:1px solid #333;vertical-align:top}}audio{{width:100%;min-width:220px}}</style></head><body>
<h2>Reel 07 horror score v1: before / after</h2>
<p>Whole reel (hook to S10): <a href="upto-s10-audio-v2a.wav">before</a> | <a href="upto-s10-audio-v2.wav">after</a>.
Plan: hook-test/MUSIC-PLAN-v1.md.</p>
<table><tr><th>Cue</th><th>Before</th><th>After</th></tr>{''.join(rows)}</table></body></html>
""")
    print("wrote", out, OUT / "music-compare.html")


if __name__ == "__main__":
    main()
