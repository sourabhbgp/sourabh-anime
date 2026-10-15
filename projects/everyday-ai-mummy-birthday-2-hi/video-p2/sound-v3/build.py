# v3 sound pass: builds the four reel-wide stems from the scene stems WITHOUT touching any scene folder.
#   out/join-tmp-v3/voice.wav  dialogue after ride + light compression + perspective + dialogue peak control (pre-G1 scale)
#   out/join-tmp-v3/foley.wav  scene foley (+ S1/S6 clang shaping, S3 lift)                              (pre-G1 scale)
#   out/join-tmp-v3/room.wav   the room-sound trial, synthesized per location (room.py)                   (pre-G1 scale)
#   out/join-tmp-v3/music.wav  the v2 music chain (same stems, same 5 ms joins) + v3 envelope fixes        (final scale before X)
#   out/join-tmp-v3/lines.json every dialogue phrase: scene, reel time, group, ride gain, LUFS before/after
# Usage (from the P2 root, .venv-voice python): build.py S1DIR D1 .. D9 [XEST_dB]
import sys, os, json, subprocess, tempfile, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import room as ROOM

V = "video-p2"; T = os.environ.get("JT", "out/join-tmp-v3"); os.makedirs(T, exist_ok=True)   # JT: the tmp dir (join_full_v3.sh)
s1 = sys.argv[1]; D = [float(x) for x in sys.argv[2:11]]; XEST = float(sys.argv[11]) if len(sys.argv) > 11 else 1.5
L = [int(round(d * SR)) for d in D]; OFF = np.concatenate([[0], np.cumsum(L)]); N = int(OFF[-1])
G1DB = float(os.environ.get("G1", "14.9")); CEIL = float(os.environ.get("LIM", "-2.0"))
UP = 1 / np.sqrt(2)   # ffmpeg's mono -> stereo upmix (what join_full_v2.sh did to the mono voice stems): -3.01 dB per channel
NAMES = ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9"]
# card section rebuild (2026-10-08, card-rethink/PLAN.md option B): S7 v8 / S8 v2 / S9 v6 stems when present (CARD=0: the old ones)
CARD = os.environ.get("CARD", "1") == "1" and os.path.exists(f"{V}/s7/voice-v8.wav") and os.path.exists(f"{V}/s9/voice-v6.wav")
FINAL = CARD and os.path.exists(f"{V}/s7/voice-v9.wav") and os.path.exists(f"{V}/s9/voice-v7.wav")   # the FINAL card plan: S7 v9 / S9 v7
S7V_ = "v9" if FINAL else "v8"; S9V_ = "v7" if FINAL else "v6"
def _lead(mk): return float(subprocess.run(["python3", mk, "--lead"], capture_output=True, text=True, check=True).stdout)
S9SH = (_lead(f"{V}/s9/make_s9v7.py") - 2.90 if FINAL else 2.90) if CARD else 0.0      # S9 v6: every v5 time + 2.90; S9 v7: + 11.10 (v7 trim 2026-10-08: + 9.10, from its LEAD)
S7SH = _lead(f"{V}/s7/make_s7v9.py") - 5.29 if FINAL else 0.0   # S7 v9 trim (2026-10-08): the talk moves with LEAD (5.29 -> 3.59)

# ---------------------------------------------------------------- dialogue
VOICE = [f"{s1}/voice.wav", (f"{V}/s2/voice-v8.wav" if os.path.exists(f"{V}/s2/voice-v8.wav") else f"{V}/s2/voice-v7.wav"), None, f"{V}/s4/voice.wav", f"{V}/s5/voice-v3.wav",
         None, f"{V}/s7/voice-{S7V_}.wav" if CARD else f"{V}/s7/voice-v7.wav", None, f"{V}/s9/voice-{S9V_}.wav" if CARD else f"{V}/s9/voice.wav"]
