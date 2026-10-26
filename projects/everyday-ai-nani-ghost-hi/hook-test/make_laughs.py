"""Sinister laugh candidates for the end of the hook (not Nani's voice). REAL recordings only (Wikimedia Commons,
licences in media/sfx/hook-v2/CREDITS.md), processed: varispeed / pitch (rubberband), reversed reverb tail,
filtering, room reverb. No synthesized tones.
Sources go in media/sfx/hook-v2/laugh/src/ (download list in CREDITS.md).
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_laughs.py
Writes media/sfx/hook-v2/laugh/laugh-N.wav (alone) and laugh-N-triple.wav (three times, going away).
"""
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000
D = Path(__file__).resolve().parents[1] / "media/sfx/hook-v2/laugh"
SRC = D / "src"

# n, source file, start s, dur s, rubberband args (or None), reverse-swell?, room (rt60 s, wet), description
CANDS = [
    (1, "Four_Years_Old_child_laughing.ogg", 3.10, 0.82, ["-t", "1.4", "-p", "-4"], False, (0.9, 0.25),
     "Child's giggle, slowed and dropped 4 semitones: a little boy's 'hi-hi-hi' that sounds too big and too slow."),
    (2, "Baby_Laugh.ogg", 0.02, 1.05, ["-t", "1.6", "-p", "-6"], False, (1.0, 0.25),
     "Baby's laugh at two-thirds speed, 6 semitones down: a baby that sounds wrong, heavy and drawn out."),
    (3, "Short_clip_of_girl_laughing.wav", 0.35, 0.90, None, True, (1.4, 0.3),
     "Young woman's breathy giggle, untouched pitch, sucked in from silence by its own reversed echo."),
    (4, "Evil_laugh.ogg", 6.5, 1.8, ["-p", "-3", "--formant"], False, (1.6, 0.35),
     "About 40 people laughing low together, 3 semitones down: many voices from nowhere, a crowd in the walls."),
    (5, "Scotcampbell_-_clown_laugh_(cc0)_(freesound).mp3", 1.0, 2.0, ["-p", "-5"], False, (1.2, 0.2),
     "A real clown's laugh 5 semitones down, voice shape shifted with it: a deep, not-quite-human man. Most at risk of 'muahaha'."),
    (6, "Four_Years_Old_child_laughing.ogg", 9.22, 0.62, ["-t", "1.15", "-p", "2", "--formant"], True, (1.8, 0.35),
     "Child's giggle 2 semitones up, very close, with a reversed echo swelling into it: a giggle right behind your ear."),
]


def f(x, kind, fr, order=2):
    return sosfilt(butter(order, fr, kind, fs=SR, output="sos"), x)


