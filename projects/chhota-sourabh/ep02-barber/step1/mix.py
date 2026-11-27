#!/usr/bin/env python3
"""Light sound for the step 1 rough of ep 02: shop room tone with a ceiling fan + a few foley cues (timing.json).
No music (Sourabh picks a song later), no ElevenLabs. Sources (all CC0) in SOUNDS.md, downloaded by sfx/fs.py.
Run with the repo's .venv-parler python (numpy). Usage: mix.py [name] -> mix/<name>.wav (48 kHz stereo, -16 LUFS)."""
import json
import re
import subprocess
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
SRC = HERE / "sfx/src"
SR = 48000
T = json.load(open(HERE / "timing.json"))
TOTAL = T["total"]
N = int(round(TOTAL * SR))


def load(sid, a=0.0, b=None):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC / f"fs-{sid}.wav"), "-ac", "1", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(x, np.float32).astype(np.float64)
    return x[int(a * SR): int(b * SR) if b else None].copy()


def fade(x, fi=0.005, fo=0.05):
    x = x.copy()
    i, o = int(fi * SR), int(fo * SR)
    if i: x[:i] *= np.linspace(0, 1, i)
    if o: x[-o:] *= np.linspace(1, 0, o) ** 2
    return x


def peak_to(x, db):
    return x * (10 ** (db / 20) / (np.max(np.abs(x)) + 1e-12))


def rms_to(x, db):
    return x * (10 ** (db / 20) / (np.sqrt(np.mean(x ** 2)) + 1e-12))


def bed(sid, a, filt, db):
    """A TOTAL-long bed that loops seamlessly: one extra second read past the end is crossfaded over the head."""
    x = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(TOTAL + 1.0), "-i",
                        str(SRC / f"fs-{sid}.wav"), "-af", filt, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    x = np.frombuffer(x, np.float32).astype(np.float64)
    head, tail = x[:N].copy(), x[N:N + SR]
    w = np.linspace(0, 1, len(tail))
    head[:len(tail)] = head[:len(tail)] * np.sqrt(w) + tail * np.sqrt(1 - w)
    return rms_to(head, db)


# cue name -> list of (source id, start, end, onset inside the cut, level dBFS peak); variants rotate
SNIPS = [(792726, t - 0.01, t + 0.30) for t in (0.6965, 3.2974, 5.7339, 8.0337, 9.3809, 10.2106, 12.2557)]
CUES = {
    "snip": [(s, a, b, -12) for s, a, b in SNIPS],
    "snip_soft": [(s, a, b, -19) for s, a, b in SNIPS],
    "blow": [(432170, 4.48, 4.82, -19)],
    "pickup": [(123011, 0.07, 0.50, -23)],
    "stroke": [(575858, 1.54, 1.98, -18), (575858, 15.44, 15.88, -18), (575858, 9.14, 9.58, -19)],
    "setdown": [(637747, 0.47, 1.00, -16)],  # v3: from the knock; the click at 0.105 is cut
}


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "step1-v3"
    # v2: room bed and fan 8 dB down, snips and strokes 3 dB up (step 1 QA #8)
    # room: the shop (fan whine, far traffic through the open front), 36 s in, away from the voices at its end;
    # a smooth ceiling fan under it; both darkened so nothing hisses
    room = bed(705480, 36.0, "highpass=f=70,lowpass=f=5500", -42)
    fan = bed(455671, 4.0, "highpass=f=60,lowpass=f=2500", -50)
    L = room + fan * 0.9
    R = room * 0.92 + fan
    use = {}
    for c in T["sfx"]:
        k, t = c["sound"], c["t"]
        v = CUES[k][use.get(k, 0) % len(CUES[k])]
        use[k] = use.get(k, 0) + 1
        sid, a, b, db = v
        x = fade(peak_to(load(sid, a, b), db), 0.003, min(0.12, (b - a) * 0.4))
        on = int((t - 0.01) * SR)
        seg = x[: max(0, min(len(x), N - on))]
        L[on:on + len(seg)] += seg
        R[on:on + len(seg)] += seg * 0.95
    st = np.stack([L, R], 1).astype(np.float32)
    out = HERE / "mix"
    out.mkdir(exist_ok=True)
    raw = out / f"{name}-pre.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(raw)],
                   input=st.tobytes(), check=True)
    # gain to -16 LUFS integrated, then a soft limiter so true peak stays under -1 dB
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])
    # v2: the bed is 8 dB down, so the foley peaks set the ceiling: gain toward -16 LUFS but never past a -1.5 dBFS
    # sample peak before the limiter; the reel may end quieter (the song goes on top in Edits)
    pk = 20 * np.log10(np.max(np.abs(st)) + 1e-12)
    # a fast limiter may take up to 6 dB off the snip tips (the bed alone sets the gating); more would flatten them
    g = min(-16.0 - lufs, -1.5 - pk + 6.0)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af",
                    f"volume={g:.2f}dB,alimiter=limit=0.79:attack=1:release=40:level=false",
                    "-ar", str(SR), "-c:a", "pcm_s24le", str(out / f"{name}.wav")], check=True)
    raw.unlink()
    print(f"pre {lufs:.1f} LUFS, gain {g:+.1f} dB ->", out / f"{name}.wav")


if __name__ == "__main__":
    main()
