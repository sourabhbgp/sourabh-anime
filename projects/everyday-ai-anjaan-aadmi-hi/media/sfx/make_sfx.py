"""Reel nine sounds: four newspaper moves cut from public-domain Commons recordings, and a synthesized room bed.
Run from this folder: ../../../../.venv-voice/bin/python make_sfx.py"""
import subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 44100

def cut(src, a, b, out, gain=0, lp=9000, hp=150, pitch=0.89, fin=0.01, fout=0.06):
    # pitch < 1 lowers it (book paper -> a bigger broadsheet); light small-room reflections so it sits in the room
    d = b - a
    af = (f"atrim={a}:{b},asetpts=N/SR/TB,asetrate={int(SR*pitch)},aresample={SR},highpass=f={hp},lowpass=f={lp},"
          f"aecho=0.8:0.5:13|27:0.12|0.07,volume={gain}dB,afade=t=in:d={fin},afade=t=out:st={d/pitch - fout:.3f}:d={fout}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"src/{src}.ogg", "-af", af, "-ac", "1", "-ar", str(SR), out], check=True)

# R1 Papa turns a page without lowering the paper (after "Kaun hai?")
cut("turning-a-page", 1.16, 1.38, "paper-turn.wav", fout=0.08)
# R2 the paper comes down a little (start of the comic pause before "Aap kitne din rukenge?"): soft, darker
cut("turning-a-page", 1.70, 2.00, "paper-lower.wav", gain=-4, lp=5000, fout=0.12)
# R3 the paper goes back up with a shake (first half of the pause before the last line)
cut("book-paper-pages-assorted", 13.60, 14.15, "paper-up.wav", fout=0.12)
# R4 button: one crisp straightening snap of the paper, a beat after the last line
cut("book-paper-pages-assorted", 4.26, 4.52, "paper-snap.wav", fout=0.08)

# room bed: daytime living room, 2 PM. No tone, no loop: seeded noise shaped like room air, slow random drift,
# plus a far traffic wash through a closed window (low band only) that swells as a few vehicles pass.
rng = np.random.default_rng(9)
n = int(22.5 * SR)
def smooth(k, hz):  # slow random curve
    pts = rng.standard_normal(int(n / SR * hz) + 3)
    return np.interp(np.arange(n), np.linspace(0, n, len(pts)), pts)
pink = np.cumsum(rng.standard_normal(n)); pink -= np.convolve(pink, np.ones(4410) / 4410, "same")  # brown-ish, DC removed
air = sosfilt(butter(2, [70, 1600], "bandpass", fs=SR, output="sos"), pink)
air = air / np.std(air) * 10 ** (smooth(0, 0.25) * 1.5 / 20)  # +-1.5 dB drift
far = sosfilt(butter(4, [60, 420], "bandpass", fs=SR, output="sos"), rng.standard_normal(n))
env = np.zeros(n)
for c, w in [(3.0, 4.5), (11.5, 5.5), (18.5, 4.0)]:  # three far vehicles, slow in and out
    t = np.arange(n) / SR
    env += np.exp(-((t - c) / (w / 2.5)) ** 2)
far = far / np.std(far) * (0.25 + 0.75 * env) * 0.35
bed = air + far
bed *= np.minimum(1, np.minimum(np.arange(n) / (0.3 * SR), (n - np.arange(n)) / (1.0 * SR)))
bed = bed / np.max(np.abs(bed)) * 0.5
st = np.stack([bed, np.roll(bed, 331) * 0.9 + 0.1 * bed], 1)  # mono-safe, slightly wide
sf.write("room-bed.wav", st, SR)
print("ok")
