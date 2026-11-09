#!/usr/bin/env python3
"""Scene 6 audio (reel 8): 2 AM, his room, the camcorder tape. t=0 is film 112.90 (Scene 5's end). Total 24.0 s.
Voices: ElevenLabs takes in media/voice/s6/takes (A = young Mummy, stability 0.0; N = Nani, 1.0 / 1.0 / 0.5).
Toddler: no words, a real small child (CC0 freesound 395198), syllables re-timed into halting tries "b.. ba.. bai.. bai"
(media/sfx/s6/make_babble.py -> toddler-babble-1/2/3.wav; 3 is the pick since 2026-11-05 (3): two clipped starts, then his own uncut
"ba-ba-ba-bai"), made cuter by baby_cute.cute(): +BABY_ST st without formant preservation, softer attacks, less harsh band, baby only.
Young Mummy's "Bye nahi Amma" (no comma, one phrase): take M1 since 2026-11-05 (5) (was M2 in (4); media/voice/s6/takes/M1..M4), voiced straight
through from "nahi" into "Amma" and from "baitho" into "bol" (no gap over 20 ms at either join), no splice. Old A1 (with the comma, SPLICE) is no longer used.
Tape path: line cuts -> levelled -> (+ pats, cloth, birds inside the tape) -> wow/flutter -> tape hiss -> camcorder speaker
(band 320 Hz to 5 kHz, a small boxy peak, gentle saturation) -> his bedroom IR (RT60 0.4, wet -17 dB).
Room bed = Scene 5's room stem (stems-S4S5v9, F2), its last 6.8 s, reversed first so the join at film 112.90 is continuous, then
re-ordered, resampled pieces with long crossfades (no loop). Foley in the room: flip, play click, tape motor (CC0, media/sfx/s6).
Music: km-wounded.mp3 from pos 25.6 (its phrase note at 26.45 lands at t 16.10, the finger hold), A-relative drawn level.
Final chain as final_film.py: +G dB (G = 0.9, was 3.6: the scene sits near -15 LUFS like Scenes 1 and 2;
the room bed starts +2.7 dB and eases to 0 by 2.4 s so the join from F2 stays level), 4x oversampled alimiter 0.75, attack 1, release 150, asc.
Run from repo root: .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s6/build_s6.py [B]
  B = alternate: young Mummy +1 st only (rubberband R3, pitch and formants). Measured only, nobody has heard it."""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE); VAR = sys.argv[1] if len(sys.argv) > 1 else "A"
TOT = 24.0; N = int(TOT * SR); T = np.arange(N) / SR; A = -13.4; G = 0.9; G_S5 = 3.6   # G_S5: Scene 5 (F2) final gain, for the room join
VT = f"{PROJ}/media/voice/s6/takes"; SFX = f"{PROJ}/media/sfx"; OUT = HERE; ST = f"{OUT}/stems-{VAR}"; os.makedirs(ST, exist_ok=True)
rng = np.random.default_rng(6)

def decode(p, ss=None, dur=None, ch=1):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(dur)] if dur else []) + ["-i", p, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    return x if ch == 1 else x.reshape(-1, ch)
def butter(x, f, kind, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0)
def peq(x, f0, gdb, q):
    a_ = 10 ** (gdb / 40); w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q)
    b = [1 + al * a_, -2 * np.cos(w), 1 - al * a_]; a = [1 + al / a_, -2 * np.cos(w), 1 - al / a_]
    return signal.lfilter(np.array(b) / a[0], np.array(a) / a[0], x, axis=0)
def db2(g): return 10 ** (np.asarray(g) / 20)
def envt(knots, tt):
    ts, gs = zip(*knots); y = np.interp(tt, ts, gs)
    for (t0, g0), (t1, g1) in zip(knots[:-1], knots[1:]):   # raised cosine between knots
        m = (tt >= t0) & (tt < t1)
        if t1 > t0: u = (tt[m] - t0) / (t1 - t0); y[m] = g0 + (g1 - g0) * (1 - np.cos(np.pi * u)) / 2
    return y
def env(knots): return envt(knots, T)
def place(buf, x, t, g=1.0):
    i = int(round(t * SR)); x = x[:max(0, len(buf) - i)]; buf[i:i + len(x)] += x * g
