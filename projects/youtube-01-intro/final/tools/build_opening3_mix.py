"""Opening v3 sound + final MP4 (Sourabh 2026-10-28: while time is frozen the ONLY sounds are his footsteps and a soft
shimmer on the gold eye; no room-tone bed, only a barely-there air floor so it is never digital zero).
  hook-v5's own audio up to the cut to the floor shot (no music in the hook) -> the ladle's fall (soft air, rising)
  -> EVERYTHING cuts dead on the freeze frame -> air floor about -55 dBFS -> close flip-flop steps with a short room
  tail, the shimmer, his two half-lines.
  Option B (--music, the main version): "Disquiet" by Kevin MacLeod (CC BY 4.0, final/MUSIC.md) from S1-02i, very low,
  rising into the look back (v5)
  under his lines, very low, ducked 10 dB under speech, fading out softly after the wave.
Reads render/<name>-work/timeline.json from tools/build_opening3.py; writes render/<name>.mp4 (A) or
render/<name>-music.mp4 (B): -14 LUFS integrated, true peak <= -1 dBTP (static gain + oversampled true-peak limiter, no loudnorm).
Usage (from final/): .venv-parler/bin/python tools/build_opening3_mix.py [name] [--music]   (default opening-v3)"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy import signal

SR = 48000
HERE = Path(__file__).resolve().parent.parent
NAME = next((a for a in sys.argv[1:] if not a.startswith("--")), "opening-v3")
MUSIC = "--music" in sys.argv
WORK = HERE / f"render/{NAME}-work"
TL = json.loads((WORK / "timeline.json").read_text())
CUT = {c["cut"]: c for c in TL["cuts"]}
T = {k: c["start"] for k, c in CUT.items()}
END = TL["cuts"][-1]["end"]
FREEZE = CUT["S1-01g"]["freeze"]
N = int(END * SR)
rng = np.random.default_rng(11)
db = lambda x: 10 ** (x / 20)

AIR_FLOOR_DB = -55          # the frozen "silence": just air, never digital zero
STEP_DB = -26               # Sourabh: footsteps are mandatory whenever he walks (off-screen ones too) and important:
                            # soft close flip-flop slaps about 23 dB above the lifted air floor (-49 dBFS raw), as present
                            # as the earlier steps, clearly heard on a phone; every step must show as an earshot event
SHIMMER_DB = -33
MUSIC_FILE = HERE / "music/disquiet-kevinmacleod.mp3"
MUSIC_OFFSET = 0.9          # file s: its first note lands at about 1.0 s
MUSIC_UNDER_SPEECH = 24     # dB under his speech level while he talks (the 10 dB duck from -14 in the gaps)
MUSIC_IN_GAPS = 14


def load(path, gain_db=0.0, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-i", str(path)] + (["-t", str(dur)] if dur else []) + \
          ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64) * db(gain_db)


def put(bus, x, at):
    i = int(round(at * SR)); j = min(N, i + len(x))
    if j > i:
        bus[i:j] += x[:j - i]


def band(x, lo, hi, order=2):
    return signal.sosfilt(signal.butter(order, [lo, hi], "bandpass", fs=SR, output="sos"), x)


def rms_to(x, target_db):
    return x * db(target_db) / (np.sqrt(np.mean(x ** 2)) + 1e-12)


def slow_noise(n, rate_hz, depth):
    k = int(n / SR * rate_hz) + 3
    return 1 + depth * np.interp(np.arange(n) / SR * rate_hz, np.arange(k), rng.uniform(-1, 1, k))


def speech_level(x):
    w = int(0.4 * SR); r = np.sort([np.sqrt(np.mean(x[i:i + w] ** 2)) for i in range(0, len(x) - w, w // 2)])
    return 20 * np.log10(np.mean(r[len(r) // 2:]) + 1e-12)


voice = np.zeros(N); fx = np.zeros(N); bed = np.zeros(N); mus = np.zeros(N)

# 1. hook-v5's own audio up to the cut to the floor shot, 30 ms tail
cut1 = T["S1-01g"]
h = load(HERE / "render/hook-v5.mp4")[:int(cut1 * SR)]
f = int(0.03 * SR); h[-f:] *= np.linspace(1, 0, f)
put(voice, h, 0)

# 2. the fall: soft moving air (not a comic whoosh), rising with the ladle's speed, cut dead on the freeze frame
n = int((FREEZE - cut1) * SR); t = np.arange(n) / SR; L = n / SR
x = rng.standard_normal(n)
wh = band(x, 250, 1100) * (1 - 0.5 * (t / L)) + band(x, 1100, 4000) * (0.25 + 0.6 * (t / L) ** 1.5)
wh = wh * slow_noise(n, 10, 0.2)
wh = wh / np.max(np.abs(wh)) * db(-36 + 18 * (t / L) ** 1.8)
wh[:int(0.06 * SR)] *= np.linspace(0, 1, int(0.06 * SR))
wh[-int(0.003 * SR):] *= np.linspace(1, 0, int(0.003 * SR))
put(fx, wh, cut1)

# 3. the frozen world: an air floor about -55 dBFS from the freeze to the end (feels like silence, never zero)
n = N - int(FREEZE * SR)
air = band(rng.standard_normal(n), 300, 3000) * slow_noise(n, 0.2, 0.08)
air = rms_to(air, AIR_FLOOR_DB)
air[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))
if True:                     # QA v4 #5: lift the air floor 6 dB across the frozen walk so it is not dead air on a phone;
    walk0 = T["S1-02c"] + 0.7    # A: to his first line; B: until the score has faded in at S1-02i (it ramps out under it)
    lift_end = T["S1-03"] + 0.3 + 0.5 if not MUSIC else T["S1-02i"] + 1.5
    tt = np.arange(n) / SR + FREEZE
    lift = np.clip((tt - walk0) / 1.0, 0, 1) * np.clip((lift_end - tt) / 1.0, 0, 1)
    air = air * db(6 * (0.5 - 0.5 * np.cos(np.pi * lift)))
put(bed, air, FREEZE)


# 4. flip-flop steps on tiles where his feet land (timeline), close, with a short room tail
def make_ir(rt60=0.32):
    L = int(rt60 * SR); t = np.arange(L) / SR
    ir = band(rng.standard_normal(L), 300, 6000) * np.exp(-6.9 * t / rt60)
    ir[:int(0.012 * SR)] = 0                             # a short pre-delay: the tiles, then the walls
    return ir / np.sqrt(np.sum(ir ** 2))


IR = make_ir()


def step(level_db):
    L = int(0.26 * SR); t = np.arange(L) / SR
    x = band(rng.standard_normal(L), 1500, 5000) * np.exp(-t * 400) * 0.6
    x += np.sin(2 * np.pi * rng.uniform(160, 190) * t) * np.exp(-t * 60) * 0.5
    for d, a in [(rng.uniform(0.045, 0.06), 1.0), (rng.uniform(0.11, 0.14), 0.35)]:
        o = int(d * SR); tt = t[:L - o]
        s = band(rng.standard_normal(L - o), rng.uniform(500, 700), rng.uniform(2600, 3400)) * np.exp(-tt * 110)
        x[o:] += s * np.minimum(tt / 0.002, 1) * a * rng.uniform(0.9, 1.1)
    x = x / (np.sqrt(np.sum(x ** 2) / int(0.4 * SR)) + 1e-12) * db(level_db + rng.uniform(-1, 1))
    wet = signal.fftconvolve(x, IR)
    wet = np.concatenate([wet, np.zeros(1)])[:len(x) + len(IR)]
    dry = np.concatenate([x, np.zeros(len(IR))])
    return dry + wet * db(-15)


STEPS_ON = False             # Sourabh 2026-10-28 (v9): "remove footstep sound from everywhere" (replaces the mandatory-steps rule)
for st in TL["steps"] if STEPS_ON else []:
    put(fx, step(STEP_DB), st)

# 5. a soft shimmer on the gold eye
L = int(1.6 * SR); t = np.arange(L) / SR
sh = sum(np.sin(2 * np.pi * fr * t + rng.uniform(0, 6)) * rng.uniform(0.5, 1) for fr in [2637, 3136, 3951, 4699, 5274])
sh = sh * np.minimum(t / 0.25, 1) * np.exp(-t * 2.2)
if "S1-02g" in T:                                       # the eye shot (cut in v11)
    put(fx, sh / np.max(np.abs(sh)) * db(SHIMMER_DB), T["S1-02g"] + 0.35)

# 6. his line, split at the pause after "hoon": first half on S1-03, second on S1-03b, each 0.3 s into its cut
line = load(HERE / "voice/hero-s103-a.mp3")
SPLIT, B_ON = 3.35, 3.6
a_part = line[:int(SPLIT * SR)].copy(); b_part = line[int(SPLIT * SR):].copy()
f = int(0.02 * SR); a_part[-f:] *= np.linspace(1, 0, f); b_part[:f] *= np.linspace(0, 1, f)
g = speech_level(h[:int(5.0 * SR)]) - speech_level(line) - 1.0
A_AT, B_AT = T["S1-03"] + 0.3, T["S1-03b"] + 0.3 - (B_ON - SPLIT)
put(voice, a_part * db(g), A_AT)
put(voice, b_part * db(g), B_AT)
speech = [(A_AT + 0.0, A_AT + 3.15), (T["S1-03b"] + 0.3, T["S1-03b"] + 0.3 + 2.4)]   # where words sound

# 7. option B: the score from the reveal pull back to the end, very low, ducked under his words
if MUSIC:
    m_at = T["S1-02i"]                                  # QA v4 #5: B is the main version; the score starts softly here
    dur = END - m_at
    m = load(MUSIC_FILE, start=MUSIC_OFFSET, dur=dur + 0.1)[:int(dur * SR)]
    lvl = speech_level(line * db(g))
    m = m * db(lvl - MUSIC_IN_GAPS - speech_level(m))
    tt = np.arange(len(m)) / SR + m_at
    env = np.zeros(len(m))                              # duck curve: dip 0.25 s before a phrase, back over 0.8 s
    for s0, s1 in speech:
        dn = np.clip((tt - (s0 - 0.25)) / 0.25, 0, 1) * np.clip(1 - (tt - s1) / 0.8, 0, 1)
        env = np.maximum(env, dn)
    m = m * db(-(MUSIC_UNDER_SPEECH - MUSIC_IN_GAPS) * env)
    # very low at S1-02i, rising into the reveal: -10 dB eased up to full by the head turn (S1-02n + 0.5 s)
    rise = np.clip((tt - m_at) / (T["S1-02n"] + 0.5 - m_at), 0, 1)
    m = m * db(-10 * (0.5 + 0.5 * np.cos(np.pi * rise)))
    # QA v3 #6: 4 dB lower in the gap before his lines (from about 1.5 s after the turn to just before the first word)
    g0, g1 = T["S1-02n"] + 1.5, speech[0][0] - 0.9
    dip = np.clip((tt - g0) / 0.8, 0, 1) * np.clip((g1 - tt) / 0.8 + 1, 0, 1)
    m = m * db(-4 * (0.5 - 0.5 * np.cos(np.pi * np.clip(dip, 0, 1))))
    fi = int(3.0 * SR); m[:fi] *= np.sin(np.linspace(0, np.pi / 2, fi)) ** 2           # slow 3 s fade in
    fo = int(2.5 * SR); m[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo)) ** 2          # soft ending after the wave
    put(mus, m, m_at)

# --- master -------------------------------------------------------------------------------------------------------
mix = voice + fx + bed + mus
raw = WORK / ("mix-raw-music.wav" if MUSIC else "mix-raw.wav")
sf.write(raw, np.stack([mix, mix], 1).astype(np.float32), SR, subtype="FLOAT")


def ebu_i(path):
    """Integrated loudness by ebur128 (what QA and the final check read)."""
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    import re as _re
    return float(_re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])


# QA v6b #4: NO dynamic loudnorm (it rode the level, so kitchen and hallway steps differed). One STATIC gain for the
# whole mix, then a true-peak limiter (4x oversampled: limit at 192 kHz, ceiling -1.5 dBFS) that only touches peaks.
# The gain is iterated so the result reads -14.0 LUFS integrated; every sound keeps its level relative to the others.
mixf = WORK / ("mix-music.wav" if MUSIC else "mix.wav")
gain = -14.0 - ebu_i(raw)
for _ in range(5):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af",
                    f"volume={gain:.2f}dB,aresample=192000,alimiter=limit={10 ** (-1.5 / 20):.4f}:attack=1:release=150"
                    ":level=false,aresample=48000", "-ar", "48000", str(mixf)], check=True)
    miss = -14.0 - ebu_i(mixf)
    if abs(miss) < 0.05:
        break
    gain += miss
out = HERE / f"render/{NAME}{'-music' if MUSIC else ''}.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(WORK / "picture.mp4"), "-i", str(mixf), "-map", "0:v",
                "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                "-movflags", "+faststart", str(out)], check=True)
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
print(out, f"line gain {g:+.1f} dB, static master gain {gain:+.2f} dB")
print(e[e.rindex("Summary"):])
