"""Horror sound set v2 for the hook (see SOUND-PLAN.md). Built from REAL public-domain storm recordings
(media/sfx/hook-v2/src/, credits in media/sfx/hook-v2/CREDITS.md) plus a plain synthesized room tone.
No pitch sweeps, no tonal stingers, no amplitude wobble, no loops.
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_sfx_v2.py
Writes media/sfx/hook-v2/*.wav (48 kHz mono, 24-bit) and prints a check per file.
"""
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
D = Path(__file__).resolve().parents[1] / "media/sfx/hook-v2"
SRC = D / "src"
STORM = "Storm_thunderbolts.ogg"                                          # PD, stephan (pdsounds.org)
RAIN = "Thunderstorm_after_hot_summer_day_17_minutes_01_of_04.ogg"        # PD, stephan (pdsounds.org)


def load(name):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(SRC / name), "-ac", "1", "-ar",
                          str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def f(x, kind, fr, order=2):
    return sosfilt(butter(order, fr, kind, fs=SR, output="sos"), x)


def seg(x, t, dur):
    return x[int(t * SR): int((t + dur) * SR)].copy()


def fades(x, a=0.0, r=0.0):
    na, nr = int(a * SR), int(r * SR)
    if na:
        x[:na] *= np.linspace(0, 1, na) ** 2
    if nr:
        x[-nr:] *= np.linspace(1, 0, nr) ** 2
    return x


def onset(x, t_guess, look=1.5):
    """time of the strongest 10 ms rise in the 300 Hz-6 kHz band within look s after t_guess"""
    h = f(seg(x, t_guess, look), "bandpass", [300, 6000], 4)
    w = SR // 100
    e = 20 * np.log10(np.array([np.sqrt(np.mean(h[i:i + w] ** 2)) + 1e-9 for i in range(0, len(h) - w, w)]))
    rise = e[3:] - e[:-3]
    i = int(np.argmax(rise)) + 1  # start of the 30 ms window with the biggest jump
    return t_guess + i * 0.01


def save(name, x, peak_db):
    x = x / (np.abs(x).max() + 1e-12) * 10 ** (peak_db / 20)
    wavfile.write(D / f"{name}.wav", SR, x.astype(np.float32))
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(D / f"{name}.wav"), "-c:a",
                    "pcm_s24le", str(D / f"{name}.tmp.wav")], check=True)
    (D / f"{name}.tmp.wav").replace(D / f"{name}.wav")
    check(name, x)


def check(name, x):
    full = 20 * np.log10(np.sqrt(np.mean(x[: int(0.3 * SR)] ** 2)) + 1e-12)
    ph = f(x, "bandpass", [250, 8000], 4)
    phone = 20 * np.log10(np.sqrt(np.mean(ph[: int(0.3 * SR)] ** 2)) + 1e-12)
    print(f"{name:12} {len(x) / SR:5.2f}s  first 300 ms: full {full:6.1f}  phone(250-8k) {phone:6.1f} dB"
          f"  ({phone - full:+.1f})")


def thunder(storm, t_crack, dur, pre=0.02, tail_fade=None, hp=35):
    t0 = t_crack - pre  # t_crack: the main crack, read off a 25 ms envelope of the source
    x = f(seg(storm, t0, dur), "highpass", hp, 2)
    # the source has almost nothing under 60 Hz (an old low cut); add weight that FOLLOWS the thunder's own
    # envelope (filtered noise, no tone), for headphones only; a phone never hears it
    env = f(np.abs(f(x, "bandpass", [80, 400], 2)), "lowpass", 8, 2)
    sub = f(np.random.default_rng(int(t_crack * 100)).standard_normal(len(x)), "lowpass", 90, 4)
    sub = sub / (np.sqrt(np.mean(sub ** 2)) + 1e-12) * env * 0.9
    return fades(x + sub, 0.004, tail_fade or dur * 0.45), t0


def paulstretch(x, stretch, win_s=0.75, seed=3):
    """classic Paulstretch: overlap-add of windowed FFT frames with random phases. Long windows keep it a
    texture (no slow whoosh); a noise-like source keeps it pitchless."""
    rng = np.random.default_rng(seed)
    n = int(win_s * SR) // 2 * 2
    win = np.hanning(n)
    hop_out = n // 4
    hop_in = hop_out / stretch
    out = np.zeros(int(len(x) * stretch) + n)
    pos, o = 0.0, 0
    while int(pos) + n < len(x) and o + n < len(out):
        fr = np.fft.rfft(x[int(pos): int(pos) + n] * win)
        mag = np.convolve(np.abs(fr), np.ones(25) / 25, mode="same")  # smooth ~33 Hz: no resonant "note"
        fr = mag * np.exp(2j * np.pi * rng.random(len(fr)))
        out[o: o + n] += np.fft.irfft(fr, n) * win
        pos += hop_in
        o += hop_out
    return out[:o]


