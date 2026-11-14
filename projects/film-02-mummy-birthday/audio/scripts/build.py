#!/usr/bin/env python3
"""Film 02 audio build (v5): cues.py -> stems/, film-audio-v5.wav, timeline.json, clips/, listen.html. v1's scripts: scripts/v1/.
Run from anywhere with the repo venv:  .venv-voice/bin/python projects/film-02-mummy-birthday/audio/scripts/build.py
Steps (re-runnable; run hook_parts.py, game.py and music_prep.py first, once):
  1. voice stem: each line sliced from the posted voice track, perspective chain, placed
  2. room + foley stem: beds (seeded slow ebb, ducked 3 dB under speech) + placed specifics
  3. music stem: the five cues of the one bed, equal-power crossfades, drawn duck envelope + section shaping
  4. body gain: matched so her S5 call equals the same words in the posted hook; true-peak limiter on the body only
  5. master (v2): the hook's exact stems + the body, one film gain to about -14 LUFS, stem peak limiters, bus limiter
     (true peak at or below -1 dBTP); the hook is limited along with the rest (Sourabh 2026-11-14)"""
import json, os, sys, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import cues as C

N = int(round(C.TOTAL * SR))
HOOK_N = int(round(C.HOOK_END * SR))
OUTWAV = os.path.join(AUDIO, "film-audio-v5.wav")
STEMS = os.path.join(AUDIO, "stems/")
CLIPS = os.path.join(AUDIO, "clips/")
os.makedirs(STEMS, exist_ok=True); os.makedirs(CLIPS, exist_ok=True)

# ------------------------------------------------------------------ rooms (one synthesized IR per place)
IR = {"hall": make_ir(0.7, 1), "kitchen": make_ir(0.6, 2, lp=7000), "bedroom": make_ir(0.4, 3), "far": make_ir(0.9, 4, lp=3500)}


def wet(x, room, wet_db, dry=1.0):
    w = convolve(x, IR[room])
    y = np.zeros_like(w); y[:len(x)] = x * dry
    return y + w * db(wet_db)


def perspective(x, kind):
    if kind in ("narrator", "echo"):
        return x
    if kind == "hall":
        return wet(x, "hall", -20)
    if kind == "hall-far":
        return wet(filt(x, "lowpass=f=7000"), "hall", -14)
    if kind == "earbud":
        return wet(filt(x, "highpass=f=200,lowpass=f=1300,lowpass=f=1300"), "hall", -12)
    if kind == "kitchen":
        return wet(x, "kitchen", -20)
    if kind == "far-door":
        return wet(filt(x, "highpass=f=250,lowpass=f=2800"), "far", -6, dry=0.75)
    if kind == "his-room":
        return wet(x, "bedroom", -20)
    if kind == "doorway-hook":   # the posted hook's off-screen shout chain, so S5 sounds like the hook
        return filt(x, "aecho=1.0:0.92:28|47:0.10|0.06")
    if kind == "his-room-door":
        return wet(filt(x, "lowpass=f=9000"), "bedroom", -15)
    if kind == "phone":
        return wet(filt(x, "highpass=f=350,lowpass=f=3600"), "bedroom", -22)
    if kind == "laugh-near":   # him on the phone at the window, his back to us, a few metres off
        return wet(filt(x, "lowpass=f=7000"), "hall", -12)
    if kind == "laugh-far":    # across the hall at the window: muffled and far
        return wet(filt(x, "highpass=f=200,lowpass=f=2600"), "far", -5, dry=0.7)
    raise ValueError(kind)


