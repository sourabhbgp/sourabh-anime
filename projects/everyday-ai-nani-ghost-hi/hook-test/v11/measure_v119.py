"""Measure hook v11.9's sound against SOUND-v11.md v11.3's gates (mono fold-down; phone band 250 Hz to 8 kHz).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/measure_v115.py out/hook-test-v11.9.mp4
"""
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

sys.path.insert(0, str(Path(__file__).parent))
import cues_v119 as cues  # noqa: E402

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
K0 = C["clink"]
sil1 = mx(ph, C["silence"] + 0.25, K0 - 0.01, 0.1)  # the quiet after the last step, before the clink
sil2 = mx(ph, C["light_up"] - 0.5, C["light_up"] - 0.01, 0.1)  # the quiet after the eye flash's roll, before the bell
clink = mx(ph, K0, K0 + 0.2, 0.1)
silfull = mx(x, C["light_up"] - 0.5, C["light_up"] - 0.01, 0.1)
eye_roll = mx(ph, C["eye"], C["eye"] + 0.5)
_b14 = sosfilt(butter(4, [1000, 4000], "bandpass", fs=SR, output="sos"), x)
_floor = mx(_b14, C["silence"] + 0.3, C["clink"] - 0.02, 0.1)  # the room's own floor (after the walk)
_bed = [mx(_b14, t - 0.3, t - 0.05, 0.1) for t in cues.STEPS_T]
steps = [round(mx(_b14, t - 0.02, t + 0.18, 0.1) - _floor, 1) for t in cues.STEPS_T]
steps_prev = [round(mx(_b14, t - 0.02, t + 0.18, 0.1) - b, 1) for t, b in zip(cues.STEPS_T, _bed)]
_c = C["cut"]
cut14 = round(mx(_b14, _c + 0.02, _c + 0.3, 0.1) - mx(_b14, _c - 0.1, _c - 0.005, 0.05), 1)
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
print(f"  quiet {C['silence'] + 0.25:.2f}-{K0:.2f} (after the last step) {sil1:.1f}, {C['light_up'] - 0.5:.2f}-{C['light_up']:.2f} "
      f"(after the eye roll, before the bell) {sil2:.1f} dBFS phone band 100 ms (gate <= -50); {silfull:.1f} full band; never zero")
print(f"  clink {clink:.1f} (100 ms) | eye-flash roll {eye_roll:.1f} | each step over the room floor, 1 to 4 kHz: {steps} (gate 6); over the 0.25 s before it: {steps_prev} | the cut opens 1 to 4 kHz by {cut14:+.1f} dB")
print(f"  ring first strike: half its first-100 ms peak {att:.1f} ms after the light-up time (gate < 10)")
print(f"  ring 100 ms before the cut {before:.1f} vs after {after:.1f} ({after - before:+.1f} dB)")
print(f"  the night's build, full band 0.5 s RMS from 0.0: {full_rms}")
o = subprocess.run(["ffmpeg", "-nostats", "-i", str(src), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
s = o[o.rfind("Summary"):]
print("ebur128:", " | ".join(re.findall(r"(I:\s+-?[\d.]+ LUFS|LRA:\s+-?[\d.]+ LU|Peak:\s+-?[\d.]+ dBFS)", s)))
