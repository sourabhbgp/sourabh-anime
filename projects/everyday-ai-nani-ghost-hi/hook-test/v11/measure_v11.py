"""Measure hook v11's MP4 sound against SOUND-v11's gates: mono fold-down, phone band 250 Hz to 8 kHz, loudest 200 ms
RMS per event; the silence window at 100 ms RMS; the ring's attack; ebur128 (I, LRA, true peak).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/measure_v11.py out/hook-test-v11.0.mp4
"""
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

sys.path.insert(0, str(Path(__file__).parent))
import cues_v11 as cues  # noqa: E402

C = cues.C
mp4 = cues.P / sys.argv[1]
SR = 48000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                     capture_output=True).stdout
x = np.frombuffer(raw, np.float32).astype(float)
ph = sosfilt(butter(4, [250, 8000], "bandpass", fs=SR, output="sos"), x)


def mx(a, b, w=0.2):
    W, hop = int(w * SR), int(0.025 * SR)
    seg = ph[int(a * SR):int(b * SR)]
    return 20 * np.log10(max(np.sqrt((seg[i:i + W] ** 2).mean()) for i in range(0, max(1, len(seg) - W), hop)) + 1e-12)


ring = mx(C["light_up"], C["ring_stop"])
t1, t2 = mx(C["flash1"], C["n2b"]), mx(C["flash2"], C["creep"])
creak, wind = mx(0, C["curtain"]), mx(C["curtain"], C["flash1"])
creep_bed = mx(C["creep"] + 0.5, C["close"])
morning = mx(C["ring_stop"] + 0.1, C["end"])
sil = mx(C["close"] + 0.1, C["light_up"] - 0.01, 0.1)
pre2 = mx(C["flash2"] - 0.45, C["flash2"] - 0.02, 0.1)
pre1 = mx(C["flash1"] - 0.45, C["flash1"] - 0.02, 0.1)
seg = np.abs(x[int(C["light_up"] * SR): int((C["light_up"] + 0.1) * SR)])
att = np.argmax(seg > 0.5 * seg.max()) / SR * 1000
a, b = int((C["cut"] - 0.25) * SR), int(C["cut"] * SR)
before = 20 * np.log10(np.sqrt((ph[a:b] ** 2).mean()))
after = 20 * np.log10(np.sqrt((ph[b:b + (b - a)] ** 2).mean()))
print("phone band, loudest 200 ms RMS (dBFS):")
print(f"  creak {creak:.1f} | wind gust {wind:.1f} | thunder1 {t1:.1f} | thunder2 {t2:.1f} | ring {ring:.1f} | morning (after the ring) {morning:.1f}")
print(f"  creep with the music bed at its top ({C['creep'] + 0.5:.1f}-{C['close']:.1f}) {creep_bed:.1f} (ring {ring - creep_bed:+.1f} over it, thunder2 {t2 - creep_bed:+.1f})")
print(f"  ring over thunder2 {ring - t2:+.1f} dB (gate >= 8) | over thunder1 {ring - t1:+.1f}")
print(f"  silence window {C['close']:.1f}-{C['light_up']:.1f}: loudest 100 ms {sil:.1f} dBFS (gate <= -45, not zero; max sample "
      f"abs {np.abs(x[int((C['close'] + 0.1) * SR):int(C['light_up'] * SR)]).max():.2e})")
print(f"  dip before thunder1 {pre1:.1f} ({t1 - pre1:+.1f}) | before thunder2 {pre2:.1f} ({t2 - pre2:+.1f}) (gate >= 15)")
print(f"  ring attack: light-up frame to half its first-100 ms peak {att:.1f} ms (gate < 10)")
print(f"  ring 250 ms before the cut {before:.1f} vs after {after:.1f} ({after - before:+.1f} dB)")
o = subprocess.run(["ffmpeg", "-nostats", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
s = o[o.rfind("Summary"):]
print("ebur128:", " | ".join(re.findall(r"(I:\s+-?[\d.]+ LUFS|LRA:\s+-?[\d.]+ LU|Peak:\s+-?[\d.]+ dBFS)", s)))
