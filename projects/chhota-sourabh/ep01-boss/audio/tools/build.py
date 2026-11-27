"""Chhota Sourabh ep 01 "Ghar Ka Naya Boss": complete audio mix, version A (Bholu) or B (Mini).

Usage (from ep01-boss/audio): ../../../../.venv-voice/bin/python tools/build.py A|B|A2
Writes <V>-<name>.wav (master), stems/<V>/*.wav, timing-<V>.json. Everything is placed on a timeline built from
the shot table in SCRIPT-SOURABH.md, stretched to the real line lengths (the audio is the timing master).
A2 (2026-11-27, AUDIO-FIX-BRIEF.md) = A's takes and levels on the trimmed timeline: 1.41 s less no-voice stretch
after the boss line, the approved picture edits in the shot list, and every word measured on the dry clip (align.py).
"""
import io, json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
HERE = Path(__file__).resolve().parent.parent  # audio/
V = sys.argv[1]
NAME = {"A": "bholu", "B": "mini", "A2": "bholu"}[V]
A2 = V == "A2"
rng = np.random.default_rng(7)


def load(p, mono=True):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1" if mono else "2", "-ar", str(SR), "-f", "wav", "-"],
                       capture_output=True, check=True).stdout
    x, _ = sf.read(io.BytesIO(b))
    return x if mono else x.T  # stereo -> (2, n)


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-12)


def filt(x, lo=None, hi=None, order=2):
    if lo:
        x = sosfilt(butter(order, lo, "hp", fs=SR, output="sos"), x, axis=-1)
    if hi:
        x = sosfilt(butter(order, hi, "lp", fs=SR, output="sos"), x, axis=-1)
    return x


def fades(x, a=0.01, b=0.03):
    x = x.copy(); na, nb = int(a * SR), int(b * SR)
    if na: x[..., :na] *= np.linspace(0, 1, na)
    if nb: x[..., -nb:] *= np.linspace(1, 0, nb)
    return x


def active_db(x, fr=0.02):
    n = int(fr * SR); m = len(x) // n
    r = np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1))
    rd = 20 * np.log10(r + 1e-12)
    keep = rd > rd.max() - 25
    return 20 * np.log10(np.sqrt(np.mean(r[keep] ** 2)) + 1e-12)


def trim(x, pre=0.05, post=0.14):
    """cut a beat to its sound (frames over peak-40 dB) with margins; returns (audio, offset_s)"""
    n = int(0.01 * SR); m = len(x) // n
    rd = 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-12)
    on = np.where(rd > rd.max() - 40)[0]
    a = max(0, on[0] * n - int(pre * SR)); b = min(len(x), (on[-1] + 1) * n + int(post * SR))
    return fades(x[a:b], 0.008, 0.05), a / SR


# ---------- voices ----------
VO = HERE
SRCS = {  # beat -> (split folder, tempo)
    "A": {"01-papa": "fix/day-open-1", "02-boss": "A", "03-phone": "A", "04-biscuit": "A", "05-mummy": "A",
          "06-kyahua": "A", "07-bathroom": "A", "08-lekin": "B", "09-raat": "A"},
    "B": {"01-papa": "fix/day-open-1", "02-boss": "B", "03-phone": "B", "04-biscuit": "B", "05-mummy": "fix/night-B-4",
          "06-kyahua": "A", "07-bathroom": "fix/night-B-4", "08-lekin": "B", "09-raat": "fix/night-B-4"},
}[V[0]]
TEMPO = {"02-boss": 1.06}  # the hook: his line a touch quicker (natural kid read was 3.4 s)
LEVEL = {"05-mummy": -1.5, "07-bathroom": -1.0, "09-raat": -1.0, "06-kyahua": -1.0, "08-lekin": -0.5}  # LU vs scene
SPEECH = -21.0  # active-speech RMS dBFS every line is matched to before the master gain