# (group, scene-local start, end, perspective). Perspective rows from docs/research/sound-skill-draft.md B.2:
#   dry = narrator / inner voice / headphones (no room); bedroom_close, hall_close = close row (wet 18 to 20 dB under);
#   keep = left exactly as the scene stem has it (no ride, no room).
# S1 times from S1DIR/times.json (v14 "crash first", 2026-10-08); the v13 numbers when its times are the v13 draft10 ones
S1T = json.load(open(f"{s1}/times.json")) if os.path.exists(f"{s1}/times.json") else {"CRASH": 5.20, "HER_AT": 5.85, "FREEZE": 7.40, "NARR_AT": 7.56}
S1_CALL = (round(S1T["HER_AT"] - 0.25, 2), S1T["FREEZE"])                          # v13: 5.60 to 7.40
S1_NARR0 = round((S1T.get("NARR_AT") or S1T["FREEZE"]) + 0.04, 2)                  # v13: 7.60 (NARR_AT 7.56); v14 (no short line): FREEZE + 0.04
S1_CRASH = S1T["CRASH"]
S6_CLANG = float(subprocess.run(["python3", f"{V}/s6/make_s6.py", "--clang"], capture_output=True, text=True, check=True).stdout)   # draft11 5.50
S5_SH = round(float(subprocess.run(["python3", f"{V}/s5/make_s5v3.py", "--lead"], capture_output=True, text=True, check=True).stdout) - 1.30, 2)   # FILLER: -0.40
# S4 and S9 times from their make scripts (2026-10-08, version four tightened both; the v5 / v7 numbers come back with S4_TIGHT=0 / S9_TIGHT=0)
S4TM = json.loads(subprocess.run(["python3", f"{V}/s4/make_s4.py", "--times"], capture_output=True, text=True, check=True).stdout)
S4_LEAD = S4TM["lead"]                                                                  # v5 13.20
S4_FT = float(subprocess.run(["python3", f"{V}/s4/make_s4.py", "--lat"], capture_output=True, text=True, check=True).stdout) - 0.14   # her laugh onset - 0.14 (v5: ft 10.00)
S9_TH = float(subprocess.run(["python3", f"{V}/s9/make_s9v7.py", "--thought"], capture_output=True, text=True, check=True).stdout) if FINAL else -1.0   # V3 (else -1)
S9_KH = float(subprocess.run(["python3", f"{V}/s9/make_s9v7.py", "--khaana"], capture_output=True, text=True, check=True).stdout) if FINAL else 4.80   # v7 4.80
GROUPS = {0: [("mummy_call", S1_CALL[0], S1_CALL[1], "bedroom_call"), ("narr", S1_NARR0, D[0], "dry")],
          1: [("thought_s2", 0.0, 7.47, "dry")],
          3: [("flash_laugh", round(S4_FT - 0.10, 2), round(S4_FT + 1.00, 2), "keep"), ("thought_s4", round(S4_LEAD - 0.30, 2), round(S4_LEAD + 6.40, 2), "dry")],   # v5 (9.9, 11.0), (12.9, 19.6)
          4: [("whisper", round(1.2 + S5_SH, 2), round(7.1 + S5_SH, 2), "bedroom_close"), ("chatgpt", round(7.5 + S5_SH, 2), round(13.7 + S5_SH, 2), "dry")],
          6: [("talk_s7", 5.2 + S7SH, (35.5 if CARD else 37.3) + S7SH, "hall_close")],
          8: ([("khaana", S9_KH, round(S9_KH + 2.60, 2), "hall_close")] if FINAL and S9_KH >= 0 else [])
     + ([("thought_s4", round(S9_TH - 0.10, 2), round(S9_TH + 2.40, 2), "dry")] if S9_TH >= 0 else []) + [(g, a + S9SH, b + S9SH, p) for g, a, b, p in [("throat", 2.7, 3.75, "hall_close_noride"), ("talk_s9", 3.75, 19.5, "hall_close"), ("narr_laugh", 19.5, 20.75, "dry_noride"), ("narr", 20.75, 29.84, "dry")]]}   # FINAL: her "Khaana kha lo, beta." in S9 v7; V3: his S9 inner voice instead, ridden with the S4 thought group
TOL = {"narr": 1.0}; TOL_DEF = 2.0; MAXC = 4.0; MAXUP = 3.0
RT = {"bedroom": 0.40, "hall": 0.70}; WET_UNDER = {"bedroom_call": 17.0, "bedroom_close": 20.0, "hall_close": 19.0, "hall_close_noride": 19.0}

