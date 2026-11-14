#!/usr/bin/env python3
"""Music sources for the one continuous bed -> build/music/*.wav (48 kHz stereo, levelled, not yet placed).
  light.wav      "Danse Morialta" (Kevin MacLeod, C major, solo piano) from its start: Mummy's theme, S1 to S3
  sad-a.wav      "Heartbreaking" (Kevin MacLeod, A minor, solo piano) from its start: the sad bed, S3-03 to S6-03
  leit.wav       Danse Morialta 0 to 24 s, slowed to 0.75 (rubberband R3, pitch kept), darker and softer: her theme
                 returning inside the bed at S6-04 (the same melody, now sad)
  sad-b.wav      "Memory Lane" (Kevin MacLeod, A minor / C major, solo piano) from its start: the bed from S7-05
  leit8.wav      Danse Morialta's first phrase (0 to 14.2 s) slowed to 0.75 the same way: under the S8 narrator
Levelling: the sad cues go through the posted slow two-compressor leveller (video-v9b/mix/music.sh LEV) so single notes
that bloom and decay do not leave holes; every cue is then set to the same integrated loudness."""
import os, sys, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

OUTD = os.path.join(AUDIO, "build/music/")
os.makedirs(OUTD, exist_ok=True)
LEV = ("acompressor=threshold=-44dB:ratio=5:attack=600:release=3000:makeup=8:knee=8,"
       "acompressor=threshold=-26dB:ratio=3:attack=1500:release=5000:knee=6")
TARGET = -22.5   # integrated LUFS of every cue before ducking (the posted level the ducking was tuned on)


def level(x, target=TARGET, crest=13.5):
    """set integrated loudness, then tame single piano transients on the stem (4x oversampled limiter at
    target + crest dBFS, 5 ms attack, 120 ms release) so the bus limiter never has to (sound-mix: tame hits on stems)"""
    I, _ = lufs(x)
    x = x * db(target - I)
    ceil = db(target + crest)
    x = filt(x, f"aresample=192000,alimiter=limit={ceil:.5f}:attack=5:release=120:level=0,aresample=48000")
    I, _ = lufs(x)
    return x * db(target - I)


def stretch(src, start, dur, ratio, out):
    """rubberband R3: time ratio 1/ratio (slower), pitch unchanged."""
    tmp_in = os.path.join(CACHE, "rb_in.wav"); tmp_out = os.path.join(CACHE, "rb_out.wav")
    write(tmp_in, decode(src, start=start, dur=dur), 32)
    subprocess.run(["rubberband", "-3", "-q", "-t", str(1 / ratio), tmp_in, tmp_out], check=True,
                   capture_output=True)
    return decode(tmp_out)


def wash(x, rt=3.5, mix=0.28, seed=11):
    """A soft long room on the slowed theme so single notes hang in the air (memory, not a performance)."""
    ir = make_ir(rt, seed, length=rt * 1.1, lp=3500, pre=0.02)
    w = convolve(x, ir)[:len(x) + int(rt * SR)]
    y = np.concatenate([x, np.zeros((len(w) - len(x), 2), np.float32)])
    return (y * (1 - mix) + w * mix * 0.9).astype(np.float32)


light = decode(os.path.join(MUS, "danse-morialta.mp3"), start=0.0, dur=52.0)
write(OUTD + "light.wav", level(light))

pre = 10.0  # leveller pre-roll is not possible at the track start: the leveller settles within the first notes
sad_a = decode(os.path.join(MUS, "heartbreaking.mp3"), chain=LEV, start=0.0, dur=96.0)
write(OUTD + "sad-a.wav", level(sad_a))

sad_b = decode(os.path.join(MUS, "memory-lane.mp3"), chain=LEV, start=0.0, dur=40.0)
write(OUTD + "sad-b.wav", level(sad_b))

leit = stretch(os.path.join(MUS, "danse-morialta.mp3"), 0.0, 24.5, 0.75, "leit")
leit = filt(leit, "lowpass=f=3200,highpass=f=90")
write(OUTD + "leit.wav", level(wash(leit), TARGET - 1.0))

leit8 = stretch(os.path.join(MUS, "danse-morialta.mp3"), 0.0, 14.2, 0.75, "leit8")
leit8 = filt(leit8, "lowpass=f=3200,highpass=f=90")
write(OUTD + "leit8.wav", level(wash(leit8, seed=12), TARGET - 1.0))

for f in sorted(os.listdir(OUTD)):
    I, TP = lufs(OUTD + f)
    n = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUTD + f],
                             capture_output=True, text=True).stdout)
    print(f"{f}: {n:.1f} s, {I:.1f} LUFS, TP {TP:.1f}")