beats = {}
for bid, folder in SRCS.items():
    p = VO / folder / "media/voice" / f"{bid}.wav"
    t = json.load(open(VO / folder / "media/voice/timing.json"))
    words = next(b for b in t["beats"] if b["id"] == bid)["words"]
    x = load(p)
    tempo = TEMPO.get(bid, 1.0)
    if tempo != 1.0:
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-af", f"atempo={tempo}", "-ac", "1", "-ar", str(SR), "-f", "wav", "-"],
                           capture_output=True, check=True).stdout
        x, _ = sf.read(io.BytesIO(b))
    x, off = trim(x)
    x = x * 10 ** ((SPEECH + LEVEL.get(bid, 0) - active_db(x)) / 20)
    speaker = "PAPA" if bid == "01-papa" else "MUMMY" if bid in ("06-kyahua", "08-lekin") else "KID"
    beats[bid] = {"x": x, "dur": len(x) / SR, "speaker": speaker,
                  "words": [{"w": w["w"], "s": w["s"] / tempo - off, "e": w["e"] / tempo - off} for w in words],
                  "src": f"{folder}/media/voice/{bid}.wav"}
    if A2:  # measure every word on the dry clip as placed (the split's own word times were off by up to 0.5 s)
        sys.path.insert(0, str(HERE / "tools")); from align import align
        beats[bid]["words"], _ = align(x, SR, [w["w"] for w in words])
        beats[bid]["words_measured"] = True

# ---------- timeline (shot table, stretched to the real lines) ----------
shots, place = [], {}
t = 0.0


def shot(sid, dur, what):
    global t
    shots.append({"id": sid, "start": round(t, 3), "end": round(t + dur, 3), "what": what}); t += dur


def line(bid, at):
    place[bid] = at
    return at + beats[bid]["dur"]


e = line("01-papa", 0.08)
if A2:  # cut 01 to 02 at Papa's line end (1.78 measured), 03 on the same frame as A (2.40)
    shot("01", 1.80, "front door, Papa's hand on his head: Papa's line")
    shot("02", 0.60, "chair edge insert: little feet dangle (hard cut, comic beat)")
else:
    shot("01", e + 0.02, "front door, Papa's hand on his head: Papa's line")
    shot("02", 0.42, "chair edge insert: little feet dangle (hard cut, comic beat)")
e = line("02-boss", t + 0.30)  # sunglasses reveal: glint + music entry in the first 0.3 s
shot("03", e - shots[-1]["end"] + 0.25, "low angle, sunglasses, chest out: boss line")
if A2:
    # the trim: 1.41 s out of the no-voice stretch (A: 04 1.40 + 05 1.80 + 06 1.20 + 07 1.10 = 5.50 s; A2: 4.09 s).
    # 06 = 1.59 puts the night cut where Hand Trolley sits in the rest before the note at 20.05 s (checked below).
    shot("04", 1.10, "reverse: Mummy stops, raises an eyebrow")
    shot("05", 1.40, "child-height wide: he slides off the chair, hands on hips (chair slide)")
    shot("06", 1.59, "over his shoulder: Mummy on the sofa with her phone (07 finger insert deleted, its time is here)")
    e = line("03-phone", t)
    shot("08", e - t + 0.30, "two-shot: phone line (his finger rises inside this shot)")
    shot("09", 2.90, "one table plate: she lays the phone face-down, then her hand travels to the biscuits (09 and 10 merged)")
else:
    shot("04", 1.40, "reverse: Mummy stops, raises an eyebrow")
    shot("05", 1.80, "child-height wide: he slides off the chair, hands on hips (chair slide)")
    shot("06", 1.20, "over his shoulder: Mummy on the sofa with her phone")
    e = line("03-phone", t + 1.10)
    shot("07", 1.10, "insert: little index finger raised")
    shot("08", e - t + 0.30, "two-shot: phone line")
    shot("09", 1.50, "close-up: she puts the phone down, amused (phone on the table)")
    shot("10", 1.40, "table insert: her hand reaches for a biscuit (plate)")
e = line("04-biscuit", t + 0.15)
shot("11", e - t + 0.20, "side medium: biscuit line")
shot("12", 1.50, "Mummy close-up: suppressed smile (hold)")
NIGHT = t
shot("13", 2.00, "NIGHT, hard cut: locked wide corridor, warm room light, dark corridor; music gone")
shot("14", 2.20, "floor level: little feet, a tentative step, stop, retreat (cloth only, no footsteps)")
e = line("05-mummy", t + 0.40)
shot("15", e - t + 0.50, "rear three-quarter, leaning out of the doorway: 'Mummy...'")
e = line("06-kyahua", t + 0.60)
her_end = place["06-kyahua"] + beats["06-kyahua"]["words"][-1]["e"]
e = line("07-bathroom", e + 0.35)
if A2:  # split: wide for her line, closer on him for his; the cut just after her last word
    cut16 = round(her_end + 0.15, 2)
    shot("16", cut16 - t, "wide: Mummy enters frame from the right: 'Kya hua boss?'")
    shot("16b", e + 0.30 - t, "closer on him at the door jamb: 'Bathroom jaana hai... saath chalo na'")