def make_ir(rt, pre_ms, seed):
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for d, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(d * SR)] += g
    return ir / np.abs(ir).max() * 0.9
IRS = {k: np.stack([make_ir(v, 6, 7), make_ir(v, 6, 11)], 1) for k, v in RT.items()}   # decorrelated L/R tails

def ff(x, chain):     # run a mono or stereo float array through an ffmpeg filter chain
    with tempfile.TemporaryDirectory() as d:
        wr(f"{d}/i.wav", x); ch = 1 if x.ndim == 1 else x.shape[1]
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        y = rd(f"{d}/o.wav", len(x), ch); return y[:, 0] if x.ndim == 1 else y

def phrases(x, a, b):
    a = max(a, 0.0)   # (v3d: a group may start before 0)
    seg = segments(x[int(a * SR):int(b * SR)], thr_db=-42 - G1DB, min_sil=0.1, min_len=0.08)
    return [(a + s, a + e) for s, e in seg]

lines = []; gl = {}
raw = {i: rd(f, L[i], 1)[:, 0] for i, f in enumerate(VOICE) if f}
# pass 1: phrase loudness per group (narrator joins S1 and S9)
for i, groups in GROUPS.items():
    for g, a, b, p in groups:
        for s, e in phrases(raw[i], a, b):
            q = raw[i][int(s * SR):int(e * SR)] * 10 ** (G1DB / 20); lu = lufs(np.stack([q, q], 1) * UP)   # as in the mix
            lines.append(dict(scene=NAMES[i], si=i, group=g, persp=p, t0=round(s, 3), t1=round(e, 3), reel=round(OFF[i] / SR + s, 2), lufs_v2=round(lu, 2)))
for g in {l["group"] for l in lines}:
    ok = [l["lufs_v2"] for l in lines if l["group"] == g and l["t1"] - l["t0"] >= 0.3]
    gl[g] = float(np.median(ok)) if ok else float(np.median([l["lufs_v2"] for l in lines if l["group"] == g]))
# pass 2: ride gains (clip gain per phrase, 25 ms ramps inside the gaps)
env = {i: np.ones(L[i]) for i in raw}
for l in lines:
    dev = l["lufs_v2"] - gl[l["group"]]; tol = TOL.get(l["group"], TOL_DEF); c = 0.0
    if not (l["persp"] == "keep" or l["persp"].endswith("noride")) and abs(dev) > tol and dev > -8 and l["t1"] - l["t0"] >= 0.25:
        c = float(np.clip(-(dev - np.sign(dev) * tol), -MAXC, MAXUP))
    l["ride_db"] = round(c, 2)
    if c:
        i = l["si"]; a, b = int(l["t0"] * SR), int(l["t1"] * SR); r = int(0.025 * SR); g = 10 ** (c / 20)
        env[i][a:b] = g; env[i][max(0, a - r):a] = np.linspace(1, g, a - max(0, a - r)); env[i][b:b + r] = np.linspace(g, 1, len(env[i][b:b + r]))

def comp_chain(level_lufs_stem):
    # light dialogue compression: threshold 2 dB over the group's speech loudness (so only the stressed syllables and
    # plosives, which sit 10 to 20 dB over it, are reduced), 3:1, 1 ms attack, 60 ms release, 6 dB knee, peak detection;
    # loudness is restored after it. Tested on the S4 thought: crest 21.1 -> 16.7 dB. acompressor's threshold is linear.
    thr = min(1.0, 10 ** ((level_lufs_stem + 2) / 20))
    return f"acompressor=threshold={thr:.5f}:ratio=3:attack=1:release=60:knee=6:detection=peak:makeup=1"