def fade(x, a=0.01, b=0.03):
    x = x.copy(); na, nb = int(a * SR), int(b * SR)
    if na: x[:na] *= np.sin(np.linspace(0, np.pi / 2, na)) ** 2
    if nb: x[-nb:] *= np.cos(np.linspace(0, np.pi / 2, nb)) ** 2
    return x
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]; KB2, KA2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
def kp(x):   # K-weighted power (48 kHz coefficients), mono or summed channels
    y = signal.lfilter(KB2, KA2, signal.lfilter(KB1, KA1, x, axis=0), axis=0) ** 2
    return y if y.ndim == 1 else y.sum(1)
def lufs(x, a=0, b=None):   # gated (-70 abs, -10 rel) integrated loudness over [a, b] s, 0.4 s blocks
    y = kp(x)[int(a * SR):int(b * SR) if b else None]; w, h = int(.4 * SR), int(.1 * SR)
    bl = np.array([y[i:i + w].mean() for i in range(0, max(1, len(y) - w), h)]) + 1e-30; l = -0.691 + 10 * np.log10(bl)
    bl = bl[l > -70]; l2 = -0.691 + 10 * np.log10(bl.mean()); bl = bl[-0.691 + 10 * np.log10(bl) > l2 - 10]
    return float(-0.691 + 10 * np.log10(bl.mean()))
def stmax(x, a, b, w=3.0):   # max short-term (3 s) loudness of windows fully inside [a, b]; if shorter, the whole span
    y = kp(x); n = int(w * SR); s, e = int(a * SR), int(b * SR)
    if e - s <= n: return -0.691 + 10 * np.log10(y[s:e].mean() + 1e-30)
    c = np.convolve(y[s:e], np.ones(n) / n, "valid"); return float(-0.691 + 10 * np.log10(c.max() + 1e-30))
def make_ir(rt, pre_ms, seed):   # same recipe as mix_s4s5.py
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; r = np.random.default_rng(seed)
    tail = np.convolve(r.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for dd, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(dd * SR)] += g
    return ir / np.abs(ir).max() * 0.9
IR = np.stack([make_ir(0.4, 6, 7), make_ir(0.4, 6, 11)], 1)
def room_wet(m, wet_db):   # mono source in his bedroom -> stereo, dry centre + small wet
    w = np.stack([signal.fftconvolve(m, IR[:, c])[:len(m)] for c in (0, 1)], 1)
    w *= db2(wet_db) * np.sqrt((m ** 2).mean() + 1e-20) / (np.sqrt((w ** 2).mean() + 1e-20))
    return np.stack([m, m], 1) * 0.7071 + w

# ---- voice lines (take, cut a, cut b); picks first, then alternates
CUTS = {"toddler": [("babble-3", 0.0, 1.96), ("babble-1", 0.0, 2.03), ("babble-2", 0.0, 2.04)],
        "nani":    [("N2", 0.0, 3.49), ("N1", 0.0, 3.67), ("N3", 0.0, 3.75)],
        "mummy1":  [("M1", 0.0, 3.80), ("M2", 0.0, 3.86)],   # owner note (5): M1 pick (no pause after "Baitho"), M2 alt (0.12 s pause after "Baitho"); A1..A3 kept on disk
        "mummy2a": [("A2", 7.45, 8.67), ("A1", 7.46, 8.68), ("A3", 7.48, 8.66)],
        "mummy2b": [("A2", 8.89, 9.97), ("A1", 8.95, 10.02), ("A3", 8.90, 10.07)]}
PLACE = {"toddler": 3.00, "nani": 5.55, "mummy1": 9.30, "mummy2a": 14.30, "mummy2b": 17.10}
REL = {"toddler": 0.0, "nani": 0.5, "mummy1": 0.0, "mummy2a": -0.5, "mummy2b": -0.5}   # LU vs the tape line target
LINE_T = A - 1.5   # each line's loudness through the camcorder speaker, before the final +3.6
SHIFT = {"mummy1": 1.0, "mummy2a": 1.0, "mummy2b": 1.0} if VAR == "B" else {}
def rubber(x, st):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT"); subprocess.run(["rubberband", "-q", "--fine", "-p", str(st), f"{d}/i.wav", f"{d}/o.wav"], check=True, capture_output=True)
        y, _ = sf.read(f"{d}/o.wav"); return y[:len(x)]
