#!/usr/bin/env python3
"""Ep 02 CLEAN sound (AUDIO-PREVIEW-FIX2.md, Sourabh: "No unnecessary noise. Only the scissors noise should come.").

Same sources, levels and per-cue choices as mix.py, but NO room tone / fan bed, NO hair ticks, NO puff/blow: only the
scissor snips and the brush (pickup, 3 strokes, set-down + its small bounce). Overall gain = the gain mix.py applies to
the full bed mix, so every kept sound sits at exactly the level of the approved no-music file.

Run: .venv-parler/bin/python projects/chhota-sourabh/ep02-barber/final/mix_clean.py [video-version ...]
Out: final/out/mix-clean.wav (+ final/out/final-<v>-nomusic-clean.mp4 for each version given, video stream copied)

v5 (V5-SOUND-BRIEF.md): `mix_clean.py v5` builds out/mix-clean-v5.wav instead, with the v5 opening's irritation
sounds KEPT (v5/sound/v5cues.py: 6 snips speeding up, featured ticks, sniff, blow, flutter), still no bed; sounds
after the opening at v4's gain, the opening at its own gain, a 4x oversampled limiter at -2 dBFS (tech QA: -0.4 too
hot under a song). mix_preview.py v5 puts the song over this same file.
It muxes out/final-v5-nomusic-clean.mp4 when out/final-v5-nomusic.mp4 exists. `mix_clean.py v4` is unchanged.
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
V5 = "v5" in sys.argv[1:]
if V5 and len(sys.argv[1:]) > 1:
    sys.exit("run v5 on its own: mix_clean.py v5 (v4 and v5 write different wavs)")
SRC = HERE / "../step1/sfx/src"
SR = 48000
T = json.load(open(HERE / "timing.json"))
FPS = T["fps"]; TOTAL = T["total_frames"] / FPS; N = int(round(TOTAL * SR))
SFX = T["sfx"]
if V5:
    sys.path.insert(0, str(HERE / "v5/sound"))
    import v5cues
    T, SFX, OPEN5 = v5cues.load_cues(HERE / "timing.json")
    print("v5 opening cues:", OPEN5.name)


def load(sid, a, b, filt="anull"):
    x = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", str(SRC / f"fs-{sid}.wav"),
                        "-af", filt, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).astype(np.float64).copy()


def fade(x, fi=0.004, fo=0.06):
    i, o = int(fi * SR), min(int(fo * SR), len(x) // 2)
    x[:i] *= np.linspace(0, 1, i); x[-o:] *= np.linspace(1, 0, o) ** 2
    return x


def lvl(x, db, rms=False):
    r = np.sqrt(np.mean(x ** 2)) if rms else np.max(np.abs(x))
    return x * 10 ** (db / 20) / (r + 1e-12)


def bed(sid, a, filt, db):   # only to reproduce mix.py's loudness gain
    x = load(sid, a, a + TOTAL + 1.0, filt)
    head, tail = x[:N].copy(), x[N:N + SR]
    w = np.linspace(0, 1, len(tail))
    head[:len(tail)] = head[:len(tail)] * np.sqrt(w) + tail * np.sqrt(1 - w)
    return lvl(head, db, True)


beds = bed(705480, 36.0, "highpass=f=70,lowpass=f=5500", -40) + bed(455671, 4.0, "highpass=f=60,lowpass=f=2500", -48)
SNIPS = [0.6965, 3.2974, 5.7339, 8.0337, 9.3809, 10.2106, 12.2557]
STROKES = [1.54, 15.44, 9.14]


def actions(sfx, v5):
    act = np.zeros(N)

    def put(x, t):
        on = int(t * SR); seg = x[: max(0, min(len(x), N - on))]; act[on:on + len(seg)] += seg

    si = 4 if v5 else 0          # v5: the soft snips keep v4's snip samples
    for c in sfx:
        s, t = c["sound"], c["t"]
        if v5 and v5cues.render(c, load, lvl, fade, put):
            continue
        if s in ("snip", "snip_soft"):
            a = SNIPS[si % len(SNIPS)]; si += 1
            db = -19 if s == "snip_soft" else [-12, -13.5, -12.5, -14][(c.get("n", 1) - 1) % 4]
            put(fade(lvl(load(792726, a - 0.01, a + 0.30), db), 0.003, 0.12), t - 0.01)
        elif s == "pickup":
            put(fade(lvl(load(123011, 0.07, 0.50), -20)), t - 0.01)
        elif s == "stroke":
            i = c["n"] - 1; a = STROKES[i]
            put(fade(lvl(load(575858, a, a + 0.44, "highpass=f=300"), [-13, -14, -15][i])), t - 0.01)
        elif s == "setdown":
            put(fade(lvl(load(637747, 0.47, 1.00), -15)), t - 0.01)
        elif s == "setdown_bounce":
            put(fade(lvl(load(637747, 0.47, 0.70), -27), fo=0.03), t - 0.01)
        # v4: tick (hair landing), puff/blow dropped
    return act


act = actions(SFX, V5)


def wav(x, p):
    st = np.stack([x, x * 0.97], 1).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(p)],
                   input=st.tobytes(), check=True)
    return st


def ref_gain(a):
    ref = HERE / "out/mix-ref-pre.wav"
    st = wav(beds + a, ref)          # mix.py's gain is computed on bed + action (ticks/puff are inaudible in that LUFS)
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(ref), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]); pk = 20 * np.log10(np.max(np.abs(st)))
    ref.unlink()
    return min(-16 - lufs, -1.5 - pk + 4)


g = ref_gain(act)
raw = HERE / "out/mix-clean-pre.wav"
wav(act, raw)
out = HERE / ("out/mix-clean-v5.wav" if V5 else "out/mix-clean.wav")
if V5:
    # One stem for Edits AND the preview (so the preview = this file + the song, as in Edits). Every sound after the
    # opening keeps v4's gain (the v4 cue set's own gain, so it sits where it sat in v4); the new opening cues get their
    # own gain, loudest snip at -2.5 dBFS (where v4's limited snips peaked), so the limiter never flattens the snips'
    # speed-up rise. Then a 4x oversampled limiter at -2 dBFS: sample peak about -2, true peak under -1.5 (tech QA).
    g4 = ref_gain(actions(json.load(open(HERE / "timing.json"))["sfx"], False))
    a_open = actions([c for c in SFX if c.get("v5")], True)
    a_late = actions([c for c in SFX if not c.get("v5")], True)
    g_open = min(g4, -2.5 - 20 * np.log10(np.max(np.abs(a_open)) + 1e-12))
    wav(a_open * 10 ** (g_open / 20) + a_late * 10 ** (g4 / 20), raw)
    g = 0.0
    af = "aresample=192000,alimiter=limit=0.794:attack=1:release=150:level=false,aresample=48000"
    print(f"v5 gains: opening {g_open:+.1f} dB, after the opening {g4:+.1f} dB (v4's)")
else:
    af = f"volume={g:.2f}dB,alimiter=limit=0.79:level=false"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", af, "-ar", str(SR), str(out)], check=True)
raw.unlink(); print(f"gain {g:+.1f} dB -> {out}")
for v in sys.argv[1:]:
    vid = HERE / f"out/final-{v}-nomusic.mp4"
    o = HERE / f"out/final-{v}-nomusic-clean.mp4"
    if not vid.exists():
        print("no video yet:", vid.name, "(wav only)"); continue
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(out), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", str(o)], check=True)
    print("out", o)
