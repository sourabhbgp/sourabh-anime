#!/usr/bin/env python3
"""Music sources for the one continuous bed, v2 (Sourabh 2026-11-14: the ORIGINAL reel four score, the emotion floor)
-> build/music/*.wav (48 kHz stereo, levelled, not yet placed).
  light.wav   "Touching Moments Two - Higher" (Kevin MacLeod) from 0.8 s in, as posted (video-v9b/mix/music.sh LIGHT_OFF):
              Mummy's morning theme, S1-01 to the crossfade. Its rests are bridged by the posted light_fill method (a soft
              wash of the same music) wherever a rest would leave a hole; +2.5 dB as posted (HT_G).
  sad-a.wav   "Sad Trio" (Kevin MacLeod) from 35.6 s, as posted (SAD_OFF), through the posted leveller with a 10 s
              pre-roll: the sad bed from "Rakh do wahin" to S6-04
  leit.wav    Touching Moments Two from 0.8 s (what S1-01 heard), slowed to 0.75 (rubberband R3, pitch kept), a long soft
              room: her theme returning inside the bed at S6-04 (the same melody, now sad), rests bridged the same way
  sad-b.wav   Sad Trio continued from 121.0 s (after the part sad-a used, so nothing repeats): the bed from S7-05
  leit8.wav   Touching Moments Two's opening (0.8 to 16.1 s) slowed the same way: under the S8 narrator
Every cue is set to -22.5 LUFS integrated (the posted level the ducking was tuned on); single transients are tamed on
the cue itself (oversampled limiter) so the bus limiter never has to."""
import os, sys, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

OUTD = os.path.join(AUDIO, "build/music/")
os.makedirs(OUTD, exist_ok=True)
TMT = os.path.join(OLD, "media/music/touching-moments-two.mp3")
TRIO = os.path.join(OLD, "media/music/sad-trio.mp3")
LEV = ("acompressor=threshold=-44dB:ratio=5:attack=600:release=3000:makeup=8:knee=8,"
       "acompressor=threshold=-26dB:ratio=3:attack=1500:release=5000:knee=6")
TARGET = -22.5
PYV = os.path.join(ROOT, ".venv-voice/bin/python")


def level(x, target=TARGET, crest=13.5):
    I, _ = lufs(x)
    x = x * db(target - I)
    x = filt(x, f"aresample=192000,alimiter=limit={db(target + crest):.5f}:attack=5:release=120:level=0,aresample=48000")
    I, _ = lufs(x)
    return x * db(target - I)


def stretch(x, ratio):
    tin = os.path.join(CACHE, "rb_in.wav"); tout = os.path.join(CACHE, "rb_out.wav")
    write(tin, x, 32)
    subprocess.run(["rubberband", "-3", "-q", "-t", str(1 / ratio), tin, tout], check=True, capture_output=True)
    return decode(tout)


def wash(x, rt=3.5, mix=0.28, seed=11):
    ir = make_ir(rt, seed, length=rt * 1.1, lp=3500, pre=0.02)
    w = convolve(x, ir)[:len(x) + int(rt * SR)]
    y = np.concatenate([x, np.zeros((len(w) - len(x), 2), np.float32)])
    return (y * (1 - mix) + w * mix * 0.9).astype(np.float32)


def rests(x, thr=-44.0, minlen=0.4, pad=0.35):
    """windows (cue seconds) where the 0.4 s RMS stays under thr for at least minlen: the holes to bridge"""
    m = x.mean(axis=1); h = int(0.1 * SR); w = int(0.4 * SR)
    v = np.array([20 * np.log10(np.sqrt(np.mean(m[i:i + w] ** 2)) + 1e-9) for i in range(0, len(m) - w, h)])
    out, s = [], None
    for k, q in enumerate(np.append(v, 0)):
        if q < thr and s is None: s = k
        if q >= thr and s is not None:
            a, b = s * 0.1 + 0.2, k * 0.1 + 0.2
            if b - a >= minlen and a > 0.5: out.append((max(0.3, a - pad), b + pad))
            s = None
    merged = []
    for a, b in out:
        if merged and a - merged[-1][1] < 0.6: merged[-1] = (merged[-1][0], b)
        else: merged.append((a, b))
    return merged


def fill(x, name, target=-28):
    """the posted light_fill.py (a soft wash of the same cue over each rest), run on this cue's own rests"""
    L = len(x) / SR - 1.2                        # light_fill reads 1 s past each window
    win = [(p, min(q, L)) for p, q in rests(x) if p < L - 0.5]
    if not win:
        return x
    a, b = os.path.join(CACHE, f"fill_in_{name}.wav"), os.path.join(CACHE, f"fill_out_{name}.wav")
    write(a, x, 32)
    subprocess.run([PYV, os.path.join(AUDIO, "scripts/light_fill.py"), a, b, ",".join(f"{p:.2f}-{q:.2f}" for p, q in win),
                    str(target), "30"], check=True, capture_output=True)
    print(f"{name}: bridged rests at", ", ".join(f"{p:.1f}-{q:.1f}" for p, q in win))
    return decode(b)[:len(x)]


light = level(decode(TMT, start=0.8, dur=52.0), crest=12.0)   # its high single notes are peaky
light = fill(light, "light") * db(2.5)          # posted HT_G
write(OUTD + "light.wav", light)

PRE = 10.0
sad_a = decode(TRIO, chain=LEV, start=35.6 - PRE, dur=PRE + 92.0)[int(PRE * SR):]
write(OUTD + "sad-a.wav", level(sad_a))
sad_b = decode(TRIO, chain=LEV, start=121.0 - PRE, dur=PRE + 36.0)[int(PRE * SR):]
write(OUTD + "sad-b.wav", level(sad_b))

leit = filt(stretch(decode(TMT, start=0.8, dur=24.5), 0.75), "lowpass=f=3500,highpass=f=90")
leit = level(wash(leit), TARGET - 1.0)
write(OUTD + "leit.wav", level(fill(leit, "leit", -29), TARGET - 1.0))
leit8 = filt(stretch(decode(TMT, start=0.8, dur=15.3), 0.75), "lowpass=f=3500,highpass=f=90")
leit8 = level(wash(leit8, seed=12), TARGET - 1.0)
write(OUTD + "leit8.wav", level(fill(leit8, "leit8", -29), TARGET + 0.5))   # v4: as loud under the S8 narrator as the posted bed

for f in sorted(os.listdir(OUTD)):
    I, TP = lufs(OUTD + f)
    n = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUTD + f],
                             capture_output=True, text=True).stdout)
    print(f"{f}: {n:.1f} s, {I:.1f} LUFS, TP {TP:.1f}")