else:
    shot("16", e - t + 0.30, "Mummy enters frame: her line, then his")
e = line("08-lekin", t + 0.20)
shot("17", e - t + 0.10, "side two-shot, she bends: her line")
e = line("09-raat", t + 2.00)  # the 2 s pause he wrote
shot("18", e - t + 0.60, "MCU: 2 s pause, he looks away: his line; she smiles")
GRIP = t
shot("19", 5.30, "hands only: his tiny hand curls round two of her fingers, they walk; hold, fade")
TOTAL = t
N = int(TOTAL * SR) + 1
S = {s["id"]: s for s in shots}
FADE = 1.2 if A2 else 2.5  # picture fade at the end (approved 1.2 s for A2)


def track():
    return np.zeros((2, N))


def put(tr, x, at, gain_db=0.0, pan=0.0):
    x = np.atleast_2d(x)
    if x.shape[0] == 1:
        x = np.vstack([x[0] * np.sqrt(0.5 * (1 - pan)) * np.sqrt(2), x[0] * np.sqrt(0.5 * (1 + pan)) * np.sqrt(2)]) / np.sqrt(2)
    i = int(at * SR); n = min(x.shape[1], N - i)
    if n > 0:
        tr[:, i:i + n] += x[:, :n] * 10 ** (gain_db / 20)


def ir(rt60, wet_lp, seed):
    n = int(rt60 * SR); tt = np.arange(n) / SR
    r = np.random.default_rng(seed)
    h = r.standard_normal((2, n)) * np.exp(-6.9 * tt / rt60)
    h = filt(h, 200, wet_lp)
    h[:, :int(0.008 * SR)] = 0  # a little pre-delay
    return h / np.sqrt((h ** 2).sum(1, keepdims=True))


IR_DAY, IR_NIGHT = ir(0.45, 5000, 1), ir(0.6, 4000, 2)

# ---------- voice stem ----------
voice = track()
for bid, at in place.items():
    x = beats[bid]["x"]
    night = at >= NIGHT
    wet_db = -19 if not night else -17
    if bid == "06-kyahua":
        wet_db = -15  # she is just coming into the doorway
    dry = np.vstack([x, x]) * 0.7071  # centre (each side -3 dB)
    wet = np.vstack([fftconvolve(x, h)[:len(x) + len(h) - 1] for h in (IR_NIGHT if night else IR_DAY)])
    wet *= 10 ** (wet_db / 20)
    full = np.zeros((2, wet.shape[1])); full[:, :len(x)] += dry; full += wet
    put(voice, full, at)

# speech activity (for ducking): word spans in absolute time
spans = sorted((place[b] + w["s"], place[b] + w["e"]) for b in place for w in beats[b]["words"])
lines_abs = sorted((place[b], place[b] + beats[b]["dur"]) for b in place)


def env_from(points):
    """piecewise-linear dB envelope from [(t, dB)] -> gain per sample"""
    pts = sorted(points)
    ts = np.array([p[0] for p in pts]); ds = np.array([p[1] for p in pts])
    return 10 ** (np.interp(np.arange(N) / SR, ts, ds) / 20)


def drift(n, depth_db=2.0, rate=0.15, seed=0):
    """slow random level drift (beds ebb and flow, never a brick)"""
    r = np.random.default_rng(seed); k = int(TOTAL * rate) + 3
    pts = r.uniform(-depth_db, depth_db, k)
    return 10 ** (np.interp(np.arange(n) / SR, np.linspace(0, TOTAL, k), pts) / 20)


def under_lines(dip_db, pre=0.3, post=0.8):
    """bed dip under every spoken line"""
    pts = [(0, 0), (TOTAL, 0)]
    for a, b in lines_abs:
        pts += [(a - pre, 0), (a, dip_db), (b, dip_db), (b + post, 0)]
    # merge: take the min where windows overlap
    tgrid = np.arange(N) / SR; g = np.zeros(N)
    for a, b in lines_abs:
        seg = np.interp(tgrid, [a - pre, a, b, b + post], [0, dip_db, dip_db, 0], left=0, right=0)
        g = np.minimum(g, seg)
    return 10 ** (g / 20)


