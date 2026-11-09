"""Scenes 7+8 with the narrator ending (scene78n). Identical to the approved scene78-mix.wav up to t 38.50 (the start of the wide's fade);
from there: picture goes wide -> S9-window (outside) -> S9-house, narrator (own take, media/voice/s9/takes/<TAKE>.mp3) dry and close over the pull out,
Wounded carried on low under him (the strings piece continues past track 161.3 into the unused 161.8-174.4, a gentle ritardando by rubberband
time map so its held C at track 173.25-174.4 lands in the fade), the C-major chord of the old ending crossfaded back into the strings 38.5-40.0,
room fan thins and goes, far birds + outside air (CC0 690626, unused 19.5-29.3 + 10.6-16.0 s) come up very low. Fade to black over the last 1.2 s,
which starts 1.5 s after the narrator's last sound.
Run from repo root: .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s7/build_s78n.py [TAKE] [NARR_LUFS] [NAR_ON]   (pick: N2)"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE); sys.path.insert(0, HERE)
import s6lib as L6
from s6lib import SR, decode, butter, db2, envt, place, fade, lufs, stmax, kp, room_wet
TAKE = sys.argv[1] if len(sys.argv) > 1 else "N2"; PICK = TAKE == "N2"
NARR = float(sys.argv[2]) if len(sys.argv) > 2 else -14.8          # narrator line loudness in the final mix (LUFS over his line)
NAR_ON = float(sys.argv[3]) if len(sys.argv) > 3 else 38.90        # his first sound
G = 2.2; CUT = 38.50; T0F = 136.90; FPS = 30; SPEECH = -14.3; HANDS = SPEECH + 1.0
OLD = f"{HERE}/scene78-mix.wav"; OST = f"{HERE}/stems-B3-M2"
def sm(u): u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)
def onset_end(x, th=-35):
    h = int(0.01 * SR); e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)]); e = 20 * np.log10(e + 1e-9); ix = np.where(e > e.max() + th)[0]
    return ix[0] * 0.01, (ix[-1] + 1) * 0.01

# ---------------- narrator take: trim like the Beta line, find its length -> the clock
nt = decode(f"{PROJ}/media/voice/s9/takes/{TAKE}.mp3")
# silence tightening inside two phrases (no words touched): the take's own near-silent beat after "kahaani" and after "Aur" is shortened,
# cut in the middle of the silence (< -55 dB under the line peak), 5 ms crossfade. Take seconds:
CUTS = dict(N2=[(8.27, 8.35), (10.53, 10.65)]).get(TAKE, [])
def take_t(t): return t - sum(b - a for a, b in CUTS if b <= t)
for a, b in sorted(CUTS, reverse=True):
    ia, ib, xf = int(a * SR), int(b * SR), int(0.005 * SR); w = np.linspace(0, 1, xf)
    nt = np.concatenate([nt[:ia], nt[ia:ia + xf] * (1 - w) + nt[ib:ib + xf] * w, nt[ib + xf:]])
s0, e0 = onset_end(nt); nt = fade(nt[int(max(0, s0 - 0.25) * SR):int((e0 + 0.25) * SR)], 0.03, 0.12)
ns, ne = onset_end(nt); NAR_END = NAR_ON + (ne - ns)
FADE0 = round((NAR_END + 1.5) * FPS) / FPS; TOT = round(FADE0 + 1.2, 4); N = int(round(TOT * SR)); T = np.arange(N) / SR; L6.setup(T)
def env(k): return envt(k, T)
# picture plan (scene seconds): wide fully in = frame 1093 (approved make_s78.py: S8-10b's crossfade into S8-10c ends on frame 1092)
WIDE_IN = 1093 / FPS; WIN_X = (CUT, CUT + 1.5)
S1_END = None   # filled from the take's own sentence gap below

# ---------------- voices: approved voice stem + narrator, dry and close (no room), centre
vo, _ = sf.read(f"{OST}/voices.wav", dtype="float64", always_2d=True); vo = np.pad(vo, ((0, N - len(vo)), (0, 0)))
def tame(x):
    pk = np.abs(x).max(); y = x / pk * 0.89
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", y, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", "acompressor=threshold=-11dB:ratio=3:attack=4:release=90:knee=4:makeup=1", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float64")[0][:len(x)]
def peak_cap(y, dbfs):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", y, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", f"aresample=192000,alimiter=limit={10 ** (dbfs / 20):.4f}:attack=1:release=60:asc=1:level=0,aresample=48000", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)[0][:len(y)]
x = butter(tame(nt), 55, "high"); y = np.stack([x, x], 1) * 0.7071
for _ in range(3): y *= db2(NARR - G - lufs(y, ns, ne)); y = peak_cap(y, -6.4)
nar = np.zeros((N, 2)); place(nar, y, NAR_ON - ns); vo = vo + nar
# sentence spans in the take (take seconds, 10 ms RMS segments 40 dB under the peak, measured in media/voice/s9/analysis.json + segs.py)
SPANS0 = dict(N1=dict(sigh=(0.08, 1.10), s1=(1.14, 5.12), s2=(5.95, 8.37), s3=(8.87, 10.24)),
             N2=dict(s1=(0.07, 4.59), sigh=(5.04, 6.66), s2=(6.89, 9.52), s3=(10.12, 11.52)),
             N3=dict(s1=(0.14, 4.25), sigh=(5.01, 6.00), s2=(6.14, 8.81), s3=(9.49, 10.87)))[TAKE]
SPANS = {k: (take_t(a), take_t(b)) for k, (a, b) in SPANS0.items()}
trim0 = max(0, s0 - 0.25); off = NAR_ON - ns - trim0
S1 = (round(off + SPANS["s1"][0], 2), round(off + SPANS["s1"][1], 2)); S2 = (round(off + SPANS["s2"][0], 2), round(NAR_END, 2)); SIGH = (round(off + SPANS["sigh"][0], 2), round(off + SPANS["sigh"][1], 2))
HOUSE_X = (round(S1[1] + 0.25, 2), round(S1[1] + 1.75, 2))     # window -> house dissolve, in the breath between his sentences

# ---------------- music: the approved three pieces, then the strings carried on
W = f"{PROJ}/music/v4/tracks/km-wounded.mp3"
P = [dict(pos=0.0, t=11.0, xf=None), dict(pos=140.8, t=18.0, xf=(18.0, 20.8)), dict(pos=192.4, t=36.6, xf=(36.6, 39.0))]
TRACK_END_C = 173.25                                     # held C (track 173.25-174.4) lands at the start of the fade
r_end = 2 * (TRACK_END_C - (CUT + 122.8)) / (FADE0 - CUT) - 1     # linear ritardando 1.0 at CUT -> r_end at FADE0
SRC0 = 157.0                                             # stretch source starts at track 157.0 (= t 34.2), identity until track 161.3 (t CUT)
with tempfile.TemporaryDirectory() as d:
    src = decode(W, SRC0, 20.0, ch=2); sf.write(f"{d}/s.wav", src, SR, subtype="FLOAT")
    tt = np.arange(34.2, TOT + 0.6, 0.02); r = np.where(tt <= CUT, 1.0, np.where(tt <= FADE0, 1 + (r_end - 1) * (tt - CUT) / (FADE0 - CUT), r_end))
    trk = SRC0 + np.concatenate([[0], np.cumsum((r[1:] + r[:-1]) / 2 * 0.02)])
    with open(f"{d}/map.txt", "w") as f:
        for a, b in zip(trk, tt): f.write(f"{int(round((a - SRC0) * SR))} {int(round((b - 34.2) * SR))}\n")
    subprocess.run(["rubberband", "-q", "-3", "-M", f"{d}/map.txt", "-D", f"{tt[-1] - 34.2:.4f}", f"{d}/s.wav", f"{d}/o.wav"], check=True, capture_output=True)
    p2s, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
TRACK_AT = dict(zip(np.round(tt, 2), np.round(trk, 3)))
mus = None
for i, p_ in enumerate(P):
    x = decode(W, p_["pos"], TOT - p_["t"] + 0.2, ch=2); y = np.zeros((N, 2)); place(y, x, p_["t"])
    if i == 0: mus = y; continue
    if i == 1:   # the strings: unchanged up to CUT, then the stretched continuation (equal at CUT; 0.3 s blend)
        z = np.zeros((N, 2)); place(z, p2s, 34.2); b = sm((T - CUT) / 0.3)[:, None]; y = y * (1 - b) + z * b
    if i == 2:
        y *= db2(stmax(mus, 35.0, 36.6, 1.5) - 3.0 - stmax(y, 36.6, 38.0, 1.4))
        a, b_ = p_["xf"]; u = np.clip((T - a) / (b_ - a), 0, 1); uc = (CUT - a) / (b_ - a)
        u = np.where(T <= CUT, u, uc * (1 - sm((T - CUT) / 1.5)))          # NEW after CUT: the last chord hands back to the strings by 40.0
        uu = (u * np.pi / 2)[:, None]; mus = mus * np.cos(uu) + y * np.sin(uu); continue
    a, b_ = p_["xf"]; uu = (np.clip((T - a) / (b_ - a), 0, 1) * np.pi / 2)[:, None]; mus = mus * np.cos(uu) + y * np.sin(uu)
REL = [(0, -90), (11.0, -90), (11.6, -26), (13.6, -13), (14.75, -12), (16.3, -6), (18.0, -1.5), (21.6, -0.5), (22.6, -9), (23.25, -18.5), (25.7, -18.5), (27.3, -4.5),
       (28.0, -4.5), (29.25, -16.5), (32.1, -16.5), (33.5, -3), (34.2, -1.5), (34.9, 0), (37.4, 0), (38.3, -3), (39.1, -14)]
def width(x, w): m = x.mean(1, keepdims=True); return m + (x - m) * w
mus = width(mus, 0.7)
REL_T = REL + [(TOT, -14)]; m_rel = env(REL_T); g0 = HANDS - stmax(mus * db2(env(REL + [(39.5, -60)]))[:, None], 34.2, 38.0)
# after 39.1: a slow level ride so the music sits a steady 14 dB under him (target curve in final-mix LUFS, 1.6 s smoothing, +-6 dB)
UNDER = NARR - 14.0
TGT = [(39.1, UNDER + 1.0), (39.7, UNDER), (S1[1], UNDER), (S1[1] + 0.5, UNDER - 1.5), (S2[0] - 0.4, UNDER - 1.5), (S2[0], UNDER), (S2[1], UNDER),
       (S2[1] + 1.1, UNDER + 4.0), (FADE0, UNDER + 4.0), (TOT, UNDER - 40)]
pw = kp(mus * db2(g0 + G)); wn = int(1.6 * SR); win = np.hanning(wn); win /= win.sum()
Lr = -0.691 + 10 * np.log10(np.convolve(pw, win, "same") + 1e-12)
ride = np.clip(envt(TGT, T) - Lr, -45, 6); ride = np.convolve(np.pad(ride, (wn // 2, wn // 2), mode="edge"), win, "same")[wn // 2:wn // 2 + N]
bl = sm((T - 39.1) / 0.6); rel = np.where(T <= 39.1, m_rel, m_rel * (1 - bl) + ride * bl)
fade_out = np.where(T < FADE0, 1.0, np.cos(np.clip((T - FADE0) / (TOT - FADE0), 0, 1) * np.pi / 2) ** 2)   # the picture's fade
mus = mus * (db2(g0 + rel) * fade_out)[:, None]
mus = peak_cap(mus, -5.9)

# ---------------- room: as approved to CUT; then the fan thins and goes, far birds + outside air come up
rmst, _ = sf.read(f"{PROJ}/audio-s4-s5/stems-S4S5v9/room.wav", dtype="float64", always_2d=True)
night = rmst[int(18.0 * SR):int(18.0 * SR) + int(17.0 * SR)]; night_lvl = lufs(night) + 3.6
fan = decode(f"{PROJ}/media/sfx/s4-s5/fan-air-s4s5.wav", 30.0, 26.0 + TOT - 39.5, ch=1); fan = butter(fan, 5000, "low"); fan = np.stack([fan, np.roll(fan, 4000)], 1) * 0.7071
fan *= db2(night_lvl - 2.0 - lufs(fan[:int(26.0 * SR)])); fan = np.pad(fan, ((int(13.5 * SR), 0), (0, 0)))[:N]
fan = np.pad(fan, ((0, N - len(fan)), (0, 0)))
lp = sm((T - CUT) / 1.5)[:, None]; fan = fan * (1 - lp) + butter(fan, 1100, "low") * lp * 1.2      # through the window: duller
bed = np.zeros((N, 2)); place(bed, night * db2(3.6), 0.0)
xu = (np.clip((T - 14.75) / 1.5, 0, 1) * np.pi / 2)
bed_n = np.sin(np.clip(T / 0.45, 0, 1) * np.pi / 2) * np.cos(xu)
bed_m = np.sin(xu) * db2(env([(0, 0), (37.5, 0), (39.5, -6), (40.5, -11), (42.0, -18), (S1[1] + 1.0, -28), (HOUSE_X[1] + 0.5, -80), (TOT, -80)]))
bed = bed * bed_n[:, None] + fan * bed_m[:, None]
B = f"{PROJ}/media/sfx/s6/src/fs-690626.wav"; b1 = decode(B, 34.0, 19.0, ch=2); b2 = decode(B, 40.0, 8.0, ch=2); XB = int(1.5 * SR); u = np.linspace(0, np.pi / 2, XB)[:, None]
birds = np.concatenate([b1[:-XB], b1[-XB:] * np.cos(u) + b2[:XB] * np.sin(u), b2[XB:]]); birds = butter(butter(birds, 1500, "high"), 6500, "low")
birds *= db2(-52.0 - lufs(birds)); bd = np.zeros((N, 2)); place(bd, birds, 14.9)
bd *= db2(env([(0, -90), (14.9, -60), (17.0, 0), (37.5, 0), (39.5, -8), (40.3, -30), (40.38, -90), (TOT, -90)]))[:, None]
OUT0 = 38.8; OUTLV = -47.0                                  # outside: the same countryside recording, unused 19.5-29.3 s then 10.6-16 s (the chirping parts, few squawks), wider band, very low
oa = decode(B, 19.5, 9.8, ch=2); ob = decode(B, 10.6, TOT - OUT0 - 9.8 + 1.0 + 0.1, ch=2); XO = int(1.0 * SR); uo = np.linspace(0, np.pi / 2, XO)[:, None]
ou = np.concatenate([oa[:-XO], oa[-XO:] * np.cos(uo) + ob[:XO] * np.sin(uo), ob[XO:]]); ou = butter(butter(ou, 180, "high"), 8000, "low"); ou = L6.peq(ou, 5000, -3.0, 0.7)
ou *= db2(OUTLV - lufs(ou)); od = np.zeros((N, 2)); place(od, ou, OUT0)
od *= (db2(env([(0, -90), (OUT0, -40), (40.2, -6), (41.5, 0), (TOT, 0)])) * fade_out)[:, None]
od[T < OUT0] = 0
room = bed + bd + od
room[T >= CUT] *= np.where(T[T >= CUT] < FADE0, 1.0, fade_out[T >= CUT])[:, None]

fx, _ = sf.read(f"{OST}/foley.wav", dtype="float64", always_2d=True); fx = np.pad(fx, ((0, N - len(fx)), (0, 0)))
pre = vo + room + fx + mus
ST = f"{HERE}/stems-n-{TAKE}"; os.makedirs(ST, exist_ok=True)
for nm, z in [("voices", vo), ("narrator", nar), ("room", room), ("foley", fx), ("music", mus), ("pre-limiter", pre)]: sf.write(f"{ST}/{nm}.wav", z.astype(np.float32), SR, subtype="FLOAT")
oldpre, _ = sf.read(f"{OST}/pre-limiter.wav", dtype="float64", always_2d=True); nC = int(CUT * SR)
pre_diff = float(20 * np.log10(np.abs(pre[:nC - int(0.005 * SR)] - oldpre[:nC - int(0.005 * SR)]).max() + 1e-12))
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/i.wav", np.pad(pre, ((0, SR), (0, 0))), SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", f"volume={G}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
    out, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
out = out[:N]; old, _ = sf.read(OLD, dtype="float64", always_2d=True)
join_step = float(20 * np.log10(np.abs(out[nC - 48:nC] - old[nC - 48:nC]).max() + 1e-12))
render_diff = float(20 * np.log10(np.abs(out[:nC - 480] - old[:nC - 480]).max() + 1e-12))
out[:nC] = old[:nC]                                           # bit-identical to the approved mix before CUT
name = f"{HERE}/scene78n-mix.wav" if PICK else f"{PROJ}/render/s7-audio/n-clips/scene78n-{TAKE}.wav"; os.makedirs(os.path.dirname(name), exist_ok=True)
sf.write(name, out, SR, subtype="PCM_24")
chk, _ = sf.read(name, dtype="float64", always_2d=True); identical = bool(np.array_equal(chk[:nC], old[:nC]))

# ---------------- timing + QA
fr = dict(wide_fully_in=round(WIDE_IN, 3), wide_to_window_dissolve=list(WIN_X), window_fully_in_camera_outside=WIN_X[1], window_to_house_dissolve=list(HOUSE_X),
          house_fully_in=HOUSE_X[1], fade_to_black=[round(FADE0, 3), TOT])
timing = dict(scene="Reel 8, Scenes 7 and 8 with the narrator ending (scene78n)", t0_film=T0F, total=TOT, film_end=round(T0F + TOT, 2),
              identical_to_approved_until=CUT, approved_mix="audio-s7/scene78-mix.wav (39.5 s; frames and lines before 38.5 as scene78-timing.json)",
              narrator=dict(take=TAKE, src=f"media/voice/s9/takes/{TAKE}.mp3", silence_cuts_take_seconds=CUTS, text="Jab hum bol nahi paate the, tab bhi Maa samajh leti thi. Sourabh ki ye kahaani apno tak pahunchaiye. Aur follow kijiye.",
                            start=min(round(NAR_ON, 2), S1[0]), end=round(NAR_END, 2), film_start=round(T0F + min(NAR_ON, S1[0]), 2), film_end=round(T0F + NAR_END, 2),
                            sentence_1=list(S1), sigh=list(SIGH), sentence_2_and_3=list(S2)),
              picture=fr, picture_film={k: (round(T0F + v, 2) if isinstance(v, float) else [round(T0F + a, 2) for a in v]) for k, v in fr.items()},
              music=dict(file="music/v4/tracks/km-wounded.mp3", after_cut="the strings piece (track 140.8 at t 18.0) carried on from track 161.3 at t 38.5 into unused 161.8-174.4; the old last chord (track 192.4 piece) "
                         "crossfaded back into it 38.5-40.0; linear ritardando by rubberband time map, rate 1.00 at 38.5 to %.3f at the fade; its held C (track 173.25) at the fade start" % r_end,
                         track_at={str(k): TRACK_AT.get(round(k, 2)) for k in (CUT, 40.0, S1[1], S2[0], round(FADE0, 2))}, level_under_narrator_LUFS=UNDER,
                         credit='"Wounded" Kevin MacLeod (incompetech.com), CC BY 4.0'),
              room=dict(fan="fan thins (low-pass 1.1 kHz) from 38.5 and is gone by the house", birds_old="approved far birds out by 40.4",
                        outside="CC0 freesound 690626 (North India countryside birds) 19.5-29.3 s + 10.6-16.0 s (1 s crossfade), 180 Hz-8 kHz, -3 dB at 5 kHz, %.0f LUFS before the +2.2 dB master, in from 38.6, full by 41.5" % OUTLV),
              note="Measured only. Nobody has heard this mix.")
def eb(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    return dict(I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), tp=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]), LRA=float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1]))
q = dict(take=TAKE, NARR=NARR, NAR_ON=NAR_ON, total=TOT, identical_before_cut=identical, render_vs_approved_before_cut_dbfs=round(render_diff, 1), join_step_dbfs=round(join_step, 1),
         pre_vs_approved_pre_dbfs=round(pre_diff, 1), final=eb(name), r_end=round(r_end, 3))
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", name, "-c:a", "aac", "-b:a", "256k", f"{d}/a.m4a"], check=True); q["after_aac"] = eb(f"{d}/a.m4a")
gg = db2(G)
def st_series(x, a, b, w=3.0, hop=0.1): return [-0.691 + 10 * np.log10(kp(x[int(t * SR):int((t + w) * SR)]).mean() + 1e-30) for t in np.arange(a, b - w + 1e-6, hop)]
def mom_series(x, a, b, w=0.4, hop=0.1): return np.array([-0.691 + 10 * np.log10(kp(x[int(t * SR):int((t + w) * SR)]).mean() + 1e-30) for t in np.arange(a, b - w + 1e-6, hop)])
q["narrator"] = {k: dict(voice=round(lufs(nar * gg, a, b), 1), music=round(lufs(mus * gg, a, b), 1), music_stmax=round(stmax(mus * gg, a, b), 1), voice_minus_music=round(lufs(nar * gg, a, b) - lufs(mus * gg, a, b), 1))
                 for k, (a, b) in dict(sentence_1=S1, sentence_2_3=S2, whole=(NAR_ON, NAR_END)).items()}
vm = mom_series(nar * gg, NAR_ON, NAR_END); mm = mom_series(mus * gg, NAR_ON, NAR_END); on = vm > vm.max() - 12
q["narrator"]["momentary_voice_minus_music_min_where_voiced"] = round(float((vm - mm)[on].min()), 1)
q["sigh"] = dict(voice=round(lufs(nar * gg, *SIGH), 1), music=round(lufs(mus * gg, *SIGH), 1))
q["music_momentary_min_dbfs_from_cut"] = round(float(min(20 * np.log10(np.sqrt((mus[i:i + 4800] ** 2).mean()) + 1e-12) for i in range(nC, int(FADE0 * SR), 4800))), 1)
q["room_LUFS"] = dict(room_before=round(lufs(room * gg, 36.0, 38.5), 1), window=round(lufs(room * gg, WIN_X[1], HOUSE_X[0]), 1), house=round(lufs(room * gg, HOUSE_X[1], FADE0), 1))
q["tail_last_0p1s_dbfs"] = round(float(20 * np.log10(np.abs(out[-int(0.1 * SR):]).max() + 1e-12)), 1)
q["mono_corr_tail"] = round(float(np.corrcoef(out[nC:, 0], out[nC:, 1])[0, 1]), 2)
json.dump(q, open(f"{HERE}/qa-n-{TAKE}.json", "w"), indent=1)
if PICK: json.dump(timing, open(f"{HERE}/scene78n-timing.json", "w"), indent=1, ensure_ascii=False)
else: json.dump(timing, open(f"{PROJ}/render/s7-audio/n-clips/scene78n-{TAKE}-timing.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(timing["narrator"], ensure_ascii=False)); print(json.dumps(fr)); print(json.dumps(q))
k = int(np.argmin(np.where(on, vm - mm, 99))); print("worst momentary voice-music at t", round(NAR_ON + k * 0.1, 1), round(float(vm[k]), 1), round(float(mm[k]), 1))
