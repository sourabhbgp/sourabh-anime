#!/usr/bin/env python3
"""Film 02 audio v1 build: cues.py -> stems/, film-audio-v1.wav, timeline.json, clips/, listen.html.
Run from anywhere with the repo venv:  .venv-voice/bin/python projects/film-02-mummy-birthday/audio/scripts/build.py
Steps (re-runnable; run hook_parts.py, game.py and music_prep.py first, once):
  1. voice stem: each line sliced from the posted voice track, perspective chain, placed
  2. room + foley stem: beds (seeded slow ebb, ducked 3 dB under speech) + placed specifics
  3. music stem: the five cues of the one bed, equal-power crossfades, drawn duck envelope + section shaping
  4. body gain: matched so her S5 call equals the same words in the posted hook; true-peak limiter on the body only
  5. master: the posted hook.wav verbatim 0 to 13.90 s, then the limited body (5 ms fade, as join-c.sh)"""
import json, os, sys, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import cues as C

N = int(round(C.TOTAL * SR))
HOOK_N = int(round(C.HOOK_END * SR))
OUTWAV = os.path.join(AUDIO, "film-audio-v1.wav")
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
    raise ValueError(kind)


# ------------------------------------------------------------------ 1. voice
voice = np.zeros((N + SR * 2, 2), np.float32)
speech = []   # (in, out, kind) of the audible speech, for ducking and timeline.json
vb = decode(C.VB)
for lid, who, text, b0, b1, t, kind, g in C.LINES:
    x = vb[int(b0 * SR):int(b1 * SR)].copy()
    x = fades(x, 0.008, 0.03)
    # audible in/out inside the slice (-40 dB envelope)
    m = np.abs(x).max(axis=1); thr = m.max() * 10 ** (-40 / 20)
    idx = np.where(m > thr)[0]
    a, b = idx[0] / SR, idx[-1] / SR
    y = perspective(x, kind) * db(g)
    place(voice, y, t)
    speech.append(dict(id=lid, who=who, text=text, slot_in=round(t, 3), speech_in=round(t + a, 3), speech_out=round(t + b, 3),
                       perspective=kind, src=f"voice-full-b.wav {b0:.2f}-{b1:.2f}"))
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
    if s["perspective"] in ("echo",):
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
    x = decode(f, chain, start=s0 if s0 else None, dur=sd)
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

# ------------------------------------------------------------------ 4. body: gain, limiter
hook_voice = decode(os.path.join(AUDIO, "parts/hook-voice.wav"))[:HOOK_N]
hook_sfx = decode(os.path.join(AUDIO, "parts/hook-sfx.wav"))[:HOOK_N]
gv = voice * db(G_BODY); gr = room * db(G_BODY); gm = music * db(G_BODY)
# light voice compression on the stem (about 2 to 3 dB on the peaks only) so the bus limiter only catches what is left
gv = filt(gv, "acompressor=threshold=0.63:ratio=3:attack=2:release=80:knee=2:detection=peak")[:N]
# tame the last transients on their own stems (his shout's consonants, the S7-01 gunfire and kicks), never on the bus:
# a 4x oversampled peak limiter at 0 dBFS per stem, so the bus limiter works at most about 3 dB (sound-mix rule)
STEM_LIM = "aresample=192000,alimiter=limit=1.0:attack=1:release=80:level=0,aresample=48000"
def stem_lim(x):
    y = filt(x, STEM_LIM)
    from scipy.signal import correlate
    seg = slice(int(96 * SR), int(99 * SR))
    lg = int(np.argmax(correlate(y[seg, 0], x[seg, 0], mode="full")) - (seg.stop - seg.start - 1))
    y = y[lg:lg + N] if lg >= 0 else np.concatenate([np.zeros((-lg, 2), np.float32), y])[:N]
    return np.concatenate([y, np.zeros((N - len(y), 2), np.float32)]) if len(y) < N else y
gv = stem_lim(gv); gr = stem_lim(gr)
for arr in (gv, gr, gm):
    arr[:HOOK_N] = 0
gv[:HOOK_N] = hook_voice; gr[:HOOK_N] = hook_sfx
write(STEMS + "voice.wav", gv, 32)
write(STEMS + "room-foley.wav", gr, 32)
write(STEMS + "music.wav", gm, 32)

body = (gv + gr + gm)
body[:HOOK_N] = 0
pre_peak = 20 * np.log10(np.abs(body).max() + 1e-9)
CEIL = -1.6
lim = filt(body, f"aresample=192000,alimiter=limit={10 ** (CEIL / 20):.4f}:attack=1:release=150:level=0,aresample=48000")
# remove the resampler latency (aligned on the body itself)
from scipy.signal import correlate
seg = slice(int(20 * SR), int(26 * SR))
lag = int(np.argmax(correlate(lim[seg, 0], body[seg, 0], mode="full")) - (seg.stop - seg.start - 1))
lim = lim[lag:lag + N] if lag >= 0 else np.concatenate([np.zeros((-lag, 2), np.float32), lim])[:N]
if len(lim) < N:
    lim = np.concatenate([lim, np.zeros((N - len(lim), 2), np.float32)])

# ------------------------------------------------------------------ 5. master
hook = decode(os.path.join(OLD, "video-v9c/hook/hook.wav"))[:HOOK_N]
master = np.zeros((N, 2), np.float32)
master[:HOOK_N] = hook
b = lim.copy(); b[:HOOK_N] = 0
b[HOOK_N:HOOK_N + int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))[:, None]
master += b
write(OUTWAV, master, 24)
I, TP = lufs(OUTWAV)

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
tl = dict(film="Film 02 Mummy ka Birthday, part 1", audio="film-audio-v1.wav", fps=24, total=round(N / SR, 3),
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
                os.path.join(CLIPS, "film-audio-v1.mp3")], check=True)

rep = (f"body gain {G_BODY:+.1f} dB, body pre-limiter peak {pre_peak + G_BODY*0:.1f} dBFS, limiter ceiling {CEIL} dBFS, "
       f"latency {lag} samples\nmaster: {N/SR:.2f} s, integrated {I:.1f} LUFS, true peak {TP:.1f} dBTP\n")
open(os.path.join(AUDIO, "build/build-report.txt"), "w").write(rep)
print(rep, end="")