sys.path.insert(0, HERE); from baby_cute import cute
BABY_ST, BABY_ALT = 2.0, 3.0   # toddler pitch-up (semitones, formants NOT preserved): the pick, and the alternate on the listening page
# owner note 2026-11-05 (3): "Bye nahi, Amma" in one breath. Take A1's silence after "nahi" runs 1.322 to 1.472 s of the cut (150 ms,
# floor -71 dBFS); 75 ms of it (1.340 to 1.415 + 10 ms) are removed with a 10 ms equal-power crossfade inside the silence -> about 75 ms.
SPLICE = {("mummy1", "A1"): [(1.340, 1.415, 0.010)]}
def splice(x, cuts):
    for a, b, xf in sorted(cuts, reverse=True):
        ia, ib, nx = int(a * SR), int(b * SR), int(xf * SR); u = np.linspace(0, np.pi / 2, nx)
        x = np.concatenate([x[:ia], x[ia:ia + nx] * np.cos(u) + x[ib:ib + nx] * np.sin(u), x[ib + nx:]])
    return x
def cut(name, k=0, baby_st=None):
    tk, a, b = CUTS[name][k]; x = decode(f"{SFX}/s6/toddler-{tk}.wav" if tk.startswith("babble") else f"{VT}/{tk}/take.mp3", a, b - a)
    if (name, tk) in SPLICE: x = splice(x, SPLICE[(name, tk)])
    if name == "toddler": x = cute(x, BABY_ST if baby_st is None else baby_st)
    if name in SHIFT: x = rubber(x, SHIFT[name])
    return (fade(x, 0.015, 0.04) if name != "toddler" else fade(x, 0.002, 0.03)), tk

# camcorder speaker: band + small box + presence for the phone, gentle saturation
def speaker(x, sat=True):
    y = butter(butter(x, 320, "high", 2), 300, "high", 2); y = butter(y, 5000, "low", 4)
    y = peq(y, 850, 3.0, 1.4); y = peq(y, 2800, 2.0, 1.0); y = peq(y, 180, -3, 0.8)
    pk = np.abs(y).max() + 1e-12; return (np.tanh(y / pk * 1.3) / np.tanh(1.3) * pk) if sat else y
def wow(x, seed=3):   # tape wow 0.65 Hz ~0.18 % + flutter 7 Hz ~0.04 %, through a varying delay
    t = np.arange(len(x)) / SR; r = np.random.default_rng(seed)
    d = 0.00044 * np.sin(2 * np.pi * 0.65 * t + r.uniform(0, 6)) * (1 + 0.3 * np.sin(2 * np.pi * 0.11 * t)) + 0.0000095 * np.sin(2 * np.pi * 7 * t)
    return np.interp(t - 0.001 - d, t, x)

def level_line(x):   # gain so the line, through the speaker, sits at LINE_T
    return LINE_T - lufs(speaker(x))
tape_in = np.zeros(N); timing = dict(scene="Reel 8, Scene 6", t0_film=112.90, total=TOT, variant=VAR, lines=[], foley=[], music={}, note="Measured only. Nobody has heard this mix.")
voice_only = np.zeros(N); onsets = {}
for nm in PLACE:
    x, tk = cut(nm); g = level_line(x) + REL[nm]; place(tape_in, x, PLACE[nm], db2(g)); place(voice_only, x, PLACE[nm], db2(g))
    e = 20 * np.log10(np.abs(signal.hilbert(x)) + 1e-9); e = np.convolve(e, np.ones(480) / 480, "same"); ix = np.where(e > e.max() - 30)[0]
    s, en = PLACE[nm] + ix[0] / SR, PLACE[nm] + ix[-1] / SR
    timing["lines"].append(dict(id=nm, take=tk, start=round(s, 2), end=round(en, 2), film_start=round(112.9 + s, 2), film_end=round(112.9 + en, 2), gain_db=round(g, 1)))
    onsets[nm] = (x, PLACE[nm], db2(g))