def seg(src, start, dur, mono=False):
    x = load(HERE / "src/sfx" / src, mono=mono)
    x = np.atleast_2d(x)
    i = int(start * SR)
    out = x[:, i:i + int(dur * SR)]
    if out.shape[1] < int(dur * SR):  # too short: continue from another point with a crossfade, never a loop seam
        need = int(dur * SR) - out.shape[1]
        alt = x[:, int(0.37 * x.shape[1]):][:, :need + int(SR)]
        cf = int(SR); w = np.linspace(0, 1, cf)
        out = np.hstack([out[:, :-cf], out[:, -cf:] * np.sqrt(1 - w) + alt[:, :cf] * np.sqrt(w), alt[:, cf:need + cf]])
    return out


def level(x, rel_db, ref=SPEECH):
    """set a bed to rel_db relative to speech level (RMS)"""
    return x * 10 ** ((ref + rel_db - db(x)) / 20)


# ---------- day bed (0 to NIGHT) ----------
D = NIGHT + 0.04
day = track()
fan = level(filt(seg("fs-803447_15375955.mp3", 2.0, D), 60, 3500), -34)  # faint ceiling fan, the room tone
put(day, fades(fan, 0.3, 0.02) * drift(fan.shape[1], 1.5, 0.1, 11), 0)
birds = filt(seg("fs-752071_71257.mp3", 3.0, D), 900, 7000)  # mynas and sparrows outside the window
birds = level(birds, -30) * drift(birds.shape[1], 3.0, 0.3, 12)
put(day, fades(birds, 0.5, 0.02), 0, pan=0.0)
far = level(filt(seg("fs-612272_13578264.mp3", 20.0, D), 120, 1800), -33)  # far traffic wash through the wall
put(day, fades(far * drift(far.shape[1], 2.0, 0.12, 13), 0.5, 0.02), 0)
# one far scooter pass in the long silent stretch after the hook (outside, through the wall)
sc = filt(seg("fs-450702_612689.mp3", 4.0, 4.4 if A2 else 5.0), 150, 2200)  # A2: gone before the phone line
sc = level(sc, -27) ; sc = fades(sc, 1.2, 1.5)
put(day, sc, S["04"]["start"] - 0.4)
day *= under_lines(-3.0)

