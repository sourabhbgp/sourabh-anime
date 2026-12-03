#!/usr/bin/env python3
"""Telugu dub, job 1: the voice-free bed for the posted reel (final-instagram-c.mp4) and the proof that it is voice-free.

Reads the Hindi project (never writes there). Writes into bed/ next to this file:
  hook-rebuilt.wav   video-v9c/hook/audio.py re-run here WITH the Hindi voices (null-tested against hook.wav)
  hook-bed.wav       the same graph with the three voice cues left out (stir clinks, fall, clang, simmer, rewind, tick)
  b-rebuilt.wav      video-v9b/mix/mix.sh's last stage re-run (voice + music-full + foley-full, static gain, limiter)
  b-bed.wav          music-full + foley-full through the SAME static gain and limiter, no voice
  bed-full.wav       hook-bed (0 to 13.90) + b-bed: the 2 min voice-free bed on the posted timeline
  proof.json         null-test numbers
Run: .venv-voice/bin/python projects/everyday-ai-mummy-birthday-te/bed/build_bed.py [kenney_sfx_dir]
  kenney_sfx_dir holds the five impactMetal_*.ogg the hook uses (pulled from HF into a scratch folder; the Hindi
  project has them on HF only)."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
HI = ROOT + "/projects/everyday-ai-mummy-birthday-hi/"
OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KEN = (sys.argv[1] if len(sys.argv) > 1 else HI + "media/sfx/make/kenney/kenney_impact-sounds/Audio").rstrip("/") + "/"
TMP = OUT + "_tmp/"; os.makedirs(TMP, exist_ok=True)


def ff(*a): subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)


def loud(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr.split("Summary:")[-1]
    I = float(r.split("I:")[1].split()[0]); TP = float(r.split("Peak:")[1].split()[0]); return I, TP


# ---------- 1. hook: audio.py verbatim, voices optional ----------
def hook(with_voice, out):
    V = HI + "video-v9b/voice/voice-full-b.wav"; S = HI + "media/sfx/"; G = 5.7
    T = json.load(open(HI + "video-v9c/hook/timeline.json"))["times"]
    src = {"beta": (54.28, 0.50), "aaj": (55.16, 1.94), "shout": (59.38, 2.50)}
    ins, fl, mix = [], [], []

    def add(path, t, gain=1.0, chain=""):
        if "asetrate" in chain:
            o = TMP + "fx%02d.wav" % len(ins)
            ff("-i", path, "-af", "aformat=sample_rates=48000:channel_layouts=stereo" + chain, "-ar", "48000", o)
            path, chain = o, ""
        i = len(ins) // 2; ins.extend(["-i", path]); ms = int(round(t * 1000))
        fl.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo{chain},volume={gain},adelay={ms}|{ms}[a{i}]")
        mix.append(f"[a{i}]")
    for k, (s, d) in src.items():
        fade = "afade=t=out:st=%.3f:d=0.04" % (d - 0.04) if k == "aaj" else "afade=t=out:st=%.3f:d=0.08" % (d - 0.08)
        room = ",aecho=1.0:0.92:28|47:0.10|0.06" if k == "shout" else ""
        # voice-free: the same input slot stays (so fx file numbering and graph order match) but at gain 0
        g = 10 ** ((G + (0.6 if k == "shout" else -0.8)) / 20) if with_voice else 0
        add(V, T[k], g, f",atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,{fade}{room}")
    add(KEN + "impactMetal_light_002.ogg", 0.02, 0.05)
    add(KEN + "impactMetal_light_004.ogg", 0.55, 0.04)
    add(KEN + "impactMetal_medium_001.ogg", T["fall"], 0.06,
        ",asetrate=48000*0.5,aresample=48000,aecho=0.8:0.9:400|700|1100:0.5|0.35|0.2,apad=pad_dur=2.5,atrim=0:2.25,areverse,afade=t=in:d=1.2,afade=t=out:st=2.05:d=0.2")
    add(KEN + "impactMetal_medium_001.ogg", T["clang"], 1.6, ",asetrate=48000*0.62,aresample=48000,aecho=0.8:0.85:180|420|800:0.45|0.3|0.18")
    add(KEN + "impactMetal_light_000.ogg", T["clang"] + 0.42, 0.7, ",asetrate=48000*0.65,aresample=48000,aecho=0.8:0.8:250|600:0.35|0.2")
    add(KEN + "impactMetal_light_003.ogg", T["clang"] + 0.80, 0.38, ",asetrate=48000*0.65,aresample=48000,aecho=0.8:0.8:250|600:0.3|0.15")
    add(S + "clock-whir.mp3", T["rewind"], 0.30, ",areverse,asetrate=48000*0.7,aresample=48000")
    add(S + "swish-soft.mp3", T["rewind"] + 0.10, 0.50, ",areverse,asetrate=48000*0.8,aresample=48000")
    add(S + "clock-whir.mp3", T["rewind"] + 0.70, 0.35)
    add(S + "clock-whir.mp3", T["rewind"] + 1.20, 0.40, ",asetrate=48000*1.2,aresample=48000")
    add(S + "swish-soft.mp3", T["rewind"] + 1.30, 0.55, ",areverse")
    add(S + "riser.mp3", T["rewind"] + 1.55, 0.30)
    add(S + "clock-tick.mp3", T["pause"], 0.30, ",atrim=0:1.0,afade=t=out:st=0.85:d=0.15")
    i = len(ins) // 2
    ins.extend(["-f", "lavfi", "-i", "anoisesrc=color=brown:amplitude=0.6:duration=2.3:seed=7"])
    ms = int((T["clang"] + 1.2) * 1000)
    fl.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=180,lowpass=f=1400,"
              f"tremolo=f=6:d=0.7,afade=t=in:d=0.6,afade=t=out:st=1.6:d=0.7,volume=0.025,adelay={ms}|{ms}[a{i}]")
    mix.append(f"[a{i}]")
    graph = ";".join(fl) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,apad,atrim=0:{T['end']},aresample=192000,alimiter=limit=0.84:attack=2:release=60:level=0,aresample=48000[o]"
    ff(*ins, "-filter_complex", graph, "-map", "[o]", "-ar", "48000", "-c:a", "pcm_s16le", out)


# ---------- 2. version B: mix.sh's final stage, voice optional ----------
def b_mix(with_voice, out, G=None, LIM=None):
    W = HI + "video-v9b/mix/"
    vin = HI + "video-v9b/voice/voice-full-b.wav"
    vol = "" if with_voice else ",volume=0"
    pre = TMP + ("pre-v.wav" if with_voice else "pre-bed.wav")
    ff("-i", vin, "-i", W + "music-full.wav", "-i", W + "foley-full.wav", "-filter_complex",
       f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo{vol}[v];[v][1:a][2:a]amix=inputs=3:normalize=0:duration=first",
       "-ar", "48000", pre)
    passes = []
    if G is None:  # mix.sh's loop: gain to I=-14, tighten the limit until TP <= -1.5
        G = round(-14 - loud(pre)[0], 2); LIM = -1.9
        for p in range(3):
            lim(pre, out, G, LIM); I, TP = loud(out); passes.append((G, LIM, I, TP))
            if abs(I + 14) <= 0.15 and TP <= -1.5: break
            G = round(G + (-14 - I), 2)
            if TP > -1.5: LIM = round(LIM - (TP + 1.5) - 0.1, 2)
    else:
        lim(pre, out, G, LIM)
    return G, LIM, passes


def lim(pre, out, G, LIM):
    ff("-i", pre, "-af", f"volume={G}dB,aresample=192000,alimiter=limit={round(10 ** (LIM / 20), 4)}:attack=2:release=60:level=0,aresample=48000",
       "-c:a", "pcm_s16le", out)


def read(p, start=0.0, dur=None):
    x, sr = sf.read(p, dtype="float64", always_2d=True)
    a = int(start * sr); x = x[a:a + int(dur * sr)] if dur else x[a:]
    return x


def db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def null(a, b):
    n = min(len(a), len(b)); return round(db(a[:n]), 2), round(db(a[:n] - b[:n]), 2)


def best_lag(ref, x, maxlag=4800):
    r = ref[:, 0][: 48000 * 20]; y = x[:, 0][: 48000 * 20 + maxlag]
    c = [np.dot(r, y[l:l + len(r)]) for l in range(maxlag)]
    return int(np.argmax(c))


proof = {}
hook(True, OUT + "hook-rebuilt.wav"); hook(False, OUT + "hook-bed.wav")
s, r = null(read(HI + "video-v9c/hook/hook.wav"), read(OUT + "hook-rebuilt.wav"))
proof["hook_rebuilt_vs_hook.wav"] = {"signal_dB": s, "residual_dB": r}

G, LIM, passes = b_mix(True, OUT + "b-rebuilt.wav")
b_mix(False, OUT + "b-bed.wav", G, LIM)
s, r = null(read(HI + "video-v9b/mix/mix-full.wav"), read(OUT + "b-rebuilt.wav"))
proof["b_rebuilt_vs_mix-full.wav"] = {"signal_dB": s, "residual_dB": r, "gain_dB": G, "limit_dB": LIM, "passes": passes}

# full timeline, exactly as join-c.sh: hook cut at 13.90, B with a 5 ms fade-in
def join(h, b, out):
    ff("-i", h, "-i", b, "-filter_complex",
       "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:13.9,asetpts=PTS-STARTPTS[a0];"
       "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.005,asetpts=PTS-STARTPTS[a1];[a0][a1]concat=n=2:v=0:a=1[a]",
       "-map", "[a]", "-c:a", "pcm_s16le", out)
join(OUT + "hook-rebuilt.wav", OUT + "b-rebuilt.wav", TMP + "full-rebuilt.wav")
join(OUT + "hook-bed.wav", OUT + "b-bed.wav", OUT + "bed-full.wav")
ff("-i", HI + "out/final-instagram-c.mp4", "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", TMP + "posted.wav")
posted, full, bed = read(TMP + "posted.wav"), read(TMP + "full-rebuilt.wav"), read(OUT + "bed-full.wav")
lag = best_lag(full, posted)
posted = posted[lag:]
s, r = null(posted, full)
proof["posted_c_vs_hook+B_rebuilt"] = {"aac_lag_samples": lag, "signal_dB": s, "residual_dB": r}
s, r = null(posted, bed)
proof["posted_c_minus_bed_(=voice_part)"] = {"signal_dB": s, "residual_dB": r}

# per-line check: in every voice window, posted minus bed must equal the voice (residual well below the voice)
marks = json.load(open(HI + "video-v9b/voice/assembly-b.json"))
T = json.load(open(HI + "video-v9c/hook/timeline.json"))
wins = [("H beta", T["times"]["beta"], 0.5), ("H aaj", T["times"]["aaj"], 1.94), ("H shout", T["times"]["shout"], 2.5)]
wins += [(m["beat"], 13.9 + m["t"], m["dur"]) for m in marks if m["dur"]]
rows = []
n = min(len(posted), len(full), len(bed))
P_, F_, B_ = posted[:n], full[:n], bed[:n]
for name, t, d in wins:
    a, e = int(t * 48000), int((t + d) * 48000)
    rows.append({"line": name, "t": round(t, 2), "posted_dB": round(db(P_[a:e]), 1), "bed_dB": round(db(B_[a:e]), 1),
                 "voice_in_posted_dB": round(db(P_[a:e] - B_[a:e]), 1), "rebuild_residual_dB": round(db(P_[a:e] - F_[a:e]), 1)})
proof["per_line"] = rows
for k, f in (("bed-full", OUT + "bed-full.wav"), ("posted", TMP + "posted.wav")):
    proof["loudness_" + k] = dict(zip(("I_LUFS", "TP_dBTP"), loud(f)))
json.dump(proof, open(OUT + "proof.json", "w"), indent=1)
subprocess.run(["rm", "-rf", TMP])
print(json.dumps({k: v for k, v in proof.items() if k != "per_line"}, indent=1))
for x in rows: print(x)
