"""Showcase sound: one finished mix (assets/mix.wav, 15.0 s, 48 kHz stereo) + the kid's voice alone for the lip flap.

Film time = voice time + 1.0 s. Lines were timed on the waveform (Whisper was late on "phone" in line 4):
  Mummy 0.20-2.13 | kid 2.63-6.70 | Mummy 7.03-10.07 | kid 10.40-12.50   (voice seconds)
Mummy is treated as behind the door (less top end, a small room, slightly right); line 3 a little clearer because the
door has opened more. Room tone is synthesized here (air + two far crickets with random pauses, slow drift): no fan,
no loop. SFX sit in gaps between words only.
Run from showcase/video with the .venv-parler python.
"""
import subprocess, json
import numpy as np

SR = 48000
DUR = 15.0
V0 = 1.0
VOICE = "../voice/take-a.mp3"
SFX = "/Users/sourabh/.agents/skills/media-use/audio/assets/sfx/"
OLD = "../../../everyday-ai-mummy-birthday-hi/media/sfx/"
KEN = OLD + "make/kenney/kenney_rpg-audio/Audio/"


def dec(path, af=None, ss=None, to=None):
    cmd = ["ffmpeg", "-v", "error"]
    if ss is not None: cmd += ["-ss", str(ss)]
    if to is not None: cmd += ["-to", str(to)]
    cmd += ["-i", path]
    if af: cmd += ["-af", af]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def lufs(x):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", "ebur128=peak=true", "-f", "null", "-"], input=x.astype(np.float32).tobytes(),
                       capture_output=True)
    t = p.stderr.decode()
    i = float(t.split("I:")[-1].split("LUFS")[0])
    pk = float(t.split("Peak:")[-1].split("dBFS")[0])
    return i, pk


def gain(db): return 10 ** (db / 20)


def fade(x, fin=0.01, fout=0.03):
    n1, n2 = int(fin * SR), int(fout * SR)
    x = x.copy()
    if n1: x[:n1] *= np.linspace(0, 1, n1)[:, None]
    if n2: x[-n2:] *= np.linspace(1, 0, n2)[:, None]
    return x


def pan(x, p):                       # p -1 left .. +1 right, equal power
    a = (p + 1) * np.pi / 4
    m = x.mean(axis=1)
    return np.stack([m * np.cos(a) * 1.414, m * np.sin(a) * 1.414], axis=1)


mix = np.zeros((int(DUR * SR), 2), np.float32)
kid = np.zeros_like(mix)


def put(buf, x, t):
    i = int(round(t * SR)); n = min(len(x), len(buf) - i)
    if n > 0: buf[i:i + n] += x[:n]


# ---------------- voices ----------------
COMP = "acompressor=threshold=-24dB:ratio=2.5:attack=6:release=140:makeup=2"
MUM1 = "highpass=f=170,equalizer=f=330:t=q:w=1.1:g=3,highshelf=f=2100:g=-11,lowpass=f=4300,aecho=0.85:0.5:19|41|67:0.32|0.2|0.11"
MUM3 = "highpass=f=150,equalizer=f=330:t=q:w=1.1:g=2,highshelf=f=2400:g=-7,lowpass=f=5600,aecho=0.85:0.5:19|41|67:0.26|0.16|0.08"
segs = [  # name, voice start, end, filter, target LUFS, pan
    ("mum1", 0.05, 2.38, COMP + "," + MUM1, -19.0, 0.42),
    ("kid2", 2.38, 6.86, COMP, -15.0, 0.0),
    ("mum3", 6.86, 10.23, COMP + "," + MUM3, -18.0, 0.36),
    ("kid4", 10.23, 12.86, COMP, -15.0, 0.0),
]
report = {}
for name, s, e, af, target, p in segs:
    x = dec(VOICE, af=af, ss=s, to=e)
    tail = np.zeros((int(0.25 * SR), 2), np.float32) if name.startswith("mum") else np.zeros((0, 2), np.float32)
    if name.startswith("mum"):       # let the room ring out past the cut
        x = dec(VOICE, af="apad=pad_dur=0.3," + af, ss=s, to=e + 0.3)
    i, _ = lufs(x)
    x = fade(x * gain(target - i), 0.015, 0.04)
    x = pan(x, p)
    put(mix, x, s + V0)
    if name.startswith("kid"): put(kid, x, s + V0)
    report[name] = round(lufs(x)[0], 1)

# ---------------- room tone (synth) ----------------
rng = np.random.default_rng(11)
n = int(DUR * SR); t = np.arange(n) / SR


