"""Thoda Waqt S1 v11: the scene cut moved 1.0 s later again (36.42 -> 37.42; Sourabh 2026-11-17, "1 more second
before it moves to Scene 2, with a slow zoom push"). extend_cut_s1.py (v10, 34.67 -> 36.42) generalised; that script
and its S1-FINAL-space-cut3642.wav are kept.

Same rule as v10: the approved space mix's stems (stems-S1-FINAL-space) and master chain (+11.42 dB, 4x-oversampled
limiter at -1.9 dBFS). Voice, fx and the scratch music are untouched in time. The rain keeps its full level to the new
cut (the main rain stem at the space level, gain 0.80, crossfaded in before the old 34.67 thinning exactly as v10),
then thins after 37.42 exactly as the space rain did after 34.67 (its own tail, shifted 2.75 s).

New here: the main rain stem (stems/rain.wav) ends at 36.67, short of 37.42 + the 0.3 s crossfade. It is continued
with itself 4.0 s earlier (a steady stretch, -52 to -53 dB like the end), equal-power crossfade 36.20 .. 36.60.
The file is 1.0 s longer (40.67 s) so the after-cut tail is the same 3.25 s as v10; voice, fx and music are padded
with silence (the music ring-out is at -73 dB by 39.5 and ends at 39.67).

Writes the stem set (stems-S1-cut3742/: voice, rain, fx, music; the joins use it WITHOUT the music) and the scene mix.
Check: run with --check-v10 to rebuild v10's file with this code (no extension, NEW = 36.42): sample-identical.
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S1/extend_cut_s1_v11.py
Out:  S1-FINAL-space-cut3742.wav, stems-S1-cut3742/{voice,rain,fx,music}.wav
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 48000
GAIN_DB = 11.42
OLD = 34.67
G = 0.80
X = 0.3
EXT_AT, EXT_X, EXT_BACK = 36.20, 0.40, 4.0     # the main rain continued with itself 4.0 s earlier


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f",
                                         "f32le", "-"], capture_output=True, check=True).stdout,
                         np.float32).reshape(-1, 2).copy()


def write(p, x, codec="pcm_s24le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", codec, str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def stems(new, extra, extend):
    sd = HERE / "stems-S1-FINAL-space"
    S = {k: load(sd / f"{k}.wav") for k in ["voice", "rain", "fx", "music"]}
    N0 = len(S["music"])
    N = N0 + int(round(extra * SR))
    for k in ("voice", "fx", "music"):
        S[k] = np.concatenate([S[k], np.zeros((N - N0, 2), np.float32)])
    m = load(HERE / "stems" / "rain.wav")
    if extend:
        L = len(m)                                     # 36.67 s
        back = int(round(EXT_BACK * SR))
        a = int(round(EXT_AT * SR))
        nx = int(round(EXT_X * SR))
        cont = np.zeros((N, 2), np.float32)            # main rain t -> main rain (t - 4.0)
        cont[back:] = np.concatenate([m, np.zeros((max(0, N - len(m)), 2), np.float32)])[:N - back]
        mm = np.zeros((N, 2), np.float32)
        mm[:min(N, len(m))] = m[:N]
        u = np.clip((np.arange(N) - a) / nx, 0, 1)
        g_out, g_in = np.cos(u * np.pi / 2), np.sin(u * np.pi / 2)
        m = mm * g_out[:, None] + cont * g_in[:, None]
        assert np.all(g_out[L:] < 1e-6), "main rain must be fully on its continuation before it ends"
    main = np.zeros((N, 2), np.float32)
    main[:min(N, len(m))] = m[:N] * G
    sp = np.concatenate([S["rain"], np.zeros((N - N0, 2), np.float32)])
    tail = np.zeros((N, 2), np.float32)                 # the space rain's thinning, moved to the new cut
    d = int(round((new - OLD) * SR))
    tail[d:] = sp[:N - d]
    t = np.arange(N) / SR

    def ramp(a, b):
        return np.clip((t - a) / (b - a), 0, 1) ** 0.5   # equal-power-ish (as extend_cut_s1.py)

    w_in = ramp(OLD - X - 0.1, OLD - 0.1)
    w_out = ramp(new - 0.1, new - 0.1 + X)
    S["rain"] = sp * (1 - w_in)[:, None] + main * (w_in * (1 - w_out))[:, None] + tail * (w_in * w_out)[:, None]
    return S


def premix(S, with_music=True):
    x = S["voice"] + S["rain"] + S["fx"] + (S["music"] if with_music else 0)
    x = np.asarray(x, np.float32).copy()
    x[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
    x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    return x


def master(x, out):
    pre = out.with_name("_premix_" + out.name)
    write(pre, x, "pcm_f32le")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={GAIN_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                    "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
    pre.unlink()


if __name__ == "__main__":
    if "--check-v10" in sys.argv:
        S = stems(36.42, 0.0, extend=False)
        tmp = HERE / "_check_v10.wav"
        master(premix(S), tmp)
        a, b = load(tmp), load(HERE / "S1-FINAL-space-cut3642.wav")
        print("v10 rebuild max abs diff", float(np.abs(a - b).max()), len(a), len(b))
        tmp.unlink()
        sys.exit()
    S = stems(37.42, 1.0, extend=True)
    sd = HERE / "stems-S1-cut3742"
    sd.mkdir(exist_ok=True)
    for k, v in S.items():
        write(sd / f"{k}.wav", v, "pcm_f32le")
    out = HERE / "S1-FINAL-space-cut3742.wav"
    master(premix(S), out)
    print("done", out, len(S["music"]) / SR, "s")