# ------------------------------------------------------------------ 1. voice
voice = np.zeros((N + SR * 2, 2), np.float32)
speech = []   # (in, out, kind) of the audible speech, for ducking and timeline.json
vb = decode(C.VB)
for lid, who, text, b0, b1, t, kind, g, *srcf in C.LINES:
    srcx = decode(srcf[0]) if srcf else vb
    x = srcx[int(b0 * SR):int(b1 * SR)].copy()
    x = fades(x, 0.008, 0.03)
    # audible in/out inside the slice (-40 dB envelope)
    m = np.abs(x).max(axis=1); thr = m.max() * 10 ** (-40 / 20)
    idx = np.where(m > thr)[0]
    a, b = idx[0] / SR, idx[-1] / SR
    y = perspective(x, kind) * db(g)
    place(voice, y, t)
    speech.append(dict(id=lid, who=who, text=text, slot_in=round(t, 3), speech_in=round(t + a, 3), speech_out=round(t + b, 3),
                       perspective=kind, src=f"{os.path.basename(srcf[0]) if srcf else 'voice-full-b.wav'} {b0:.2f}-{b1:.2f}"))
voice = voice[:N]

# ------------------------------------------------------------------ 2. room + foley
rng = np.random.default_rng(14)


def krms(x):
    from scipy.signal import lfilter
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    y = lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)
    return -0.691 + 10 * np.log10((y ** 2).sum(axis=1).mean() + 1e-12)


def ebb(n, seed):
    """slow +-2 dB level drift (6 to 11 s periods, two sines with random phase): beds breathe, never a brick"""
    r = np.random.default_rng(seed)
    t = np.arange(n) / SR
    g = sum(np.sin(2 * np.pi * t / r.uniform(6, 11) + r.uniform(0, 6.28)) for _ in range(2)) * 1.0
    return db(g)[:, None].astype(np.float32)


room = np.zeros((N + SR * 6, 2), np.float32)
for k, (place_, f, s0, t0, t1, lvl, chain, fi, fo, note) in enumerate(C.BEDS):
    need = t1 - t0
    src = decode(f, chain)
    seg = src[int(s0 * SR):]
    if len(seg) < need * SR - 10:         # only a fan (stationary air) may play on in reverse from where it ended
        if "fan" not in note:
            raise SystemExit(f"bed '{note}' needs {need:.1f} s but its file has {len(seg)/SR:.1f} s from {s0}: fit it inside the file")
        while len(seg) < need * SR + 10:
            seg = np.concatenate([seg, seg[::-1]])
    seg = seg[:int(need * SR)]
    seg = seg * db(lvl - krms(seg))
    seg = seg * ebb(len(seg), 100 + k)
    place(room, fades(seg, fi, fo), t0)

# beds thin 3 dB while people talk (0.4 s ramps), swell back in the gaps
tt = np.arange(N) / SR
duck_room = np.zeros(N)
for s in speech:
    if s["perspective"] in ("echo", "laugh-near", "laugh-far"):
        continue
    a, b = s["speech_in"] - 0.3, s["speech_out"] + 0.4
    duck_room = np.maximum(duck_room, np.clip(np.minimum((tt - a) / 0.4, (b - tt) / 0.4), 0, 1))
room[:N] *= db(-3.0 * duck_room)[:, None]

# body gain (step 4) is needed now so the hook's own parts keep their native level after the master gain:
# her S5 call in the body is the same take as the hook's (hook gain 5.7 - 0.8 = +4.9 dB on the posted voice track)
# +1.0 dB more puts every body line at the posted reel's level (check.py section 1); her call then sits 1.4 LU over the
# hook's, the same relation as in the posted reel (posted: 1.6 LU)
G_BODY = 5.7 - 0.8 + 1.0
foley_log = []
for t, f, s0, sd, lvl, chain, note in C.FOLEY:
    sweep = chain == "SWEEP"                    # a pass across the frame: left to right
    x = decode(f, "" if sweep else chain, start=s0 if s0 else None, dur=sd)
    if sweep:
        m = x.mean(axis=1); u = np.linspace(0, 1, len(m))
        x = np.stack([m * np.cos(u * np.pi / 2) * 1.2, m * np.sin(u * np.pi / 2) * 1.2], axis=1).astype(np.float32)
    if lvl is None:                          # an exact hook part: native hook gain, so undo the body gain
        g = db(-G_BODY)
    else:
        if lvl < -1 and os.path.basename(f) == "clang.wav":
            g = db(-G_BODY + lvl)            # the hook's clang, lvl dB under its native level
        else:
            g = db(lvl - 20 * np.log10(np.abs(x).max() + 1e-9))
    if os.path.dirname(f) != os.path.join(AUDIO, "parts"):   # the hook's exact parts keep their attack untouched
        x = fades(x, 0.004, min(0.06, len(x) / SR / 4))
    place(room, x * g, t)
    foley_log.append(dict(t=round(t, 3), file=os.path.relpath(f, ROOT), note=note))