def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc = a * acc + (1 - a) * x[i]; y[i] = acc
    return y


def drift(period, depth, seed):      # slow random level change, never a loop
    r = np.random.default_rng(seed)
    k = int(DUR / period) + 3
    pts = r.uniform(1 - depth, 1 + depth, k)
    return np.interp(t, np.arange(k) * period - r.uniform(0, period), pts)


tone = np.zeros((n, 2), np.float32)
for ch in range(2):
    w = rng.standard_normal(n)
    air = lp(w, 900) - lp(w, 120)                         # soft air, no low motor, no hiss
    low = lp(lp(rng.standard_normal(n), 140), 140) * 5.0   # a little room weight
    tone[:, ch] = (air * drift(2.7, 0.35, 21 + ch) + low * drift(4.1, 0.4, 31 + ch)) * 0.012
for fc, pn, seed in ((4550, -0.55, 5), (4130, -0.25, 8)):   # two far crickets, outside the window (left)
    r = np.random.default_rng(seed)
    env = np.zeros(n); tt = r.uniform(0.2, 1.2)
    while tt < DUR - 0.3:
        if r.random() < 0.78:
            for pnum in range(3):
                a0 = int((tt + pnum * 0.052) * SR); L = int(0.03 * SR)
                if a0 + L < n: env[a0:a0 + L] += np.hanning(L)
        tt += r.uniform(0.42, 0.6) if r.random() < 0.8 else r.uniform(1.2, 2.4)
    c = np.sin(2 * np.pi * fc * t + 0.6 * np.sin(2 * np.pi * 37 * t)) * env * 0.0045 * drift(3.3, 0.4, seed + 40)
    c = lp(c, 5200)
    tone += pan(np.stack([c, c], 1).astype(np.float32), pn)
tone = fade(tone, 0.25, 0.5)
mix += tone

# ---------------- SFX, each in a gap between words (film seconds) ----------------
def sfx(path, tfilm, vol_db, p=0.0, ss=None, to=None, af=None, fout=0.06):
    x = dec(path, af=af, ss=ss, to=to)
    x = fade(x, 0.004, fout) * gain(vol_db)
    put(mix, pan(x, p), tfilm)


sfx(OLD + "door-creak.mp3", 0.48, -13, p=0.6, to=0.62, fout=0.2)                     # door opens a bit more, before "Sourabh!"
sfx(KEN + "cloth2.ogg", 1.80, -6, fout=0.08)                                        # phone shoved under the blanket (gap 1.73-2.33)
sfx(SFX + "pop.mp3", 5.50, -22, to=0.2, af="asetrate=44100*1.5,aresample=48000")      # a tiny "z" (gap 5.47-5.87)
sfx(SFX + "click-soft.mp3", 7.76, -15, p=-0.1, to=0.25)                              # one eye opens (gap 7.70-8.03)
sfx(SFX + "whoosh-short.mp3", 11.10, -14, to=0.28, fout=0.1)                          # snap zoom (gap 11.07-11.40)
sfx(SFX + "impact-bass-1.mp3", 11.22, -15, to=0.5, fout=0.3)
sfx(SFX + "pop.mp3", 11.80, -13, to=0.24)                                            # the phone comes out (gap 11.77-12.07)
sfx(SFX + "whoosh-short.mp3", 13.56, -9, to=0.4, fout=0.15)                           # blanket yanked up, after the last word
sfx(KEN + "cloth1.ogg", 13.66, -3, fout=0.1)
sfx(SFX + "impact-bass-1.mp3", 13.93, -17, to=0.6, fout=0.4)                          # soft landing of the lump
sfx(SFX + "pop.mp3", 14.38, -17, to=0.2, af="asetrate=44100*1.35,aresample=48000")    # the curl pops out

# ---------------- master: to -14 LUFS, limiter under -1 dBTP ----------------
i, pk = lufs(mix)
mix *= gain(-14.0 - i)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-af", "alimiter=limit=0.84:attack=3:release=60:level=disabled", "-c:a", "pcm_s16le", "assets/mix.wav"],
               input=mix.astype(np.float32).tobytes(), check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-c:a", "pcm_s16le", "assets/voice-kid.wav"], input=kid.astype(np.float32).tobytes(), check=True)
out = dec("assets/mix.wav")
report["mix"] = lufs(out)
report["tone_only"] = round(lufs(tone * gain(-14.0 - i))[0], 1)
print(json.dumps(report))