vout = np.zeros((N, 2)); comp_gr = {}
for i in raw:
    x = raw[i] * env[i]; y = np.zeros((L[i], 2))
    for g, a, b, p in GROUPS[i]:
        A, B = max(0, int(a * SR)), min(int(b * SR), L[i]); seg = x[A:B].copy()   # (v3d: a group may start before 0)
        if not np.abs(seg).max(): continue
        if p != "keep":
            lvl = gl[g] - G1DB                                    # group speech loudness in stem scale
            pre_l = gated_lufs(seg); seg = ff(seg, comp_chain(lvl)); seg *= 10 ** ((pre_l - gated_lufs(seg)) / 20)   # loudness kept
            comp_gr[(NAMES[i], g)] = round(pre_l, 2)
        st = np.stack([seg, seg], 1) * UP
        if p in WET_UNDER:
            ir = IRS["bedroom" if p.startswith("bedroom") else "hall"]
            wet = np.stack([fftconvolve(seg, ir[:, c])[:len(seg)] for c in (0, 1)], 1)
            k = 10 ** ((gated_lufs(st) - WET_UNDER[p] - gated_lufs(wet)) / 20); st = st + wet * k
        # 15 ms edge ramps so group borders never click (borders sit in silences)
        r = int(0.015 * SR); w = np.ones(len(st)); w[:r] = np.linspace(0, 1, r); w[-r:] = np.linspace(1, 0, r)
        y[A:B] += st * w[:, None]
    vout[OFF[i]:OFF[i] + L[i]] = y

# S6: her line through her shut door, rebuilt from the source take (v2 used aecho, which rings metallic):
# behind-door row (HP 250, LP 2 kHz, 2nd order), the LISTENER's room = the hall IR at 12 dB under, DOOR_DB (-10) re close
# talk: the draft row says -12 to -18; -10 because the phone band (500 Hz up) strips most of what the 2 kHz low-pass leaves.
src = rd("media/voice/s1x/approved/beta-kya-hua.wav", None, 1)[:, 0]
sos = np.vstack([butter(2, 250, "highpass", fs=SR, output="sos"), butter(2, 2000, "lowpass", fs=SR, output="sos")])
door = sosfilt(sos, src); door = np.concatenate([door, np.zeros(int(0.9 * SR))])
dst = np.stack([door, door], 1); wet = np.stack([fftconvolve(door, IRS["hall"][:, c])[:len(door)] for c in (0, 1)], 1)
dst = dst + wet * 10 ** ((gated_lufs(dst) - 12 - gated_lufs(wet)) / 20)
talk = gl["talk_s7"] - G1DB; dst *= 10 ** ((talk + float(os.environ.get("DOOR_DB", "-10")) - gated_lufs(dst)) / 20)
AT = float(subprocess.run(["python3", f"{V}/s6/make_s6.py", "--line"], capture_output=True, text=True, check=True).stdout)
a = OFF[5] + int(AT * SR); n = min(len(dst), L[5] - int(AT * SR)); vout[a:a + n] += dst[:n]
lines.append(dict(scene="S6", si=5, group="door", persp="behind_door", t0=AT, t1=round(AT + 1.29, 2), reel=round(OFF[5] / SR + AT, 2),
                  lufs_v2=None, ride_db=0.0))

# dialogue peak control on the voice stem only (4x oversampled, 0.5 ms attack, 40 ms release): caps a phrase's peak at
# the bus ceiling + 2.5 dB in final scale, so the bus limiter only ever sees music+foley+voice sums (target <= 3 dB over).
vcap = 10 ** ((CEIL + 2.5 - G1DB - XEST) / 20)
pk_before = np.abs(vout).max(axis=1)
vout = ff(vout, f"aresample=192000,alimiter=limit={min(vcap, 1):.5f}:attack=0.5:release=40:level=0:asc=1,aresample=48000")
pk_after = np.abs(vout).max(axis=1)
for l in lines:
    i = l["si"]; a, b = OFF[i] + int(l["t0"] * SR), OFF[i] + int(l["t1"] * SR)
    l["lufs_v3"] = round(lufs(vout[a:b]) + G1DB, 2)
    l["vlim_gr_db"] = round(max(0.0, dbfs(pk_before[a:b].max()) - dbfs(pk_after[a:b].max())), 2)
wr(f"{T}/voice.wav", vout)