room = room[:N]

# ------------------------------------------------------------------ 3. music
MD = os.path.join(AUDIO, "build/music/")
music = np.zeros((N, 2), np.float32)
for mid, f, off, t0, t1, fi, fo, note in C.MUSIC:
    x = decode(MD + f)[int(off * SR):]
    n = int((t1 - t0) * SR)
    if len(x) < n:
        raise SystemExit(f"music cue {mid} too short: {len(x)/SR:.1f} s for {n/SR:.1f} s")
    place(music, fades(x[:n], fi, fo), t0)

# duck envelope (dB): gap level, speech level just before each word, slow release; merged across short gaps
env = np.full(N, C.GAP_DB)
under = np.zeros(N)
win = []
for s in speech:
    if s["perspective"].startswith("laugh"):
        continue
    a, b = s["speech_in"], s["speech_out"]
    if win and a - win[-1][1] < 1.2 and s["perspective"] != "echo" and win[-1][2] != "echo":
        win[-1][1] = b
    else:
        win.append([a, b, s["perspective"]])
for a, b, kind in win:
    up = np.clip((tt - (a - 0.35)) / 0.3, 0, 1)
    dn = np.clip(((b + 0.9) - tt) / 0.6, 0, 1)
    w = np.minimum(up, dn)
    depth = (C.SPEECH_SAD_DB if a >= C.RAKH else C.SPEECH_DB) - C.GAP_DB
    if kind == "echo":
        depth = -5.0
    if kind == "earbud":
        depth = 0.0                                # inside his ear the section shaping does the work
    under = np.minimum(under, depth * w)
env = env + under
for a, b, d, r, note in C.SECTIONS:
    ri, ro = r if isinstance(r, tuple) else (r, r)       # (ramp in, ramp out) seconds
    w = np.clip(np.minimum((tt - a) / ri + 0.5, (b - tt) / ro + 0.5), 0, 1)   # ramps centred on the boundaries
    w = np.sin(w * np.pi / 2) ** 2
    env = env + d * w