TXT = {"toddler": "TODDLER (tape): no words, baby sounds trying for one: b'.. b'.. ba-ba-ba-bai", "nani": "NANI (tape, behind the camera): Arre, bye bye? Kahan chale?",
       "mummy1": "YOUNG MUMMY (tape): Bye nahi Amma. Baitho bol raha hai.", "mummy2a": "YOUNG MUMMY (tape): Lo, baith gayi.", "mummy2b": "YOUNG MUMMY (tape): ...Kahin nahi ja rahi."}
for L in timing["lines"]: L["text"] = TXT[L["id"]]
def ffm(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float64")[0][:len(x)]
COMP = "acompressor=threshold=-21dB:ratio=3:attack=4:release=90:knee=4:makeup=1"
# re-level each line AFTER the whole tape chain (wow, compression, speaker), 3 passes, so the spread is only the drawn REL
GAIN = {nm: float(20 * np.log10(onsets[nm][2])) for nm in PLACE}; SPAN = {L["id"]: (L["start"], L["end"]) for L in timing["lines"]}
for it in range(3):
    v_ = np.zeros(N)
    for nm in PLACE: place(v_, onsets[nm][0], PLACE[nm], db2(GAIN[nm]))
    r_ = speaker(ffm(wow(v_), COMP)); lv = {nm: lufs(r_, *SPAN[nm]) for nm in PLACE}; ref = np.median([lv[nm] - REL[nm] for nm in PLACE])
    for nm in PLACE: GAIN[nm] -= (lv[nm] - REL[nm]) - ref
tape_in = np.zeros(N); voice_only = np.zeros(N)
for L in timing["lines"]:
    nm = L["id"]; place(tape_in, onsets[nm][0], PLACE[nm], db2(GAIN[nm])); place(voice_only, onsets[nm][0], PLACE[nm], db2(GAIN[nm])); L["gain_db"] = round(GAIN[nm], 1)

# pats on the charpai at the two "bai": the toddler line's syllable onsets after "Mumma"
x, t0, _ = onsets["toddler"]; e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")); edb = 20 * np.log10(e + 1e-9)
pk, _ = signal.find_peaks(edb, height=edb.max() - 12, distance=int(0.35 * SR), prominence=8)
rise = []
for p_ in pk:
    j = p_
    while j > 0 and edb[j] > edb[p_] - 15: j -= 1
    rise.append(j / SR)
bai = [r for r in rise if r > 0.75][:2]; timing["toddler_syllable_onsets"] = [round(t0 + r, 2) for r in rise]
if CUTS["toddler"][0][0].startswith("babble"):   # the tries as placed (cut list from make_babble.py)
    bj = json.load(open(f"{SFX}/s6/toddler-babble.json")); v_ = CUTS["toddler"][0][0].split("-")[1]
    timing["toddler_tries"] = [dict(t=round(t0 + c["at"], 2), what=c["what"]) for c in bj["versions"][v_]["cuts"]]; timing["toddler_source"] = bj["source"]
pats = [sf.read(f"{SFX}/hook-v3/fx-pat-{i}.wav")[0] for i in (1, 2)]
if CUTS["toddler"][0][0] == "babble-3": bai = [c["at"] for c in bj["versions"]["3"]["cuts"][1:]]   # gaps before his 2nd start and before the run
timing["toddler_processing"] = dict(take=CUTS["toddler"][0][0], pitch_st=BABY_ST, formants="not preserved (rubberband R3 --fine, no -F): a smaller child",
    attacks="softened (baby_cute.soften: onsets ramp in over about 15 to 30 ms, steady parts untouched)", eq="baby only, before the tape chain: 3.2 kHz -5 dB, high shelf 5 kHz -3 dB, 420 Hz +1.5 dB", syllables="not recut")
if ("mummy1", CUTS["mummy1"][0][0]) in SPLICE:
    timing["mummy1_splice"] = dict(take=CUTS["mummy1"][0][0], removed_ms=75, cut_at_s=[a for a, b, xf in SPLICE[("mummy1", CUTS["mummy1"][0][0])]], xfade_ms=10, scene_t=round(PLACE["mummy1"] + 1.340, 2),
        gap_after_nahi_ms=dict(before=150, after=75), note="silence after 'Bye nahi' tightened; the rest of the line moves 75 ms earlier, the line start and all later lines stay")
if CUTS["mummy1"][0][0] == "M1":
    timing["mummy1_take"] = dict(take="M1", alt="M2", text="Bye nahi Amma. Baitho bol raha hai.", request="media/voice/s6/req/mummy1-nocomma-deva.txt (Devanagari, no comma)",
        junction="nahi->Amma: no gap (min -13.3 dB re peak, 5 ms RMS; 0 ms below -30 dB), voiced through with one 14 ms periodicity flicker, small f0 step 330 -> 190 Hz, no restart",
        junction_baitho_bol="baitho->bol (cut 2.87 s, scene 12.17): no gap (min -16.8 dB re peak, 0 ms below -20 dB); the 39 ms silence at cut 2.68 s is the retroflex closure inside 'baiTho' (Whisper split test), kept",
        whisper="बाई नहीं अम्मा, बैठो बोल रहा है (बोल = bol, not बोला)", splice=None,
        note="owner note 2026-11-05 (5): no pause between nahi and Amma, none after baitho; M2 had a 0.12 s pause after Baitho, so M1. Line start stays 9.30, all later lines stay")
for i, r in enumerate(bai):
    tt = t0 + r - 0.16;   # in the small gap just before each try
    place(tape_in, pats[i] / np.abs(pats[i]).max(), tt, db2(-18 - 2 * i)); timing["foley"].append(dict(id=f"pat{i+1}", t=round(tt, 2), what="toddler's palm pats the charpai, inside the tape", src="media/sfx/hook-v3/fx-pat-%d.wav" % (i + 1)))
cl = sf.read(f"{SFX}/s4-s5/fx4-cloth-settle.wav")[0]; place(tape_in, cl / np.abs(cl).max(), 13.80, db2(-25)); timing["foley"].append(dict(id="sit", t=13.80, what="she sits beside him: cloth settles, inside the tape", src="media/sfx/s4-s5/fx4-cloth-settle.wav"))
# birds, inside the tape (CC0 690626, North India countryside), very soft
bd = decode(f"{SFX}/s6/src/fs-690626.wav", 16.0, TOT); bd = butter(bd, 1200, "high", 2); rec_birds = np.zeros(N)
bird_env = env([(0, -80), (2.0, -80), (2.9, 0), (TOT, 0)]); place(rec_birds, bd * db2(bird_env[:len(bd)]), 0.0)
# tape: wow on the recording, hiss of the playback, the camcorder speaker
tape_rec = wow(tape_in)   # voices + pats + cloth, as recorded
hiss = butter(butter(rng.standard_normal(N), 2500, "high", 2), 9000, "low", 2); hiss *= db2(-56 - 20 * np.log10(np.sqrt((hiss ** 2).mean())))
tape_up = env([(0, -90), (1.95, -90), (2.15, -14), (2.75, 0), (TOT, 0)])   # picture/sound comes up after the play click
# the camcorder's own level control: light compression on the recording (about 3 dB on the loud syllables), level restored after
tape_rec = ffm(tape_rec, COMP); vo_rec = ffm(wow(voice_only), COMP)
mk = LINE_T - np.median([lufs(speaker(vo_rec), L_['start'], L_['end']) for L_ in timing['lines']]); timing['tape_makeup_db'] = round(float(mk), 2)
b_sp = speaker(wow(rec_birds, 5), False); b_sp *= db2(LINE_T - 22 - lufs(b_sp, 3, 14))   # birds in the tape: 22 LU under the lines
h_sp = speaker(hiss, False); h_sp *= db2(LINE_T - 31 - lufs(h_sp, 3, 14))                   # playback hiss: 31 LU under the lines
tape_spk = (speaker(tape_rec) * db2(mk) + b_sp + h_sp) * db2(tape_up)
sf.write(f"{ST}/tape-birds.wav", b_sp.astype(np.float32), SR, subtype="FLOAT"); sf.write(f"{ST}/tape-hiss.wav", h_sp.astype(np.float32), SR, subtype="FLOAT")
tape_far = env([(0, 0), (18.55, 0), (20.3, -9), (23.0, -15), (TOT, -24)])   # "drops back to tiny and far" (S6-09)
tape = room_wet(tape_spk * db2(tape_far), -17)

# foley in his room (CC0, Palmcorder PV-L559 foley, tullisdr, freesound 676889)
SRC = f"{SFX}/s6/src/fs-676889.wav"
def hit(ss, du, t, lvl, what, idn, fa=0.004, fb=0.04, hp=150):
    y = fade(butter(decode(SRC, ss, du), hp, "high", 2), fa, fb); y *= db2(lvl - 20 * np.log10(np.abs(y).max() + 1e-12))
    timing["foley"].append(dict(id=idn, t=t, what=what, src=f"freesound 676889 {ss:.2f}+{du:.2f}s")); return room_wet(y, -15), t
fx = np.zeros((N, 2))
for y, t in [hit(98.15, 1.10, 0.55, -24, "camcorder flip screen swung open, hinge detents and a small snap", "flip"),
             hit(87.44, 0.20, 1.70, -17, "play button click", "play")]:
    i = int(t * SR); fx[i:i + len(y)] += y[:N - i]
m1 = decode(SRC, 29.75, 17.65); m2 = decode(SRC, 32.0, 14.0)[::-1]; XM = int(1.5 * SR); um = np.linspace(0, np.pi / 2, XM)
mo = np.concatenate([m1[:-XM], m1[-XM:] * np.cos(um) + m2[:XM] * np.sin(um), m2[XM:]]); mo = butter(mo, 120, "high", 2); mo = fade(mo, 0.01, 0.3); mo *= db2(-57 - 20 * np.log10(np.sqrt((mo[int(SR):] ** 2).mean())))
mo_env = env([(0, -90), (1.80, -90), (1.86, 0), (18.6, 0), (21.0, -4), (TOT, -6)])
place(fx, room_wet(mo * db2(mo_env[int(1.8 * SR):][:len(mo)] if False else 1), -15)[:N - int(1.80 * SR)] * db2(mo_env[int(1.8 * SR):])[:, None][:N - int(1.80 * SR)], 1.80)
timing["foley"].append(dict(id="motor", t=1.80, what="tape mechanism engages and runs (steady), to the end, lower after the tape fades", src="freesound 676889 29.75-47.4 s, then 46.0 back to 32.0 (reversed), 1.5 s crossfade"))

# room bed: Scene 5's room stem (F2 = S4S5v9), stem 56.2-63.0 (film 106.1-112.9), varied pieces
rm, _ = sf.read(f"{PROJ}/audio-s4-s5/stems-S4S5v9/room.wav", dtype="float64", always_2d=True); a_, b_ = int(56.2 * SR), int(63.0 * SR); seg = rm[a_:b_]
def rs(x, f): return signal.resample_poly(x, int(round(1000 * f)), 1000, axis=0)
pieces = [seg[::-1], rs(seg[int(1.3 * SR):], 1.013), rs(seg[::-1][int(0.7 * SR):], 0.988), rs(seg[int(2.1 * SR):], 1.006), rs(seg[::-1][int(1.9 * SR):], 0.995), rs(seg[int(0.4 * SR):], 1.009)]
XF = int(1.4 * SR); bed = pieces[0]
for p_ in pieces[1:]:
    u = np.linspace(0, np.pi / 2, XF)[:, None]; bed = np.concatenate([bed[:-XF], bed[-XF:] * np.cos(u) + p_[:XF] * np.sin(u), p_[XF:]])
bed = bed[:N]; assert len(bed) == N, len(bed)
wob = np.interp(T, np.arange(0, TOT + 3, 1.7), rng.uniform(-0.8, 0.8, len(np.arange(0, TOT + 3, 1.7))))
bed_env = env([(0, G_S5 - G), (2.4, 0), (3.2, -2), (18.4, -2), (20.5, 0.5), (TOT, 0.5)])   # under the tape a touch lower; his room's silence comes back
bed = bed * db2(wob + bed_env)[:, None]
timing["room"] = dict(src="audio-s4-s5/stems-S4S5v9/room.wav stem 56.2-63.0 s (film 106.1-112.9), first piece reversed so the join at film 112.90 runs on", pieces=6, xfade_s=1.4, resample=[1, 1.013, 0.988, 1.006, 0.995, 1.009], wobble_db=0.8)

# music: Wounded, phrase from pos 25.6 at t 15.25 (its note 26.45 -> t 16.10)
MP = 25.6; MT = 15.25; mu = decode(f"{PROJ}/music/v4/tracks/km-wounded.mp3", MP, TOT - MT + 0.5, ch=2)
mus = np.zeros((N, 2)); place(mus, mu, MT)
FACE = LINE_T - 10.3   # face level: ~10.8 dB under the lines (F2's dim room was A-8.9 under A-level speech)
g0 = FACE - stmax(mus, 19.0, 22.0)
m_env = env([(0, -90), (MT, -90), (16.0, -6.5), (17.0, -6.5), (18.3, -6.5), (20.2, 0), (21.4, 0.6), (24.0, -40)])
mus = mus * db2(g0 + m_env)[:, None]
timing["music"] = dict(file="music/v4/tracks/km-wounded.mp3", track_pos_at_t=[MT, MP], first_note_t=15.80, first_note_note='measured on the music stem (its attack at track pos ~26.15)', under_last_line_rel_face_db=-6.5, rise=[18.3, 20.2], fade=[21.4, 24.0], credit='"Wounded" Kevin MacLeod (incompetech.com), CC BY 4.0')

pre = tape + fx + bed + mus
LS = {L["id"]: L for L in timing["lines"]}
timing["beats"] = dict(tape_comes_up=[1.95, 2.75], fist_on_finger_hold=[LS["mummy2a"]["end"], LS["mummy2b"]["start"]], tape_drops_far=[18.55, 20.3], silent_face=[LS["mummy2b"]["end"], TOT])
for nm, y in [("tape", tape), ("foley", fx), ("room", bed), ("music", mus), ("pre-limiter", pre)]: sf.write(f"{ST}/{nm}.wav", y.astype(np.float32), SR, subtype="FLOAT")
vo = room_wet(speaker(vo_rec) * db2(mk) * db2(tape_far), -17); sf.write(f"{ST}/voices.wav", vo.astype(np.float32), SR, subtype="FLOAT")
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/i.wav", np.pad(pre, ((0, SR), (0, 0))), SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", f"volume={G}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
    out, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
out = out[:N]; name = "scene6-mix" if VAR == "A" else f"scene6-mix-{VAR}"; sf.write(f"{OUT}/{name}.wav", out, SR, subtype="PCM_24")

# ---- QA (measures only)
q = dict(variant=VAR, pre_peak_dbfs=round(float(20 * np.log10(np.abs(pre).max())), 1), A_ref=A, line_target=LINE_T)
def eb(p, ss=None, du=None):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats"] + (["-ss", str(ss), "-t", str(du)] if ss is not None else []) + ["-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    S = [float(s) for s in re.findall(r" S:\s*(-?[\d.]+)", r)]
    return dict(I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), tp=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]), smax=max(S), LRA=float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1]))