# ---------------------------------------------------------------- foley
FOLEY = [f"{s1}/foley.wav", (f"{V}/s2/foley-v8.wav" if os.path.exists(f"{V}/s2/foley-v8.wav") else f"{V}/s2/foley-v7.wav"), f"{V}/s3/foley.wav", f"{V}/s4/foley.wav", f"{V}/s5/foley-v3.wav",
         f"{V}/s6/foley.wav", f"{V}/s7/foley-{S7V_}.wav" if CARD else f"{V}/s7/foley-v7.wav", f"{V}/s8v2/foley.wav" if CARD else f"{V}/s8/foley.wav",
         f"{V}/s9/foley-{S9V_}.wav" if CARD else (f"{V}/s9/foley-v5.wav" if os.path.exists(f"{V}/s9/foley-v5.wav") else f"{V}/s9/foley.wav")]   # S9 v5 (song re-cut): the knee moved to the new cut
fo = np.concatenate([rd(f, L[i]) for i, f in enumerate(FOLEY)])
def wgain(x, t0, t1, db, ramp=0.02):
    a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR); g = np.ones(len(x)); v = 10 ** (db / 20)
    g[a:b] = v; g[a - r:a] = np.linspace(1, v, r); g[b:b + r] = np.linspace(v, 1, r); return x * g[:, None]
FOLEY_GAIN = {"S1 clang (hook)": (0, round(S1_CRASH - 0.08, 2), round(S1_CRASH + 1.80, 2), float(os.environ.get("CLANG1_DB", "-1.0"))),
              "S6 clang (his side)": (5, round(S6_CLANG - 0.08, 2), round(S6_CLANG + 1.50, 2), float(os.environ.get("CLANG6_DB", "2.0"))),
              "S3 search foley": (2, 0.0, D[2], float(os.environ.get("S3_DB", "6.0")))}
for k, (i, a, b, db) in FOLEY_GAIN.items(): fo = wgain(fo, OFF[i] / SR + a, OFF[i] / SR + b, db)
wr(f"{T}/foley.wav", fo)

# ---------------------------------------------------------------- room-sound trial
speech_ref = float(np.median([l["lufs_v3"] for l in lines if l["persp"] not in ("dry", "keep", "behind_door")]))
room, room_info = ROOM.build(N, OFF / SR, D, speech_ref - G1DB, crash_t=S1_CRASH, room_from=S1T.get("ROOM_FROM"))
wr(f"{T}/room.wav", room)

# ---------------------------------------------------------------- music: v2 chain, then v3 envelope fixes
s1m = f"{s1}/music-join.wav" if os.path.exists(f"{s1}/music-join.wav") else f"{s1}/music.wav"
XF = int(0.005 * SR)
def xfade(ma, mb):
    z = 0
    while z < XF - 1 and not ma[-1 - z].any(): z += 1
    w = np.linspace(0, np.pi / 2, XF - z)[:, None]
    ma[-XF:len(ma) - z] = ma[-XF:len(ma) - z] * np.cos(w) + mb[:XF - z] * np.sin(w); ma[len(ma) - z:] = mb[XF - z:XF]; return ma, mb[XF:]
m = [rd(s1m, L[0]), rd(f"{V}/s2/music-join-v7.wav", L[1]), rd(f"{V}/s3/music-join.wav", L[2]), rd(f"{V}/s4/music-join.wav", L[3]),
     rd(f"{V}/s5/music-join-v3.wav", L[4])]
m6 = rd(f"{V}/s6/music-join.wav", L[5] + XF); m7 = rd(f"{V}/s7/music-join-{S7V_}.wav" if CARD else f"{V}/s7/music-join-v7.wav", L[6] + XF)
m8 = rd(f"{V}/s8v2/music-join.wav" if CARD else f"{V}/s8/music-join.wav", L[7] + XF); m9 = rd(f"{V}/s9/music-join-{S9V_}.wav" if CARD else f"{V}/s9/music-join-v4.wav", L[8] + XF)
m[4], m6 = xfade(m[4], m6); m6, m7 = xfade(m6, m7); m7, m8 = xfade(m7, m8); m8, m9 = xfade(m8, m9)
mus = np.concatenate(m + [m6, m7, m8, m9])
music_v2 = mus.copy()
def ramp(x, t0, dur, kind):        # equal-power (qsin) fade applied in place; out: 1 -> 0 then 0 after; in: 0 before then 0 -> 1
    a = int(t0 * SR); n = min(int(dur * SR), len(x) - a); w = np.sin(np.linspace(0, np.pi / 2, n)) ** 2
    if kind == "out": x[a:a + n] *= w[::-1, None]; x[a + n:] *= 0
    else: x[:a] *= 0; x[a:a + n] *= w[:, None]
