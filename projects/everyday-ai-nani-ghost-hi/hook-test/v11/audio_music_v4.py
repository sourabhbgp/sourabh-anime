"""full-audio-v4 + the picked music, both sets (Sourabh decides MORE or LESS after the final):
  more = M1 M2 M3 M4 M5a M5b, less = M1 M3 M5a M5b (cue table: media/sfx/score/preview_full.py; M5b now runs to the new
  end 153.07 with a 1.5 s fade). No whole-mix squash (the preview's limiter cost 0.5 LU and flattened the slams): the cues
  are summed onto the mastered full-audio-v4; a -1.5 dBFS 4x-oversampled peak limiter only catches overs; checked after
  AAC 192k.
Writes out/full-audio-v4-more.wav and out/full-audio-v4-less.wav.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/audio_music_v4.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, uniform_filter1d

P = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(P / "media/sfx/score"))
sys.argv = sys.argv[:1]
import preview_full as PF  # noqa: E402

SR = 48000
SETS = {"more": ["M1i", "M2", "M4", "M6"], "less": ["M1i", "M2", "M4", "M6"]}  # FINAL (Sourabh): Ishikari Lore is the morning music  # Sourabh: no music in the ending or the CTA (M5b out)  # Sourabh: Long Note Four (M3) removed  # Sourabh: no music after he wakes (M5a out)
_, base = wavfile.read(P / "out/full-audio-v4.wav")
base = base.astype(np.float64) / 2.0 ** 31
END = len(base) / SR
ALL = {c[0]: c for c in [
    ("M1", "m1/src/Nu Flute.mp3", 0.0, 19.93, 42.00, 1.5, 6.0, -27.0, -27.0, -9.0),  # Sourabh: the end was instant: 6 s fade
    # Sourabh: M2 starts at the village diya (S4, the wick catches 43.57), very low, rising slowly through the fade into
    # the night and under Mummy's steps (a bridge that smooths S4 -> S5), HARD cut on the last step as before
    ("M2", "m2/src/Unseen Horrors.mp3", 0.0, 43.40, 51.94, 3.0, 0.0, -42.0, -24.0, 0.0),
    ("M3", "m2/src/Long Note Four.mp3", 0.0, 65.43, 84.50, 2.0, 0.0, -31.0, -26.0, -8.0),  # QA B#2: cut on the phone drop
    ("M4", "m2/src/Gathering Darkness.mp3", 20.0, 100.96, 108.06, 1.0, 0.0, -33.0, -20.0, 0.0),
    ("M1i", "m1/src/Ishikari Lore.mp3", 0.0, 19.93, 42.00, 1.5, 6.0, -27.0, -27.0, -9.0),  # trial: Ishikari Lore as the morning
    ("M5a", "m1/src/Nu Flute.mp3", 0.0, 127.70, 137.40, 2.5, 3.0, -27.0, -27.0, -9.0),  # trial: the flute back when he wakes, gone before the bag
    # Sourabh (horror catalogue page): Unseen Horrors under S9 (Nani unzipping the bag), cut dead before her snap
    ("M6", "m2/src/Unseen Horrors.mp3", 0.0, 113.60, 122.50, 2.0, 0.0, -30.0, -24.0, -11.0),  # sound review #6: -11 under his call
    ("M5b", "m1/src/Nu Flute.mp3", 8.0, 139.68, END, 1.0, 1.5, -30.0, -30.0, -8.0),
]}


def loud(f):
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = [l for l in r.splitlines() if l.strip().startswith("I:")][-1].split()[1]
    tp = [l for l in r.splitlines() if l.strip().startswith("Peak:")][-1].split()[1]
    return float(I), float(tp)



e = np.abs(base).mean(1)
edb = 20 * np.log10(uniform_filter1d(maximum_filter1d(e, int(0.25 * SR)), int(0.5 * SR)) + 1e-9)
for name, ids in SETS.items():
    mus = np.zeros_like(base)
    for cid in ids:
        _, f, off, a, b, fi, fo, l0, l1, dk = ALL[cid]
        L = min(int((b - a) * SR), len(base) - int(a * SR))
        m = PF.dec(PF.H / f, off, b - a + 1)[:L].astype(np.float64)
        m = m * 10 ** ((-29.0 - PF.lufs(m.mean(1))) / 20)
        g = 10 ** (np.linspace(l0, l1, L) / 20) / 10 ** (-29.0 / 20)
        g[:int(fi * SR)] *= np.linspace(0, 1, int(fi * SR)) ** 2
        k = int((fo or 0.02) * SR)
        # a real fade-out is a slow cosine (it was a squared ramp that dropped fast and felt instant, Sourabh)
        g[-k:] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2 if fo else np.linspace(1, 0, k)
        i = int(a * SR)
        if dk:
            # QA full-v4 A#4: the flute (M1/M5) ducked under the room sound too (22 dB under the voices, lost on a
            # phone): it now ducks only on the loud voice lines; M3 keeps the wide duck (the phone bell, his lines)
            lo, span = {"M1": (-16.0, 8.0), "M1i": (-16.0, 8.0), "M5a": (-16.0, 8.0), "M5b": (-16.0, 8.0), "M6": (-24.0, 10.0)}.get(cid, (-30.0, 12.0))
            act = np.clip((edb[i:i + L] - lo) / span, 0, 1)
            if cid in ("M1", "M1i", "M5a", "M5b"):  # sound review #1: hold the dip through pauses under 2 s, come back up over ~1.5 s
                act = uniform_filter1d(maximum_filter1d(act, int(2.0 * SR)), int(1.5 * SR))
            g *= 10 ** (dk * act / 20)
        if cid in ("M1", "M1i"):  # sound review #2: Mummy's far "Sourabh, utho!" (29.2-35.6): a fixed extra -9 dB, 0.5 s ramps
            tt = a + np.arange(L) / SR  # + final sound check: -4 dB under the S3 phone buzz (Nani's call set-up, 37.0-39.0)
            g *= 10 ** ((np.interp(tt, [29.2, 29.7, 35.1, 35.6], [0, -9, -9, 0])
                         + np.interp(tt, [36.7, 37.0, 39.0, 39.3], [0, -4, -4, 0])) / 20)
        mus[i:i + len(m)] += m * g[:len(m), None]
    pre = P / f"out/_v4{name}.wav"
    wavfile.write(pre, SR, ((base + mus) * 10 ** (1.1 / 20)).astype(np.float32))  # +1.1 dB global (after the sound-review trims): about -14.6 LUFS, AAC TP under -1
    out = P / f"out/full-audio-v4-{name}.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(pre), "-af",
                    "aresample=192000,alimiter=limit=0.71:level=disabled:attack=1:release=150,aresample=48000",
                    "-c:a", "pcm_s24le", str(out)], check=True)
    pre.unlink()
    aac = P / f"out/_v4{name}.m4a"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(out), "-c:a", "aac", "-b:a", "192k", str(aac)], check=True)
    print(name, "wav", loud(out), "aac", loud(aac))
    aac.unlink()
print("no music", loud(P / "out/full-audio-v4.wav"))