q["final"] = eb(f"{OUT}/{name}.wav")
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/{name}.wav", "-c:a", "aac", "-b:a", "256k", f"{d}/a.m4a"], check=True); q["after_aac"] = eb(f"{d}/a.m4a")
gg = 10 ** (G / 20); q["lines"] = []
for L in timing["lines"]:
    a, b = L["start"], L["end"]; lv = lufs(vo * gg, a, b)
    q["lines"].append(dict(id=L["id"], voice_LUFS=round(lv, 1), music_LUFS_same_span=round(lufs(mus * gg, a, b), 1) if np.abs(mus[int(a * SR):int(b * SR)]).max() > 1e-4 else None, room_fx_LUFS=round(lufs((bed + fx) * gg, a, b), 1)))
vl = np.median([x["voice_LUFS"] for x in q["lines"]]); q["voice_line_median_final"] = round(float(vl), 1)
q["music"] = {k: round(stmax(mus * gg, a, b) if True else 0, 1) for k, (a, b) in dict(hold_15p6_17p1=(15.6, 17.1), under_last_line=(17.15, 18.25), face_19_22=(19.0, 22.0), face_18p4_24=(18.4, 24.0)).items()}
q["music_under_voice_db"] = {k: round(vl - v, 1) for k, v in q["music"].items()}
q["music_before_15"] = round(float(20 * np.log10(np.abs(mus[:int(15.2 * SR)]).max() + 1e-12)), 1)
q["room_bed_LUFS_0_2"] = round(lufs(bed * gg, 0, 2.4), 1); q["room_bed_LUFS_face"] = round(lufs(bed * gg, 19, 24), 1)
s5tail = rm[int(61.0 * SR):int(63.0 * SR)]; q["s5_room_stem_LUFS_last_2s_x3.6"] = round(lufs(s5tail * 10 ** (G_S5 / 20)), 1); q["room_bed_LUFS_first_0p8s"] = round(lufs(bed * gg, 0, 0.8), 1)
q["join_step_room"] = round(float(np.abs(bed[0] - rm[b_ - 1]).max()), 6)
q["mono_corr"] = round(float(np.corrcoef(out[:, 0], out[:, 1])[0, 1]), 2)
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/{name}.wav", "-af", PH, f"{OUT}/check-phone-{VAR}.wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/{name}.wav", "-af", "pan=mono|c0=0.5*c0+0.5*c1", f"{OUT}/check-mono-{VAR}.wav"], check=True)
json.dump(timing, open(f"{OUT}/scene6-timing{'' if VAR == 'A' else '-' + VAR}.json", "w"), indent=1, ensure_ascii=False)
json.dump(q, open(f"{OUT}/qa-{VAR}.json", "w"), indent=1)
print(json.dumps(timing["lines"], ensure_ascii=False)); print(json.dumps(q, indent=0)[:3000])

