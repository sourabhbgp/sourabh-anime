"""S4 audio v2 (Sourabh: S4 is ONE continuous shot: her garlanded photo, a slow tilt down the wall to the charpai,
then the diya lights AND the bag vanishes at the same moment). Same levels as mix_s34v2.py (SOUND-s34's targets
against the approved S2 speech). 5.0 s (was 5.3).
  0.00  the courtyard at dusk: far crickets, one close cricket, the neem breeze; 0.35 the far dog, once
  0.00 to 3.40  a very low eerie dread under the tilt (the score's "Horror Ambience", Robster881 CC0 333220, lowpass 900)
  3.40  THE MOMENT: the wick catches (s4_wick_catch_alt) + a soft low swell: a real air rush (the hook's wind_window_a
        gust, TRP CC0, lowpass 1.2 kHz) and a low bowed string note (Magmi.Soundtracks "Dark Strings Music 02", CC0
        507741, lowpass 500), both rising over 0.35 s and dying over 1.2 s; no synthesized whoosh
  3.45  hollow quiet: the close cricket stops dead, the breeze out, the far crickets -7 dB and darker; the dread out
  5.00  end (S5 on its own cut)
Writes out/s4-audio-v2.wav and out/full-audio-v2.wav (full-audio-v1 with S4 replaced; everything after -0.3 s).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/mix_s4v2b.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import mix_s34v2 as S  # noqa: E402

P, OUT, SFX, SR, FPS = S.P, S.OUT, S.SFX, S.SR, S.FPS
load, db, filt, rms100, pan, fade, room = S.load, S.db, S.filt, S.rms100, S.pan, S.fade, S.room
L = 5.0
MOMENT = 3.40
S4_OLD = (40.163, 45.463)   # S4 in full-audio-v1


def dec(path, a, b):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(path), "-af", f"atrim={a}:{b},asetpts=N/SR/TB",
                          "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64).copy()


def main():
    sr, A = wavfile.read(OUT / "hook-plus-s2-audio-v2.wav")
    A = A.astype(np.float64) / 2 ** 31 if A.dtype == np.int32 else A.astype(np.float64)
    sp = A[int(21.6 * SR):int(23.9 * SR)].mean(1)
    speech = np.percentile([S.avg_rms(sp[i:i + 4800]) for i in range(0, len(sp) - 4800, 2400)], 80)
    OFF = speech - (-18.0)
    n = int(round(L * SR))
    buf = np.zeros((n, 2))

    def put(x, t, target, how="rms", note=""):
        x = x[: max(0, n - int(round(t * SR)))]
        cur = rms100(x.mean(1) if x.ndim > 1 else x) if how == "rms" else 20 * np.log10(np.abs(x).max() + 1e-12)
        x = (x if x.ndim > 1 else pan(x, 0.0)) * db(target + OFF - cur)
        i = int(round(t * SR))
        buf[i:i + len(x)] += x
        print(f"{t:5.2f} {note} {target:+.0f} ({how})")

    tt = np.arange(n) / SR
    mo = int(MOMENT * SR)
    T2 = 2 / FPS
    fc = load(SFX / "s4_crickets_far.wav")
    fc = np.concatenate([fc, fc[::-1]])[:n]
    d = int(0.012 * SR)
    st = np.stack([fc, np.concatenate([np.zeros(d), fc[:-d]])], 1)
    dark = np.stack([filt(st[:, 0], "lowpass", 3500), filt(st[:, 1], "lowpass", 3500)], 1)
    xf = np.clip((tt - MOMENT) / 0.3, 0, 1)[:, None]
    env = db(np.interp(tt, [0, MOMENT - 0.25, MOMENT - 0.05, MOMENT + 0.6, L], [0, 0, -9, -7, -7]))
    st = (st * (1 - xf) + dark * xf) * env[:, None]
    st[:int(T2 * SR)] *= np.linspace(0, 1, int(T2 * SR))[:, None]
    put(st, 0.0, -36, note="far crickets, wide; -7 and darker from the moment (hollow)")
    cc = load(SFX / "s4_cricket_close.wav")[:mo + int(0.05 * SR)]
    cc[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))
    put(pan(fade(cc, T2), -0.5), 0.0, -42, note="one cricket close, left; stops dead at the moment")
    br = load(SFX / "s4_neem_breeze.wav")
    br = fade(np.concatenate([br, br])[:mo + int(0.3 * SR)], T2, 0.3)
    put(pan(br, 0.2), 0.0, -40, note="neem breeze; out over 0.3 s at the moment")
    dog = room(filt(load(SFX / "s4_dog_far.wav"), "lowpass", 3500), 1.2, 4, -6)
    put(pan(dog, 0.35), 0.35, -32, "peak", note="far dog, once")
    # the very low dread under the tilt
    dr = filt(dec(P / "media/sfx/score/src/bed/fs-333220.ogg", 40.0, 40.0 + MOMENT + 0.2), "lowpass", 900)
    dr = dr * db(np.interp(np.arange(len(dr)) / SR, [0, 0.8, MOMENT - 0.3, MOMENT + 0.15, 99], [-30, 0, 2, -40, -90]))
    put(dr, 0.0, -50, note="dread, very low, under the tilt; gone with the moment")
    # the moment: the wick catches + a soft low swell (a real air rush + a low bowed note)
    wk = filt(load(SFX / "s4_wick_catch_alt.wav"), "lowpass", 6000)
    ph = filt(wk, "bandpass", [250, 8000], 4)
    w = int(0.01 * SR)
    e = np.array([np.sqrt((ph[i:i + w] ** 2).mean()) for i in range(0, len(ph) - w, w)])
    on = int(np.argmax(e > 0.25 * e.max())) * w / SR
    put(pan(wk, 0.0), MOMENT - 1 / FPS - on, -22, "peak", note="wick catch, its onset 1 frame before the flame")
    air = filt(load(P / "media/sfx/hook-v11/wind_window_a.wav")[int(4.1 * SR):int(5.9 * SR)], "lowpass", 1200)
    air = air * db(np.interp(np.arange(len(air)) / SR, [0, 0.35, 1.8], [-30, 0, -40]))
    put(pan(air, -0.1), MOMENT - 0.15, -40, note="air rush (a real gust, low), rising 0.35 s, dying 1.4 s")
    bow = filt(dec(P / "media/sfx/score/src/bed/fs-507741.ogg", 30.0, 31.8), "lowpass", 500)
    bow = bow * db(np.interp(np.arange(len(bow)) / SR, [0, 0.35, 1.6, 1.8], [-30, 0, -24, -60]))
    put(bow, MOMENT - 0.1, -38, note="a low bowed note, swelling with the flame, dying")
    buf[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    wavfile.write(OUT / "s4-audio-v2.wav", SR, buf.astype(np.float32))
    # the full audio with it
    sr, F = wavfile.read(OUT / "full-audio-v1.wav")
    F = F.astype(np.float64) / 2 ** 31
    a, b = int(round(S4_OLD[0] * SR)), int(round(S4_OLD[1] * SR))
    full = np.concatenate([F[:a], buf, F[b:]])
    tmp = OUT / "full-audio-v2.f.wav"
    wavfile.write(tmp, SR, full.astype(np.float32))
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(tmp), "-c:a", "pcm_s24le", str(OUT / "full-audio-v2.wav")], check=True)
    tmp.unlink()
    print(f"S4 {S4_OLD[0]:.3f} to {S4_OLD[0] + L:.3f} (moment {S4_OLD[0] + MOMENT:.3f}); after it {L - (S4_OLD[1] - S4_OLD[0]):+.2f} s; "
          f"full {len(full) / SR:.2f} s; S4 peak {20 * np.log10(np.abs(buf).max()):.1f} dBFS")


if __name__ == "__main__":
    main()