def load(path, start=0.0, dur=None):
    a = ["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(start)]
    if dur:
        a += ["-t", str(dur)]
    raw = subprocess.run(a + ["-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def rubber(x, args):
    with tempfile.TemporaryDirectory() as td:
        i, o = Path(td) / "i.wav", Path(td) / "o.wav"
        wavfile.write(i, SR, x.astype(np.float32))
        subprocess.run(["rubberband", "-q", "--fine", *args, str(i), str(o)], check=True, capture_output=True)
        sr, y = wavfile.read(o)
        return y.astype(np.float64)


def room_ir(rt60, seed, dark=4000):
    """a plain diffuse room impulse: decaying noise, darker as it decays (no tone)"""
    n = int(rt60 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    ir = rng.standard_normal(n) * np.exp(-6.9 * t / rt60)
    ir = f(ir, "lowpass", dark, 2)
    ir[: int(0.012 * SR)] = 0  # 12 ms pre-delay
    return ir / np.sqrt(np.sum(ir ** 2))


def fades(x, a, r):
    na, nr = int(a * SR), int(r * SR)
    if na:
        x[:na] *= np.linspace(0, 1, na)
    if nr:
        x[-nr:] *= np.linspace(1, 0, nr) ** 2
    return x


def phone_rms(x):
    p = f(x, "bandpass", [250, 8000], 4)
    return 20 * np.log10(np.sqrt(np.mean(p ** 2)) + 1e-12)


def build(n, src, start, dur, rb, rev, room, desc):
    x = f(load(SRC / src, start, dur), "highpass", 90, 2)
    x = fades(x, 0.01, 0.06)
    if rb:
        x = rubber(x, rb)
    rt, wet = room
    ir = room_ir(rt, n)
    tail = fftconvolve(x, ir)[: len(x) + int(rt * SR)]
    core = len(x)
    x = np.concatenate([x, np.zeros(len(tail) - len(x))])
    out = x + tail * wet
    if rev:
        # reversed reverb swell: reverse the laugh, reverberate it long, reverse back, keep the part BEFORE it
        r = fftconvolve(x[::-1], room_ir(2.2, n + 50))[::-1]
        pre = r[: len(r) - len(x)]
        pre = fades(pre[-int(0.8 * SR):].copy(), 0.4, 0.0) * 0.6
        out = np.concatenate([pre, out])
        core += len(pre)
    out = fades(out, 0.005, 0.25)
    # level: phone-band RMS -20 dB, peak never above -1 dBFS
    out *= 10 ** ((-20 - phone_rms(out)) / 20)
    pk = np.abs(out).max()
    if pk > 10 ** (-1 / 20):
        out *= 10 ** (-1 / 20) / pk
    return out, core


def farther(x, gain_db, lp, rt, wet, seed):
    """same laugh, farther and darker: lowpass, more room, less direct"""
    y = f(x, "lowpass", lp, 2)
    ir = room_ir(rt, seed, dark=lp * 0.7)
    t = fftconvolve(y, ir)[: len(y) + int(rt * SR)]
    y = np.concatenate([y, np.zeros(len(t) - len(y))]) * (1 - wet) + t * wet * 1.4
    y = fades(y, 0.005, 0.3)
    return y * 10 ** (gain_db / 20) * (np.sqrt(np.mean(x ** 2)) / (np.sqrt(np.mean(y ** 2)) + 1e-12))


def trim_tail(x, floor_db=-60):
    e = np.abs(x) > 10 ** (floor_db / 20) * np.abs(x).max()
    last = len(x) - np.argmax(e[::-1])
    return x[:last]


def save(path, x):
    wavfile.write(path, SR, x.astype(np.float32))
    tmp = path.with_suffix(".tmp.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(path), "-c:a", "pcm_s24le", str(tmp)],
                   check=True)
    tmp.replace(path)


def main():
    lines = []
    # Sourabh's pick (2026-10-26): laugh 3 WITHOUT the reversed breath swell, the three back to back with no pause
    picked = [(c[0], *c[1:5], False, *c[6:]) for c in CANDS if c[0] == 3]
    for i, (n, src, start, dur, rb, rev, room, desc) in enumerate(CANDS + picked):
        name = "3b" if i >= len(CANDS) else n
        one, core = build(n, src, start, dur, rb, rev, room, desc)
        one = trim_tail(one, -45)
        save(D / f"laugh-{name}.wav", one)
        # the three going away: 0 dB; -9 dB darker and farther; -20 dB very dark and far. Short gaps.
        a = one
        b = trim_tail(farther(one, -9, 2600, 1.6, 0.55, n + 10), -45)
        c = trim_tail(farther(one, -20, 1300, 2.4, 0.75, n + 20), -45)
        # each repetition starts a short gap after the previous laugh ENDS (its room tail rings on under the gap);
        # 3b: no gap, the next laugh starts as the previous one's voice ends
        gap1, gap2 = (0.0, 0.0) if name == "3b" else (0.30, 0.45)
        tb = core + int(gap1 * SR)
        tc = tb + core + int(gap2 * SR)
        tri = np.zeros(max(len(a), tb + len(b), tc + len(c)))
        for seg_, at in ((a, 0), (b, tb), (c, tc)):
            tri[at:at + len(seg_)] += seg_
        pk = np.abs(tri).max()
        if pk > 10 ** (-1 / 20):
            tri *= 10 ** (-1 / 20) / pk
        save(D / f"laugh-{name}-triple.wav", tri)
        # phone check: each repetition's phone-band level
        lv = [phone_rms(s) for s in (a, b, c)]
        full = 20 * np.log10(np.sqrt(np.mean(a ** 2)))
        lines.append(f"laugh-{name}: {len(one) / SR:.2f} s alone, triple {len(tri) / SR:.2f} s; phone-band RMS "
                     f"{lv[0]:.1f} / {lv[1]:.1f} / {lv[2]:.1f} dB (full band first {full:.1f})")
    (D / "LAUGH-LOG.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