# ---- alternate takes per line, for the listening page: each take through the same tape chain, same level, same final chain
if VAR == "A":
    CL = f"{PROJ}/render/s6-audio/clips"; os.makedirs(CL, exist_ok=True); alts = []
    shiftmap = {"mummy1": 1.0, "mummy2a": 1.0, "mummy2b": 1.0}
    for nm in CUTS:
        for k in range(1 if nm == "toddler" else len(CUTS[nm])):
            for sh in ([0.0, shiftmap[nm]] if nm in shiftmap and k == 0 else [BABY_ST, BABY_ALT] if nm == "toddler" else [0.0]):
                if nm == "toddler": x, tk = cut(nm, k, baby_st=sh)
                else:
                    x, tk = cut(nm, k)
                    if sh: x = rubber(x, sh)
                pad = np.zeros(int(0.35 * SR)); y = np.concatenate([pad, x, pad, pad])
                z = speaker(ffm(wow(y), COMP)); z *= db2(LINE_T + REL[nm] - lufs(z)); z = room_wet(z, -17)
                bedc = bed[int(3 * SR):int(3 * SR) + len(z)]; z = z + bedc[:len(z)]
                dry = np.stack([y, y], 1) * db2(LINE_T + REL[nm] - lufs(np.stack([y, y], 1) * 0.7071)) * 0.7071
                for tag, sig in (("tape", z), ("dry", dry)):
                    fn = f"{nm}-{tk}{'-up%g' % sh if sh else ''}-{tag}.wav"
                    with tempfile.TemporaryDirectory() as d:
                        sf.write(f"{d}/i.wav", sig, SR, subtype="FLOAT")
                        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", f"volume={G}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000", "-c:a", "pcm_s16le", f"{CL}/{fn}"], check=True)
                alts.append(dict(line=nm, take=tk, shift_st=sh, pick=(k == 0 and (not sh or (nm == "toddler" and sh == BABY_ST))), tape=f"clips/{nm}-{tk}{'-up%g' % sh if sh else ''}-tape.wav", dry=f"clips/{nm}-{tk}{'-up%g' % sh if sh else ''}-dry.wav", cut=CUTS[nm][k][1:]))
    json.dump(alts, open(f"{CL}/alts.json", "w"), indent=1)
    print("alt clips:", len(alts))
