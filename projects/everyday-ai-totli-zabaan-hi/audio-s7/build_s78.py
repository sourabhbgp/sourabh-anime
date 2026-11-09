"""Scenes 7 and 8 audio (reel 8, the last two scenes). t=0 is film 136.90 (Scene 6's silent-faded end). Total 39.5 s.
Frames (board/DIRECTOR-S7-S8.md, owner's seconds): 2.5, 4, 4.5, 4.5 | dissolve to morning 14.75-16.25 | 2.5, 4, 4, 3, 5, 5.5; fade to black 38.5-39.5.
Voices: Mummy "Bai.. bai.." = existing Scene 4 material (media/voice/s7/picks/mummy-bai-M2.wav, pick; E3 alternate; from audio-s7/mummy_cuts.py, 0 credits);
Beta "Baitha hoon, Mummy. Kahin nahi ja raha." = media/voice/s7/takes/B?.mp3 (BETA, eleven_v4, stability 0.0); her breath after = s4 smile-breath-4.
Room: Scene 4/5's own room stem for her room at night (dog-free part), the same fan alone by morning + far birds (CC0 690626).
Foley: plug click only (CC0 631541), cloth on the bed (CC0 856380, unused parts). No dog, bell, switch, steps.
Music: km-wounded.mp3 in three pieces, slow equal-power crossfades, no loop: track 0.0 at t 11.0 (the track's own soft opening; its
first piano phrase at 3.5 lands on the dissolve), 2.8 s into track 140.8+ (strings; its arrival on C at 157.0 lands at t 34.2, the hands),
then 2.4 s into the track's last chord (192.4+, C minor turning C major) for the fade. Scene 6 used 25.6-34.4, S4/S5 54-103 and 181-193.9.
Final chain as Scene 6 / final_film.py: +G dB, 4x oversampled alimiter 0.75, attack 1, release 150, asc.
Run from repo root with the voice venv python: projects/everyday-ai-totli-zabaan-hi/audio-s7/build_s78.py [TAKE] [G]   (pick: B3 2.2 0 M2; alternates B1/B2/B4 M2 and B3 E3 go to render/s7-audio/clips)"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE); sys.path.insert(0, HERE)
import s6lib as L6
from s6lib import SR, decode, butter, db2, envt, place, fade, lufs, stmax, room_wet
TAKE = sys.argv[1] if len(sys.argv) > 1 else "B3"; PICK = TAKE == "B3"; G = float(sys.argv[2]) if len(sys.argv) > 2 else 2.2; MT = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
MUM = sys.argv[4] if len(sys.argv) > 4 else "M2"; PICK = PICK and MUM == "M2"
TOT = 39.5; N = int(TOT * SR); T = np.arange(N) / SR; T0F = 136.90
def env(knots): return envt(knots, T)
FR = [("1 door, night", 2.5), ("2 tilt to the plug", 4.0), ("3 plug in", 4.5), ("4 sits, then sleeps", 4.5), ("5 morning master", 2.5), ("6 her face", 4.0),
      ("7 he wakes, watch, half up; Bai.. bai..", 4.0), ("8 he freezes, sinks back", 3.0), ("9 his line over her face", 5.0), ("10 hands, pull out, fade", 5.5)]
fr = []; t = 0.0
for nm, d in FR: fr.append(dict(frame=nm, start=round(t, 2), end=round(t + d, 2), sec=d, film_start=round(T0F + t, 2), film_end=round(T0F + t + d, 2))); t += d
assert abs(t - TOT) < 1e-6
timing = dict(scene="Reel 8, Scenes 7 and 8", t0_film=T0F, total=TOT, film_end=round(T0F + TOT, 2), frames=fr, dissolve_night_to_morning=[14.75, 16.25], fade_to_black=[38.5, 39.5],
              lines=[], foley=[], music={}, take=TAKE, note="Measured only. Nobody has heard this mix.")
def pan(m, p):   # constant power, p -1 left .. +1 right; m is stereo from room_wet
    a = (p + 1) * np.pi / 4; return m * np.array([np.cos(a), np.sin(a)]) / 0.7071
def onset_end(x, th=-35):   # first and last 10 ms frame within th dB of the peak
    h = int(0.01 * SR); e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)]); e = 20 * np.log10(e + 1e-9); ix = np.where(e > e.max() + th)[0]
    return ix[0] * 0.01, (ix[-1] + 1) * 0.01

# ---------------- voices: levels are final-mix targets before G
SPEECH = -14.3
vo = np.zeros((N, 2)); VB = {}
def tame(x):   # light line compression: only the loudest syllable peaks (3:1 above 10 dB under the line peak), like a soft level ride
    pk = np.abs(x).max(); y = x / pk * 0.89
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", y, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", "acompressor=threshold=-11dB:ratio=3:attack=4:release=90:knee=4:makeup=1", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float64")[0][:len(x)]
def peak_cap(y, dbfs):   # stem peak control before the bus: 4x oversampled limiter on the line alone (catches 1 to 3 transients per line)
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", y, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", f"aresample=192000,alimiter=limit={10 ** (dbfs / 20):.4f}:attack=1:release=60:asc=1:level=0,aresample=48000", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)[0][:len(y)]
def line(x, t, target, p, idn, text, src, wet=-18):
    x = tame(x); s, e = onset_end(x); y = room_wet(x, wet); 
    for _ in range(3): y *= db2(target - lufs(y, s, e)); y = peak_cap(y, -6.4)   # level and peak cap, 3 passes: each take lands on its target
    place(vo, pan(y, p), t)
    timing["lines"].append(dict(id=idn, text=text, src=src, start=round(t + s, 2), end=round(t + e, 2), film_start=round(T0F + t + s, 2), film_end=round(T0F + t + e, 2)))
    VB[idn] = (t + s, t + e); return t + s, t + e
MUMSRC = {"M2": ("mummy-bai-M2", 23.80, "Scene 4 take M2 as mummy-s4-cry2b, -2 st, from 1.55 s: breath in, a breathy first bai, breath, a voiced bai"),
          "E3": ("mummy-bai-E3", 23.30, "Scene 4 take E3 as mummy-s4-cry2, -3.5 st, from 1.42 s: two voiced tries, her breath between")}[MUM]
mb, _ = sf.read(f"{PROJ}/media/voice/s7/picks/{MUMSRC[0]}.wav")
line(mb, MUMSRC[1], -14.1 - G, -0.12, "mummy_bai", "MUMMY: Bai.. bai..", f"media/voice/s7/picks/{MUMSRC[0]}.wav ({MUMSRC[2]})")
bt = decode(f"{PROJ}/media/voice/s7/takes/{TAKE}.mp3"); s0, e0 = onset_end(bt); bt = fade(bt[int(max(0, s0 - 0.25) * SR):int((e0 + 0.25) * SR)], 0.03, 0.12)
BETA_ON = 29.40; s1, _ = onset_end(bt)
line(bt, BETA_ON - s1, -13.5 - G, 0.12, "beta", "BETA (off screen right, close): Baitha hoon, Mummy. Kahin nahi ja raha.", f"media/voice/s7/takes/{TAKE}.mp3")
bb, _ = sf.read(f"{PROJ}/media/voice/s4/picks/mummy-s4-smile-breath-4.wav"); bb = bb if bb.ndim == 1 else bb.mean(1)
tb = VB["beta"][1] + 0.45; y = room_wet(bb, -18); y *= db2(SPEECH - 15 - lufs(y)); place(vo, pan(y, -0.12), tb)
timing["foley"].append(dict(id="her_breath", t=round(tb, 2), what="her small wet breath after his line (almost a laugh)", src="media/voice/s4/picks/mummy-s4-smile-breath-4.wav (Scene 4 take K3, unused in the film)"))

# ---------------- room: her room at night (Scene 4/5 room stem, dog-free 18-35 s), then the same fan alone + far birds by morning
rmst, _ = sf.read(f"{PROJ}/audio-s4-s5/stems-S4S5v9/room.wav", dtype="float64", always_2d=True)
night = rmst[int(18.0 * SR):int(18.0 * SR) + int(17.0 * SR)]; night_lvl = lufs(night) + 3.6          # as heard in the film (S4/S5 final gain +3.6)
fan = decode(f"{PROJ}/media/sfx/s4-s5/fan-air-s4s5.wav", 30.0, 26.0, ch=1); fan = butter(fan, 5000, "low"); fan = np.stack([fan, np.roll(fan, 4000)], 1) * 0.7071
fan *= db2(night_lvl - 2.0 - lufs(fan)); fan = np.pad(fan, ((int(13.5 * SR), 0), (0, 0)))[:N]
bed = np.zeros((N, 2)); place(bed, night * db2(3.6), 0.0)
xu = (np.clip((T - 14.75) / 1.5, 0, 1) * np.pi / 2)   # the dissolve: equal-power night -> morning (amplitude cos / sin, no hole)
bed_n = np.sin(np.clip(T / 0.45, 0, 1) * np.pi / 2) * np.cos(xu); bed_m = np.sin(xu) * db2(env([(0, 0), (37.5, 0), (TOT, -6)]))
bed = bed * bed_n[:, None] + fan * bed_m[:, None]
B = f"{PROJ}/media/sfx/s6/src/fs-690626.wav"; b1 = decode(B, 34.0, 19.0, ch=2); b2 = decode(B, 40.0, 8.0, ch=2); XB = int(1.5 * SR); u = np.linspace(0, np.pi / 2, XB)[:, None]
birds = np.concatenate([b1[:-XB], b1[-XB:] * np.cos(u) + b2[:XB] * np.sin(u), b2[XB:]]); birds = butter(butter(birds, 1500, "high"), 6500, "low")
birds *= db2(-52.0 - lufs(birds)); bd = np.zeros((N, 2)); place(bd, birds, 14.9); bd *= db2(env([(0, -90), (14.9, -60), (17.0, 0), (37.5, 0), (TOT, -8)]))[:, None]
room = bed + bd
timing["room"] = dict(night="audio-s4-s5/stems-S4S5v9/room.wav 18-35 s (her room in Scene 4/5: fan + far frogs/insects; AST no Dog/Bark in any 4 s window)", night_LUFS_source=round(night_lvl, 1),
                      morning=dict(fan="media/sfx/s4-s5/fan-air-s4s5.wav 30-56 s, low-pass 5 kHz, 2 dB under the night bed", birds="CC0 690626 34-53 s + 40-48 s (1.5 s crossfade), band 1.5-6.5 kHz, -52 LUFS: far"),
                      fade_in=[0, 0.45], crossfade=[14.75, 16.25])

# ---------------- foley
fx = np.zeros((N, 2))
def hit(src, ss, du, t, pk, what, idn, fa=0.004, fb=0.05, hp=150, lp=None, wet=-15, p=0.0):
    y = decode(src, ss, du); y = butter(y, hp, "high"); y = butter(y, lp, "low") if lp else y; y = fade(y, fa, fb); y *= db2(pk - 20 * np.log10(np.abs(y).max() + 1e-12))
    place(fx, pan(room_wet(y, wet), p), t); timing["foley"].append(dict(id=idn, t=round(t, 2), what=what, src=f"{os.path.relpath(src, PROJ)} {ss:.2f}+{du:.2f}s", peak_dbfs=pk))
PL = f"{PROJ}/media/sfx/s7/src/fs-631541.wav"; CL = f"{PROJ}/media/sfx/hook/src/fs-856380.ogg"
hit(PL, 0.76, 0.56, 10.30 - 0.185, -21, "plug pushed into the socket: prongs touch, then the click (main click at t 10.30)", "plug_click", fa=0.01, fb=0.12, hp=200, p=0.15)
hit(CL, 26.30, 1.60, 11.45, -33, "he sits on the bed's far edge: sheet and mattress settle", "sit", fa=0.08, fb=0.4, lp=5000, p=0.1)
hit(CL, 12.20, 1.00, 22.10, -34, "he wakes, lifts his head: sheet rustle", "wake", fa=0.06, fb=0.3, lp=5000, p=0.1)
hit(CL, 29.20, 0.90, 22.75, -36, "he starts to rise: cloth shift (under her first bai)", "rise", fa=0.08, fb=0.35, lp=4500, p=0.15)
hit(CL, 41.60, 1.80, 27.15, -33, "he sinks back onto the spot", "sink_back", fa=0.1, fb=0.5, lp=5000, p=0.1)
hit(CL, 49.05, 0.60, 34.15, -42, "her fingers close round his: the faintest sheet touch", "hands", fa=0.08, fb=0.25, lp=3000, p=-0.05)

# ---------------- music: Wounded, three pieces, equal-power crossfades
W = f"{PROJ}/music/v4/tracks/km-wounded.mp3"
P = [dict(pos=0.0, t=11.0, xf=None), dict(pos=140.8, t=18.0, xf=(18.0, 20.8)), dict(pos=192.4, t=36.6, xf=(36.6, 39.0))]
mus = None
for i, p_ in enumerate(P):
    x = decode(W, p_["pos"], TOT - p_["t"] + 0.2, ch=2); y = np.zeros((N, 2)); place(y, x, p_["t"])
    if i == 0: mus = y; continue
    if i == 2: y *= db2(stmax(mus, 35.0, 36.6, 1.5) - 3.0 - stmax(y, 36.6, 38.0, 1.4))   # the last chord, raised to sit 3 dB under the arrival it follows
    a, b = p_["xf"]; uu = (np.clip((T - a) / (b - a), 0, 1) * np.pi / 2)[:, None]; mus = mus * np.cos(uu) + y * np.sin(uu)
HANDS = SPEECH + 1.0 + MT          # the strongest music: short-term max over the hands and pull out
REL = [(0, -90), (11.0, -90), (11.6, -26), (13.6, -13), (14.75, -12), (16.3, -6), (18.0, -1.5), (21.6, -0.5), (22.6, -9), (23.25, -18.5), (25.7, -18.5), (27.3, -4.5),
       (28.0, -4.5), (29.25, -16.5), (32.1, -16.5), (33.5, -3), (34.2, -1.5), (34.9, 0), (37.4, 0), (38.3, -3), (39.1, -14), (TOT, -60)]
def width(x, w):   # narrow the stereo music (as mix_s4s5.py, 0.7): mono fold-down stays close to the stereo balance
    m = x.mean(1, keepdims=True); return m + (x - m) * w
mus = width(mus, 0.7)
m_rel = env(REL); g0 = HANDS - stmax(mus * db2(m_rel)[:, None], 34.2, 38.0)
mus = mus * db2(g0 + m_rel)[:, None]
mus = peak_cap(mus, -5.9)   # the piano's loudest notes on the swell, tamed on the stem so the bus limiter barely works
timing["music"] = dict(file="music/v4/tracks/km-wounded.mp3", pieces=[dict(track_pos=p_["pos"], at_t=p_["t"], crossfade=p_["xf"]) for p_ in P],
    landmarks=dict(first_piano_phrase_track_3p5_at_t=14.5, arrival_on_C_track_157p0_at_t=round(157.0 - 140.8 + 18.0, 2), last_chord_C_major_track_194_at_t=round(194 - 192.4 + 36.6, 2)),
    level_db_rel_hands=REL, credit='"Wounded" Kevin MacLeod (incompetech.com), CC BY 4.0',
    not_reused="Scene 6 used track 25.6-34.4; Scenes 4/5 used 54-103 and 181-193.9 (faded). Here 0-9.8, 140.8-162.5, 192.4-195.3")

pre = vo + room + fx + mus
ST = f"{HERE}/stems-{TAKE}-{MUM}"; os.makedirs(ST, exist_ok=True)
for nm, y in [("voices", vo), ("room", room), ("foley", fx), ("music", mus), ("pre-limiter", pre)]: sf.write(f"{ST}/{nm}.wav", y.astype(np.float32), SR, subtype="FLOAT")
def final(x, path):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", np.pad(x, ((0, SR), (0, 0))), SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", f"volume={G}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        out, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
    out = out[:N]; sf.write(path, out, SR, subtype="PCM_24"); return out
name = f"{HERE}/scene78-mix.wav" if PICK else f"{PROJ}/render/s7-audio/clips/scene78-{TAKE}-{MUM}.wav"; os.makedirs(os.path.dirname(name), exist_ok=True)
out = final(pre, name)

# ---------------- QA (measures only)
def eb(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    S = [float(s) for s in re.findall(r" S:\s*(-?[\d.]+)", r)]
    return dict(I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), tp=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]), smax=max(S), LRA=float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1]))
q = dict(take=TAKE, G=G, pre_peak_dbfs=round(float(20 * np.log10(np.abs(pre).max())), 1), pre_peak_t=round(float(np.abs(pre).max(1).argmax() / SR), 2), final=eb(name))
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", name, "-c:a", "aac", "-b:a", "256k", f"{d}/a.m4a"], check=True); q["after_aac"] = eb(f"{d}/a.m4a")
gg = db2(G); q["lines"] = {k: dict(voice=round(lufs(vo * gg, a, b), 1), music_same_span=round(lufs(mus * gg, a, b), 1), music_stmax_span=round(stmax(mus * gg, a - 0.3, b + 0.3), 1)) for k, (a, b) in VB.items()}
q["music_stmax"] = {k: round(stmax(mus * gg, a, b), 1) for k, (a, b) in dict(s7_sits_11_15=(11.0, 14.7), morning_15_22=(15.5, 22.0), f8_gap_26_29=(26.0, 29.0), after_line_32_34=(32.1, 34.2), hands_pullout_34_38=(34.2, 38.0), fade_38_39p5=(38.2, 39.5)).items()}
q["music_min_dbfs_scene8_rms100ms"] = round(float(min(20 * np.log10(np.sqrt((mus[i:i + 4800] ** 2).mean()) + 1e-12) for i in range(int(15.5 * SR), int(38.5 * SR), 4800))), 1)
q["room_LUFS"] = dict(night=round(lufs(room * gg, 0.5, 14.5), 1), morning=round(lufs(room * gg, 16.5, 37.5), 1))
q["mono_corr"] = round(float(np.corrcoef(out[:, 0], out[:, 1])[0, 1]), 2)
q["tail_last_0p2s_dbfs"] = round(float(20 * np.log10(np.abs(out[-int(0.2 * SR):]).max() + 1e-12)), 1)
if PICK:
    PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", name, "-af", PH, f"{HERE}/check-phone.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", name, "-af", "pan=mono|c0=0.5*c0+0.5*c1", f"{HERE}/check-mono.wav"], check=True)
    json.dump(timing, open(f"{HERE}/scene78-timing.json", "w"), indent=1, ensure_ascii=False)
json.dump(q, open(f"{HERE}/qa-{TAKE}-{MUM}.json", "w"), indent=1)
print(json.dumps(timing["lines"], ensure_ascii=False)); print(json.dumps(q))
