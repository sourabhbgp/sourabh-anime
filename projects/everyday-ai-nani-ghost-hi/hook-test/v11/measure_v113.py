"""Measure hook v11.3's sound against SOUND-v11.md v11.3's gates (mono fold-down; phone band 250 Hz to 8 kHz).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/measure_v112.py out/hook-test-v11.3.mp4
"""
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

sys.path.insert(0, str(Path(__file__).parent))
import cues_v113 as cues  # noqa: E402

C = cues.C
src = cues.P / sys.argv[1]
SR = 48000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                     capture_output=True).stdout
x = np.frombuffer(raw, np.float32).astype(float)
ph = sosfilt(butter(4, [250, 8000], "bandpass", fs=SR, output="sos"), x)


def mx(sig, a, b, w=0.2):
    W, hop = int(w * SR), int(0.025 * SR)
    seg = sig[int(a * SR):int(b * SR)]
    return 20 * np.log10(max(np.sqrt((seg[i:i + W] ** 2).mean()) for i in range(0, max(1, len(seg) - W), hop)) + 1e-12)


ring = mx(ph, C["light_up"], C["ring_stop"])
t1, t2 = mx(ph, C["flash1"], C["flash1"] + 0.6), mx(ph, C["flash2"], C["flash2"] + 0.6)
bed1, bed2 = mx(ph, C["flash1"] - 0.9, C["flash1"] - 0.36), mx(ph, C["flash2"] - 0.9, C["flash2"] - 0.36)
pre1, pre2 = mx(ph, C["flash1"] - 0.3, C["flash1"] - 0.02, 0.1), mx(ph, C["flash2"] - 0.3, C["flash2"] - 0.02, 0.1)
night_max = mx(ph, 0, C["silence"])
import mix_v113  # noqa: E402
W0 = mix_v113.WHISPER
sil1 = mx(ph, C["silence"] + 0.1, W0 + 0.13, 0.1)  # the dead quiet before the whisper's voice
sil2 = mx(ph, W0 + 0.86, C["light_up"] - 0.01, 0.1)  # the dead quiet before the bell
whisper = mx(ph, W0, W0 + 0.86)
silfull = mx(x, W0 + 0.86, C["light_up"] - 0.01, 0.1)
steps = [round(mx(ph, t - 0.02, t + 0.25) - mx(ph, t - 0.45, t - 0.05), 1) for t in (4.15, 4.70, 5.55, 6.15, 6.55, 7.05)]
seg = np.abs(x[int(C["light_up"] * SR): int((C["light_up"] + 0.1) * SR)])
att = np.argmax(seg > 0.5 * seg.max()) / SR * 1000
a, b = int((C["cut"] - 0.1) * SR), int(C["cut"] * SR)
before = 20 * np.log10(np.sqrt((ph[a:b] ** 2).mean()))
after = 20 * np.log10(np.sqrt((ph[b:b + (b - a)] ** 2).mean()))
full_rms = [round(20 * np.log10(np.sqrt((x[int(t * SR):int((t + 0.5) * SR)] ** 2).mean()) + 1e-12), 1) for t in np.arange(0, C["silence"], 0.5)]
print("phone band, loudest 200 ms RMS (dBFS):")
print(f"  thunder1 {t1:.1f} | thunder2 {t2:.1f} | ring {ring:.1f} | loudest of the night {night_max:.1f}")
print(f"  ring over thunder2 {ring - t2:+.1f} dB (gate >= 8), over the whole night {ring - night_max:+.1f}")
print(f"  crack over the bed before it: thunder1 {t1 - bed1:+.1f}, thunder2 {t2 - bed2:+.1f} (gate >= 12); "
      f"over the dip: {t1 - pre1:+.1f}, {t2 - pre2:+.1f}")
print(f"  dead quiet {C['silence'] + 0.1:.2f}-{W0 + 0.13:.2f} (before the whisper) {sil1:.1f}, {W0 + 0.86:.2f}-{C['light_up']:.2f} "
      f"(before the bell) {sil2:.1f} dBFS phone band 100 ms (gate <= -50); {silfull:.1f} full band; never zero")
print(f"  whisper {whisper:.1f} (ring {ring - whisper:+.1f} over it) | each step over the 0.4 s before it: {steps}")
print(f"  ring first strike: half its first-100 ms peak {att:.1f} ms after the light-up time (gate < 10)")
print(f"  ring 100 ms before the cut {before:.1f} vs after {after:.1f} ({after - before:+.1f} dB)")
print(f"  the night's build, full band 0.5 s RMS from 0.0: {full_rms}")
o = subprocess.run(["ffmpeg", "-nostats", "-i", str(src), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
s = o[o.rfind("Summary"):]
print("ebur128:", " | ".join(re.findall(r"(I:\s+-?[\d.]+ LUFS|LRA:\s+-?[\d.]+ LU|Peak:\s+-?[\d.]+ dBFS)", s)))
