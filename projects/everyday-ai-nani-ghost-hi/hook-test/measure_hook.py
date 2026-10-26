"""Measure the hook MP4's sound the way QA does: mono mix of the file's audio, phone band 250 Hz to 8 kHz
(4th-order Butterworth), the loudest 200 ms RMS window (25 ms hop) per event; plus ebur128.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/measure_hook.py out/hook-test-v6.mp4
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

P = Path(__file__).resolve().parents[1]
mp4 = P / sys.argv[1]
c = json.loads((P / "hook-test/cues.json").read_text())["segments"][0]["cues"]
SR = 48000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                     capture_output=True).stdout
x = np.frombuffer(raw, np.float32).astype(float)
ph = sosfilt(butter(4, [250, 8000], "bandpass", fs=SR, output="sos"), x)


def mx(sig, a, b):
    w, hop = int(0.2 * SR), int(0.025 * SR)
    seg = sig[int(a * SR):int(b * SR)]
    vals = [np.sqrt((seg[i:i + w] ** 2).mean()) for i in range(0, max(1, len(seg) - w), hop)]
    return 20 * np.log10(max(vals) + 1e-12)


def rms(sig, a, b):
    seg = sig[int(a * SR):int(b * SR)]
    return 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-12)


L, third = c["laugh"], 4.16 / 3
beta, hit = mx(ph, c["line"], c["line_end"]), mx(ph, c["hit"], c["black"])
other = mx(ph, 0, c["rush"])
print(f"phone band, loudest 200 ms RMS (dBFS):")
print(f"  'Beta' {beta:.1f} | hit {hit:.1f} | hit over 'Beta' {hit - beta:+.1f} dB")
print(f"  loudest event before the rush {other:.1f} (hit {hit - other:+.1f} over it)")
print(f"  room thunder (to the fingers) {mx(ph, 0, c['j1']):.1f} | peek thunder {mx(ph, c['peek'], c['line']):.1f}")
print(f"  laughs {mx(ph, L, L + third):.1f} / {mx(ph, L + third, L + 2 * third):.1f} / "
      f"{mx(ph, L + 2 * third, c['end']):.1f} | under the rewind {mx(ph, c['rewind'], c['din']):.1f}")
print(f"full band: gap before the hit {rms(x, c['line_end'] + 0.05, c['rush']):.1f} dBFS RMS; "
      f"1 s RMS over the first 6 s: {[round(rms(x, a, a + 1), 1) for a in range(6)]}")
o = subprocess.run(["ffmpeg", "-nostats", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
s = o[o.rfind("Summary"):]
print("ebur128:", " | ".join(re.findall(r"(I:\s+-?[\d.]+ LUFS|LRA:\s+-?[\d.]+ LU|Peak:\s+-?[\d.]+ dBFS)", s)))
