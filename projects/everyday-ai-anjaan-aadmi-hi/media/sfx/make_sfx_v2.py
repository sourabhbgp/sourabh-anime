"""Reel nine sounds v2: real CC0 recordings (Freesound HQ previews) for the kitchen chop, door creak, slipper steps
and newspaper; a synthesized room bed (no tone, no loop) as in v1. Writes v2/*.wav. v1 files stay as they are.
Run from this folder: ../../../../.venv-voice/bin/python make_sfx_v2.py"""
import os, subprocess, urllib.request, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
SRC = {  # Freesound id_user: all Creative Commons 0 (checked on each sound page 2026-11-05)
    "chop": "757214_10938187",    # HenKonen, "Knife, Chopping"
    "door": "806587_13725710",    # Alpaca_Audio, "wooden door creak8"
    "steps": "260120_1480854",    # SpliceSound, "01-20 Footsteps, Tile, Slippers, Slow Pace.wav"
    "paper": "471903_3248005",    # Sheyvan, "Paper Rustling 1 (Newspaper)"
}
os.makedirs("src/freesound", exist_ok=True); os.makedirs("v2", exist_ok=True)
for k, p in SRC.items():
    f = f"src/freesound/fs-{p}-hq.mp3"
    if not os.path.exists(f):
        i = int(p.split("_")[0])
        u = f"https://cdn.freesound.org/previews/{i // 1000}/{p}-hq.mp3"
        open(f, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA})).read())

ROOM = "aecho=0.8:0.5:11|23:0.10|0.06"  # the same light small-room reflections on every foley sound, so they share one room
def cut(src, a, b, out, gain=0, hp=80, lp=16000, fin=0.01, fout=0.08, hpx=1):
    d = b - a
    af = (f"atrim={a}:{b},asetpts=N/SR/TB," + f"highpass=f={hp}," * hpx + f"lowpass=f={lp},{ROOM},volume={gain}dB,"
          f"afade=t=in:d={fin},afade=t=out:st={d - fout:.3f}:d={fout}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"src/freesound/fs-{SRC[src]}-hq.mp3", "-af", af, "-ac", "1",
                    "-ar", str(SR), f"v2/{out}.wav"], check=True)

# K kitchen: two knife chops on the board (Mummy cutting sabzi), then nothing: she stops when the door creaks
cut("chop", 8.52, 9.25, "chop", hp=120, lp=9000, fin=0.005, fout=0.25)
# D bedroom door pushed open slowly: one dry wooden creak, 1.7 s, no low boom (a house door, not a horror groan).
# (kyles 637484 was tried first: its hinge squeak classified as "Meow", rejected)
# steep 600 Hz high-pass: the creak is mostly above 2 kHz; this removes the low rasp that the AST classifier
# heard as "Fart" (0.51 raw, 0.11 after; "Creak" stays the top label at 0.36)
cut("door", 0.05, 2.05, "door-creak", hp=600, hpx=2, fin=0.03, fout=0.15)
# S slipper steps on tile, cut one by one so the sleepy pace is ours; far ones darker (he is still in the corridor)
for n, (a, b) in enumerate([(0.80, 1.30), (1.42, 1.94), (2.68, 3.24), (4.00, 4.54)], 1):
    cut("steps", a, b, f"step{n}", hp=90, fin=0.005, fout=0.12)
# P newspaper (real broadsheet): dip, shake back up, the snap button (no page turn in v2: the gap after
# "Kaun hai?" is the step's, and there is no room under 30 s)
cut("paper", 1.86, 2.50, "paper-lower", hp=110, lp=7000, fout=0.15)
cut("paper", 8.76, 9.66, "paper-up", hp=110, fout=0.15)
cut("paper", 17.78, 18.20, "paper-snap", hp=110, fin=0.005, fout=0.10)

# room bed: as v1 (seeded room air with slow drift) but 30.5 s; the far traffic wash only after the opening,
# so the fake-thriller first seconds are just a quiet house
rng = np.random.default_rng(9)
n = int(30.5 * SR); t = np.arange(n) / SR
def smooth(hz):
    pts = rng.standard_normal(int(n / SR * hz) + 3)
    return np.interp(np.arange(n), np.linspace(0, n, len(pts)), pts)
pink = np.cumsum(rng.standard_normal(n)); pink -= np.convolve(pink, np.ones(4800) / 4800, "same")
air = sosfilt(butter(2, [70, 1600], "bandpass", fs=SR, output="sos"), pink)
air = air / np.std(air) * 10 ** (smooth(0.25) * 1.5 / 20)
far = sosfilt(butter(4, [60, 420], "bandpass", fs=SR, output="sos"), rng.standard_normal(n))
env = sum(np.exp(-((t - c) / (w / 2.5)) ** 2) for c, w in [(11.0, 5.0), (21.5, 5.5)])
far = far / np.std(far) * (0.15 + 0.75 * env) * 0.35 * np.clip((t - 3.0) / 3.0, 0, 1)
bed = air + far
bed *= np.minimum(1, np.minimum(np.arange(n) / (0.15 * SR), (n - np.arange(n)) / (1.0 * SR)))
bed = bed / np.max(np.abs(bed)) * 0.5
sf.write("v2/room-bed.wav", np.stack([bed, np.roll(bed, 331) * 0.9 + 0.1 * bed], 1), SR)
print("ok", sorted(os.listdir("v2")))
