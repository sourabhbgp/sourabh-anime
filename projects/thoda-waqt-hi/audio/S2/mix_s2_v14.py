"""Thoda Waqt, Scene 2 audio for picture v14 (worker qa23, 2026-11-17; QA-S1-S5.md item A3).

v14 = v12's stems (stems-v12/) through v12's master chain, with ONE change: Mummy's last word "nahi?" (v12 7.04 to
7.56, film 43.50 to 44.02) is 2 dB quieter on the voice stem (40 ms cosine ramps in and out, both inside the line's own
level, the out ramp in the silence after it). It was a momentary -8 LUFS, ~2 LU hotter than any other line's peak.
Check: residual against S2-FINAL-v12.wav outside the ride window (the limiter is fast; printed).
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2_v14.py      Out: S2-FINAL-v14.wav/.mp3
"""
from pathlib import Path

import numpy as np
import soundfile as sf

import mix_s2_v12 as M

HERE = Path(__file__).resolve().parent
SR = M.SR
A, B, R, DB = 7.04, 7.56, 0.04, -2.0


def ride(n):
    t = np.arange(n) / SR
    g = np.ones(n, np.float32)
    k = 10 ** (DB / 20)
    u_in = np.clip((t - (A - R)) / R, 0, 1)
    u_out = np.clip((t - B) / R, 0, 1)
    shape = (0.5 - 0.5 * np.cos(np.pi * u_in)) * (1 - (0.5 - 0.5 * np.cos(np.pi * u_out)))
    g = 1 + (k - 1) * shape
    return g.astype(np.float32)[:, None]


def main():
    st = {k: sf.read(HERE / "stems-v12" / f"{k}.wav", dtype="float32", always_2d=True)[0]
          for k in ("voice", "room", "fx", "ring")}
    # the v12 chain on the unchanged stems reproduces S2-FINAL-v12
    chk = M.master(sum(st.values()), HERE / "_chk_v12.wav")
    ref, _ = sf.read(HERE / "S2-FINAL-v12.wav", dtype="float32", always_2d=True)
    (HERE / "_chk_v12.wav").unlink()
    n = min(len(chk), len(ref))
    r = 20 * np.log10(np.sqrt(np.mean((chk[:n] - ref[:n]) ** 2)) / np.sqrt(np.mean(ref[:n] ** 2)) + 1e-12)
    print(f"v12 stems through the chain vs S2-FINAL-v12.wav: residual {r:.1f} dB")
    st["voice"] = st["voice"] * ride(len(st["voice"]))
    out = HERE / "S2-FINAL-v14.wav"
    y = M.master(sum(st.values()), out)
    n = min(len(y), len(ref))
    d = y[:n] - ref[:n]
    a, b = int((A - R - 0.2) * SR), int((B + R + 0.2) * SR)
    mask = np.ones(n, bool)
    mask[a:b] = False
    ro = 20 * np.log10(np.sqrt(np.mean(d[mask] ** 2)) / np.sqrt(np.mean(ref[:n][mask] ** 2)) + 1e-12)
    ri = 20 * np.log10(np.sqrt(np.mean(y[int(A * SR):int(B * SR)] ** 2)) / np.sqrt(np.mean(ref[int(A * SR):int(B * SR)] ** 2)))
    print(f"v14 vs v12: outside {A - R - 0.2:.2f}-{B + R + 0.2:.2f} residual {ro:.1f} dB; inside the word {ri:+.2f} dB; "
          f"length {len(y)} vs {len(ref)}")
    import subprocess
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                    str(out.with_suffix(".mp3"))], check=True)
    print("done", out)


if __name__ == "__main__":
    main()