MUSIC_FIX = []
# M-fix 1: S8 -> S9 bed went -20 dB to silence in 0.3 s before the throat clear: 1.0 s qsin fade ending where it ended
t9 = OFF[8] / SR
if not CARD:   # (v6 fades S8's bed out itself over S9 0.00 to 1.00: no fix needed there)
  seg = mus[int((t9 + 2.0) * SR):int((t9 + 3.2) * SR)]
  nz = np.nonzero(np.abs(seg).max(axis=1) > 1e-5)[0]; end = t9 + 2.0 + (nz[-1] / SR if len(nz) else 0.6)
  sub = mus[int((end - 1.0) * SR):int((end + 0.05) * SR)]; ramp(sub, 0, 1.0, "out"); MUSIC_FIX.append(f"S8/S9 bed: 1.0 s qsin fade out {end - 1.0:.2f} to {end:.2f}")
# M-fix 2: S9 music slammed in from silence in 0.1 s (her laugh): 1.2 s qsin fade in from its first sample
seg = mus[int((t9 + 13.0 + S9SH) * SR):int((t9 + 16.0 + S9SH) * SR)]; nz = np.nonzero(np.abs(seg).max(axis=1) > 1e-5)[0]
if FINAL: nz = []   # FINAL: S9 v7's music already rises over 1.50 s (equal-power) on her laugh
if len(nz):
    st = t9 + 13.0 + S9SH + nz[0] / SR; a0 = int(st * SR); sub = mus[a0:a0 + int(1.2 * SR)]; ramp(sub, 0, 1.2, "in")
    MUSIC_FIX.append(f"S9 re-entry: 1.2 s qsin fade in {st:.2f} to {st + 1.2:.2f}")
# M-fix 3: a 4 dB suck-out in the 150 ms before the S6 clang (the music stops dead ON the clang, as before)
tc = OFF[5] / SR + S6_CLANG; a, b = int((tc - 0.15) * SR), int(tc * SR); mus[a:b] *= np.linspace(1, 10 ** (-4 / 20), b - a)[:, None]
MUSIC_FIX.append(f"S6 pre-clang duck: -4 dB over {tc - 0.15:.2f} to {tc:.2f}")
# M-fix 4: the S4 piano swells (peaks -8 dBFS final) right under the first thought phrase "Mummy ne..." (S4 13.35 to 14.04):
# phone check had the words only 5 dB over the music. Dip the bed 4 dB under that phrase, 0.3 s qsin ramps each side.
a0, a1, r = OFF[3] / SR + S4_LEAD - 0.05, OFF[3] / SR + S4_LEAD + 0.95, 0.3; g = 10 ** (-4 / 20)   # v5 13.15 to 14.15
A, B, R = int(a0 * SR), int(a1 * SR), int(r * SR); w = np.sin(np.linspace(0, np.pi / 2, R)) ** 2
mus[A - R:A] *= (1 - (1 - g) * w)[:, None]; mus[A:B] *= g; mus[B:B + R] *= (g + (1 - g) * w)[:, None]
MUSIC_FIX.append(f"S4 thought 'Mummy ne...': bed -4 dB {a0:.2f} to {a1:.2f} (0.3 s ramps)")
wr(f"{T}/music.wav", mus); wr(f"{T}/music-v2.wav", music_v2)

json.dump(dict(lines=lines, group_lufs=gl, room=room_info, music_fix=MUSIC_FIX, foley_gain={k: v[3] for k, v in FOLEY_GAIN.items()},
               offsets=[float(o / SR) for o in OFF], vcap_db=round(dbfs(vcap), 2), xest=XEST, comp_group_lufs_stem={f"{k[0]}:{k[1]}": v for k, v in comp_gr.items()}),
          open(f"{T}/lines.json", "w"), indent=1)
print("stems written:", N / SR, "s;", "; ".join(MUSIC_FIX))