# ---------- night bed (NIGHT to end) ----------
L = TOTAL - NIGHT + 0.1
night = track()
cr = level(filt(seg("fs-451946_612689.mp3", 10.0, L), 1500, 7000), -27)  # crickets through the window, far
put(night, cr * drift(cr.shape[1], 2.5, 0.2, 21), NIGHT - 0.04)
rt = level(filt(seg("fs-635732_612689.mp3", 30.0, L), 50, 2500), -33)  # quiet flat at night, far fridge hum
put(night, rt * drift(rt.shape[1], 1.5, 0.1, 22), NIGHT - 0.04)
ck = level(filt(seg("fs-434841_1738686.mp3", 5.0, L, mono=True), 400, 4500), -36)  # a wall clock in the hall
put(night, ck, NIGHT - 0.04, pan=-0.35)
night *= under_lines(-2.0)
# hard cut: 2 frames of crossfade centred on the cut
xf = int(0.066 * SR); c = int(NIGHT * SR)
w = np.clip((np.arange(N) - (c - xf // 2)) / xf, 0, 1)
day *= np.sqrt(1 - w); night *= np.sqrt(w)
# end fade of the world
endfade = np.clip((TOTAL - np.arange(N) / SR) / 2.5, 0, 1)
night *= endfade

# ---------- SFX (gaps only) ----------
sfx = track()
cues = []


def cue(name, x, at, gain_db, pan=0.0, night_room=False):
    x = np.atleast_2d(x)
    if x.shape[0] == 2: x = x.mean(0, keepdims=True)
    x = x[0]
    h = IR_NIGHT if night_room else IR_DAY
    wet = np.vstack([fftconvolve(x, hh) for hh in h]) * 10 ** (-20 / 20)
    full = np.zeros((2, wet.shape[1])); full[:, :len(x)] += np.vstack([x, x]) * 0.707; full += wet
    put(sfx, full, at, gain_db, pan)
    cues.append({"t": round(at, 3), "sound": name, "gain_db": gain_db})


def glint():
    """the sunglasses 'ting-ting': two soft bell tones (sine partials), ours"""
    out = np.zeros(int(0.7 * SR))
    for k, (f0, a) in enumerate([(2093.0, 1.0), (3136.0, 0.8)]):
        tt = np.arange(int(0.55 * SR)) / SR
        s = sum(p * np.sin(2 * np.pi * f0 * m * tt) * np.exp(-tt * d) for m, p, d in [(1, 1, 7), (2.76, 0.25, 14), (5.4, 0.08, 22)])
        i = int(k * 0.075 * SR); out[i:i + len(tt)] += a * s
    return fades(out / np.abs(out).max(), 0.002, 0.1)


s03 = S["03"]
cue("glint (sunglasses, ours)", glint(), s03["start"] - 0.02, -14)
chair = fades(load(HERE / "src/sfx/fs-232932_4211564.mp3")[int(2.75 * SR):int(3.6 * SR)], 0.01, 0.15)
cue("chair slide (Freesound 232932)", level(filt(chair, 120, 9000), -10), S["05"]["start"] + 0.45, 0)
tab = fades(load(HERE / "src/sfx/fs-552615_9961300.mp3")[int(0.33 * SR):], 0.005, 0.1)
cue("phone set down on the table (Freesound 552615)", level(tab, -12), S["09"]["start"] + 0.55, 0)


def rim_tick():
    """a fingertip touching a steel plate rim: soft contact thump + a short, damped metal ring (ours)"""
    r = np.random.default_rng(5); tt = np.arange(int(0.25 * SR)) / SR
    ring = sum(a * np.sin(2 * np.pi * f * tt + r.uniform(0, 6)) * np.exp(-tt * d)
               for f, a, d in [(1870, 1.0, 38), (3240, 0.55, 55), (4910, 0.3, 75), (6880, 0.12, 95)])
    thump = filt(r.standard_normal(len(tt)) * np.exp(-tt * 160), 200, 1600)
    x = 0.35 * ring / np.abs(ring).max() + thump / np.abs(thump).max()
    return fades(x, 0.001, 0.08)


if A2:  # the plate never moves: a soft tick at the reach instead of the slide
    cue("fingertip tick on the steel plate rim (ours)", level(rim_tick(), -20), S["09"]["start"] + 1.95, 0)
else:
    plate = fades(load(HERE / "src/sfx/fs-275584_3191786.mp3")[int(1.0 * SR):int(2.0 * SR)], 0.02, 0.2)
    cue("biscuit plate slide (Freesound 275584)", level(filt(plate, 150), -14), shots[9]["start"] + 0.45, 0)
cl = load(HERE / "src/sfx/fs-481075_6652872.mp3")
def rustle(a, d=0.45):
    return fades(filt(cl[int(a * SR):int((a + d) * SR)], 300, 8000), 0.05, 0.15)
cue("cloth rustle: tentative step (Freesound 481075)", level(rustle(1.6), -22), S["14"]["start"] + 0.5, 0, 0.1, True)
cue("cloth rustle: retreat (Freesound 481075)", level(rustle(6.9, 0.4), -24), S["14"]["start"] + 1.45, 0, 0.1, True)
cue("cloth rustle: Mummy comes to the doorway (Freesound 481075)", level(rustle(18.1, 0.6), -25), S["16"]["start"] + 0.0, 0, -0.2, True)

# ---------- music ----------
mus = track()
# day: Hand Trolley from its first note, entering on the sunglasses reveal, out at the night cut (story turn)
ht = load(HERE / "src/music/hand-trolley.mp3", mono=False)
m_in = s03["start"] - 0.02
mlen = NIGHT - m_in + 0.02
day_m = ht[:, int(0.48 * SR):int(0.48 * SR) + int(mlen * SR)]
stop_at = 0.48 + NIGHT - 0.02 - m_in  # where in the track the hard stop falls (centre of the fade-out)
if A2:  # the rest between notes in Hand Trolley is 19.93-20.04 s; the note after it starts at 20.05
    assert 19.93 <= stop_at <= 20.02, stop_at
day_m = filt(day_m, 60)
put(mus, level(day_m, 0), m_in)
# end: Reunited, soft piano, faded in after his last line under the hand grip
ru = load(HERE / "src/music/reunited.mp3", mono=False)
end_in = place["09-raat"] + beats["09-raat"]["dur"] + 0.25
end_m = ru[:, :int((TOTAL - end_in + 0.1) * SR)]
put(mus, level(end_m, 0), end_in)
# music envelope (dB re speech level): drawn ride from the line times
pts = [(0, -90), (m_in - 0.01, -90), (m_in, -9)]
for a, b in lines_abs:
    if a < m_in or a >= NIGHT: continue
    pts += [(a - 0.25, None), (a, -19), (b, -19), (b + 0.8, None)]
# fill the None points with the gap level: -9 dB (long gaps), -13 if the gap is under 2 s
fixed = []
for i, (tt, v) in enumerate(pts):
    if v is None:
        prev_end = max([b for a, b in lines_abs if b <= tt + 0.81] or [0]); nxt = min([a for a, b in lines_abs if a >= tt - 0.26] or [TOTAL])
        gap = nxt - prev_end
        v = -9 if gap >= 2.0 else -13
    fixed.append((tt, v))
fixed += [(NIGHT - 0.06, -10), (NIGHT + 0.02, -90), (end_in, -90), (end_in + 2.2, -12), (TOTAL - 2.5, -12), (TOTAL, -90)]
# the 'hook' rule: under the boss line the music sits 20 under
mus *= env_from([(tt, v) for tt, v in fixed])

# ---------- mix ----------
stems = {"voice": voice, "day": day, "night": night, "sfx": sfx, "music": mus}
mix = sum(stems.values())
# glue: gentle 2:1 over a slow RMS envelope, at most ~3 dB
rms = np.sqrt(np.convolve((mix ** 2).mean(0), np.ones(int(0.05 * SR)) / int(0.05 * SR), "same")) + 1e-9
over = np.maximum(0, 20 * np.log10(rms) - (SPEECH + 4))
gr = np.minimum(over / 2, 3.0)
mix *= 10 ** (-gr / 20)
out = HERE / "stems" / V; out.mkdir(parents=True, exist_ok=True)
for k, s in stems.items():
    sf.write(out / f"{k}.wav", s.T, SR, subtype="FLOAT")
pre = out / "premaster.wav"
sf.write(pre, mix.T, SR, subtype="FLOAT")

# master: gain to -14 LUFS integrated, then a true-peak-safe limiter, check, adjust once
def measure(p):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
    TP = float(o.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0])
    return I, TP

final = HERE / f"{V}-{NAME}.wav"
g = 0.0
I0, _ = measure(pre)
g = -14.0 - I0
for _ in range(4):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.79:attack=1:release=150:level=disabled,aresample=48000",
                    "-c:a", "pcm_s24le", str(final)], check=True)
    I, TP = measure(final)
    if abs(I + 14) <= 0.3: break
    g += -14 - I