# smooth (0.12 s) so no step is audible
k = int(0.12 * SR)
c = np.concatenate([[0], np.cumsum(env)])
env_s = np.concatenate([np.full(k // 2, env[0]), (c[k:] - c[:-k]) / k, np.full(N - len(env) + k // 2, env[-1])])[:N]
music *= db(env_s)[:, None].astype(np.float32)
# gates (v5): equal-power out, true silence, equal-power back; the track keeps its own time underneath
gate = np.ones(N)
for a, z0, z1, f1, note in getattr(C, "GATES", []):
    w = np.ones(N)
    dn = (tt >= a) & (tt < z0); w[dn] = np.cos((tt[dn] - a) / (z0 - a) * np.pi / 2)
    w[(tt >= z0) & (tt < z1)] = 0.0
    up = (tt >= z1) & (tt < f1); w[up] = np.sin((tt[up] - z1) / (f1 - z1) * np.pi / 2)
    gate = np.minimum(gate, w)
music *= gate[:, None].astype(np.float32)

# ------------------------------------------------------------------ 4. stems: body gain, the hook's stems, film gain
hook_voice = decode(os.path.join(AUDIO, "parts/hook-voice.wav"))[:HOOK_N]
hook_sfx = decode(os.path.join(AUDIO, "parts/hook-sfx.wav"))[:HOOK_N]
gv = voice * db(G_BODY); gr = room * db(G_BODY); gm = music * db(G_BODY)
# light voice compression on the body's voice (peaks only)
gv = filt(gv, "acompressor=threshold=0.63:ratio=3:attack=2:release=80:knee=2:detection=peak")[:N]
for arr in (gv, gr, gm):
    arr[:HOOK_N] = 0
gv[:HOOK_N] = hook_voice; gr[:HOOK_N] = hook_sfx       # the posted hook's exact stems (null -74 dB vs hook.wav)
from scipy.signal import correlate


def latency(chain):
    """the chain's fixed delay in samples, measured on an impulse (not by correlating program material, which breaks
    when a window happens to be silent)"""
    imp = np.zeros((SR, 2), np.float32); imp[SR // 4] = 0.25
    y = filt(imp, chain)
    return int(np.abs(y).max(axis=1).argmax()) - SR // 4


def align(y, chain):
    lg = latency(chain)
    y = y[lg:lg + N] if lg >= 0 else np.concatenate([np.zeros((-lg, 2), np.float32), y])[:N]
    return np.concatenate([y, np.zeros((N - len(y), 2), np.float32)]) if len(y) < N else y


# v2 (Sourabh 2026-11-14): about -14 LUFS integrated, true peak at or below -1 dBTP, the hook limited as needed.
# One film gain GF on all three stems (hook included, so hook and body keep their relation), then the last transients
# tamed on their own stems (oversampled peak limiter at -1 dBFS on voice and on room+foley: his shout, the gunfire, the
# hook's clang and shout), then the bus limiter. GF and the ceiling are solved so the master lands on the targets.
STEM_LIM = "aresample=192000,alimiter=limit=0.89:attack=1:release=80:level=0,aresample=48000"
BUS = "aresample=192000,alimiter=limit={c:.4f}:attack=1:release=150:level=0,aresample=48000"
TARGET_I, TP_MAX = -14.0, -1.5   # v5: QA measured -0.8 dBTP after AAC in the render; ceiling -1.5 dBTP
GF, CEIL = 2.6, -1.5
for it in range(6):
    tv = align(filt(gv * db(GF), STEM_LIM), STEM_LIM); tr = align(filt(gr * db(GF), STEM_LIM), STEM_LIM); tm = gm * db(GF)
    pre = tv + tr + tm
    master = align(filt(pre, BUS.format(c=10 ** (CEIL / 20))), BUS.format(c=10 ** (CEIL / 20)))
    write(OUTWAV, master, 24)
    I, TP = lufs(OUTWAV)
    print(f"  master pass {it + 1}: film gain {GF:+.2f} dB, bus ceiling {CEIL:.2f} dBFS -> {I:.2f} LUFS, TP {TP:.2f} dBTP")
    # the delivery is AAC (YouTube, the render): its true peak overshoots the wav, so check the encoded file too
    aac = os.path.join(AUDIO, "build/_tp.m4a")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUTWAV, "-c:a", "aac", "-b:a", "256k", aac], check=True)
    _, TPA = lufs(aac)
    print(f"    after AAC 256k: TP {TPA:.2f} dBTP")
    TP = max(TP, TPA)
    if abs(I - TARGET_I) <= 0.2 and TP <= TP_MAX:
        break
    GF += TARGET_I - I
    if TP > TP_MAX:
        CEIL -= (TP - TP_MAX) + 0.1
pre_peak = 20 * np.log10(np.abs(pre[HOOK_N:]).max() + 1e-9)
lag = 0
write(STEMS + "voice.wav", tv, 32)
write(STEMS + "room-foley.wav", tr, 32)
write(STEMS + "music.wav", tm, 32)

# ------------------------------------------------------------------ timeline.json
FPS = 24
fr = lambda t: int(round(t * FPS))
ids = [cid for cid, d in C.CUTS]
cuts = []
for i, (cid, d) in enumerate(C.CUTS):
    nxt = C.CUT_T[ids[i + 1]] if i + 1 < len(ids) else C.END_PICTURE
    cuts.append(dict(id=cid, start=C.CUT_T[cid], length=round(d, 3), start_frame=fr(C.CUT_T[cid]),
                     frames=fr(nxt) - fr(C.CUT_T[cid]), plan_length=C.CHANGES.get(cid, (round(d, 3),))[0],
                     change=C.CHANGES.get(cid, (None, None))[1]))
for cdict in cuts:
    if cdict["change"] is None:
        del cdict["change"]; del cdict["plan_length"]
lines_out = []
for s in speech:
    cut = max((c for c in cuts if c["start"] <= s["speech_in"] + 1e-6), key=lambda c: c["start"])["id"]
    lines_out.append(dict(id=s["id"], who=s["who"], text=s["text"], **{"in": s["speech_in"], "out": s["speech_out"]},
                          starts_on=cut, perspective=s["perspective"], source=s["src"]))
hook_events = {"her call": 0.005, "his shout": 2.512, "slow-motion fall (swell starts)": 6.212, "clang": 8.412,
               "rewind": 10.912, "clock ticks": 12.912, "hook audio ends, S1 starts": 13.90}
body_events = [dict(t=f["t"], what=f["note"]) for f in foley_log]
music_cues = [dict(id=m[0], track=m[1], **{"in": round(m[3], 3), "out": round(m[4], 3)}, fade_in=m[5], fade_out=m[6], note=m[7])
              for m in C.MUSIC]
tl = dict(film="Film 02 Mummy ka Birthday, part 1", audio="film-audio-v5.wav", fps=24, total=round(N / SR, 3),
          picture_end=C.END_PICTURE, tail_after_picture=C.TAIL,
          scenes={sc: C.CUT_T[first] for sc, first in [("HOOK", "H1"), ("S1", "S1-01"), ("S2", "S2-01"), ("S3", "S3-01"),
                                                     ("S4", "S4-01"), ("S5", "S5-01"), ("S6", "S6-01"), ("S7", "S7-01"),
                                                     ("S8", "S8-01")]},
          cuts=cuts, lines=lines_out, hook_events=hook_events, sound_events=body_events, music=music_cues,
          note="Times in seconds from the film start; start_frame and frames are on the 24 fps grid (round(start * 24), "
               "differences of rounded starts, so frames always add up). 'in'/'out' of a line = audible speech. Hook times "
               "are the real posted audio (0.148 s earlier than the posted timeline.json).")
json.dump(tl, open(os.path.join(AUDIO, "timeline.json"), "w"), indent=1)

# ------------------------------------------------------------------ clips for listen.html
sc = tl["scenes"]; names = list(sc)
for i, s in enumerate(names):
    a = sc[s]; b = sc[names[i + 1]] if i + 1 < len(names) else N / SR
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a}", "-to", f"{b}", "-i", OUTWAV, "-c:a", "libmp3lame", "-b:a",
                    "192k", os.path.join(CLIPS, f"{s.lower()}.mp3")], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUTWAV, "-c:a", "libmp3lame", "-b:a", "256k",
                os.path.join(CLIPS, "film-audio-v5.mp3")], check=True)

rep = (f"body gain {G_BODY:+.1f} dB, film gain {GF:+.2f} dB, pre-bus peak (body) {pre_peak:.1f} dBFS, bus ceiling {CEIL:.2f} dBFS\n"
       f"master: {N/SR:.2f} s, integrated {I:.1f} LUFS, true peak {TP:.1f} dBTP (the worse of the wav and its AAC 256k encode)\n")
open(os.path.join(AUDIO, "build/build-report.txt"), "w").write(rep)
print(rep, end="")