def main():
    D.mkdir(parents=True, exist_ok=True)
    storm = load(STORM)
    rain_src = load(RAIN)
    log = []

    # 1-4  thunder strikes: sample 0 = 20 ms before the crack's biggest rise. Distant -> close.
    for name, tg, dur, why in (
            ("thunder1", 52.86, 3.0, "farther, rolling; the false scare on the empty room"),
            ("thunder2", 35.21, 3.0, "rolling crack, mid distance"),
            ("thunder3", 272.44, 3.0, "nearer, two-part crack"),
            ("thunder4", 67.96, 5.0, "closest: hard crack right on the flash, the long tail runs under the push")):
        x, t0 = thunder(storm, tg, dur)
        save(name, x, -1.0)
        log.append(f"{name}: {STORM} from {t0:.3f} s, {dur} s ({why})")

    # 5  rain through a closed window: steady stretch with no thunder in it, lowpassed (glass), not looped
    r = rain_src[int(22 * SR): int(56 * SR)]
    r = f(f(r, "highpass", 140, 2), "lowpass", 2600, 2)
    save("rain_window", fades(r, 0.5, 1.0), -12.0)
    log.append(f"rain_window: {RAIN} 22.0-56.0 s, highpass 140 Hz, lowpass 2.6 kHz")

    # 6  room tone: steady air, spectrum between pink and brown, no modulation, 30 s of fresh noise (never a loop)
    rng = np.random.default_rng(11)
    n = 30 * SR
    w = rng.standard_normal(n)
    spec = np.fft.rfft(w)
    fr = np.fft.rfftfreq(n, 1 / SR)
    shape = 1 / np.maximum(fr, 20) ** 0.75                     # about -4.5 dB per octave
    shape *= 1 / (1 + (fr / 6000) ** 4)                         # rooms are dull above 6 kHz
    shape *= 1 / (1 + (40 / np.maximum(fr, 1)) ** 4)            # nothing below 40 Hz
    room = np.fft.irfft(spec * shape, n)
    save("room_tone", fades(room, 0.3, 0.3), -20.0)
    log.append("room_tone: synthesized, steady shaped noise, 30 s, no modulation")

    # 7  dread bed: the closest strike's rumble tail, Paulstretched 4x (real air texture, no pitch, no whoosh),
    #    kept 60-900 Hz so a phone still carries it
    t4 = onset(storm, 67.90)
    tail = f(seg(storm, t4 + 0.6, 4.0), "highpass", 30, 2)
    bed = paulstretch(tail, 4.0)
    bed = f(f(bed, "highpass", 60, 2), "lowpass", 900, 2)
    bed = bed[int(0.5 * SR): int(12.5 * SR)]
    # flatten slow level drift so the cue sheet's envelope is the only movement
    w = SR // 2
    lv = np.array([np.sqrt(np.mean(bed[i:i + w] ** 2)) for i in range(0, len(bed), w)])
    g = np.interp(np.arange(len(bed)), np.arange(len(lv)) * w + w / 2, np.median(lv) / (lv + 1e-12))
    bed = fades(bed * g, 0.3, 0.5)
    save("dread_bed", bed, -10.0)
    log.append(f"dread_bed: {STORM} rumble {t4 + 0.6:.2f}-{t4 + 4.6:.2f} s, Paulstretch 4x (0.75 s windows), 60-900 Hz, level flattened")

    # 8  face-rush hit: the hardest real crack in the recording + a fixed-pitch body that a phone can hear
    t5 = onset(storm, 88.40) - 0.005
    crack = f(seg(storm, t5, 1.2), "highpass", 60, 2)
    crack = fades(crack / (np.abs(crack[: int(0.3 * SR)]).max() + 1e-12), 0.002, 0.5)
    tt = np.arange(len(crack)) / SR
    rng = np.random.default_rng(5)
    body = f(rng.standard_normal(len(crack)), "bandpass", [90, 1800], 2) * np.exp(-tt / 0.07)
    body = np.tanh(3 * body / (np.abs(body).max() + 1e-12))
    thump = np.tanh(4 * np.sin(2 * np.pi * 52 * tt) * np.exp(-tt / 0.16))   # fixed 52 Hz, driven: odd harmonics 156/260/364 Hz
    click = f(rng.standard_normal(len(crack)), "highpass", 1500, 2) * np.exp(-tt / 0.006)
    hit = crack * 1.0 + body * 0.8 + thump * 0.3 + click * 0.5
    hit = np.tanh(3.0 * hit / np.abs(hit).max()) / np.tanh(3.0)  # dense, so it is loud on a phone too
    hit[: int(0.0015 * SR)] *= np.linspace(0, 1, int(0.0015 * SR))
    save("hit_rush", fades(hit, 0, 0.45), -0.5)
    log.append(f"hit_rush: {STORM} crack from {t5:.3f} s (1.2 s) + synthesized noise body, fixed 52 Hz driven thump, 6 ms click")

    (D / "BUILD-LOG.txt").write_text("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    main()