print(f"{V}: total {TOTAL:.2f} s, night cut {NIGHT:.2f}, integrated {I:.1f} LUFS, true peak {TP:.1f} dBTP")

timing = {"version": V, "kid_voice": NAME, "total": round(TOTAL, 3), "night_cut": round(NIGHT, 3), "grip": round(GRIP, 3),
          **({"trim": {"at": round(S["04"]["start"], 3), "removed_s": 1.41, "from": "A",
                       "note": "no-voice stretch after the boss line: 04 1.40>1.10, 05 1.80>1.40, 06+07 2.30>1.59; everything after moves 1.41 s earlier"},
              "fade_out": {"start": round(TOTAL - FADE, 3), "dur": FADE},
              "words_measured": "align.py on each dry clip (Whisper word boundaries snapped to the voice's own onsets and pauses)"}
             if A2 else {}),
          "music": [{"track": "Hand Trolley (Kevin MacLeod)", "in": round(m_in, 3), "out": round(NIGHT, 3)},
                    {"track": "Reunited (Kevin MacLeod)", "in": round(end_in, 3), "out": round(TOTAL, 3)}],
          "beats": [{"id": b, "speaker": beats[b]["speaker"], "start": round(place[b], 3), "end": round(place[b] + beats[b]["dur"], 3),
                     "src": beats[b]["src"],
                     "words": [{"w": w["w"], "s": round(place[b] + w["s"], 3), "e": round(place[b] + w["e"], 3)} for w in beats[b]["words"]]}
                    for b in place],
          "shots": shots, "sfx": cues, "master": {"lufs": I, "true_peak": TP}}
(HERE / f"timing-{V}.json").write_text(json.dumps(timing, ensure_ascii=False, indent=1))
