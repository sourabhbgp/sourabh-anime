#!/usr/bin/env python3
"""Telugu dub, job 2: the COMPLETE dub audio on the posted reel's timeline.

Takes (ElevenLabs Text to Dialogue, eleven_v4, language te; voice/tts.py) -> beats cut at the pauses -> each beat in its
Hindi slot (B time from the Hindi assembly-b.json) and levelled to its Hindi beat (ebur128 integrated, static gain) ->
voice/voice-full-te.wav (same length as voice-full-b.wav) -> the Hindi mix's last stage with the Telugu track in place of
voice-full-b.wav (music-full + foley-full untouched, the same static gain and limiter as the posted mix) -> hook rebuilt
with the three Telugu hook pieces (the same SFX graph as the Hindi audio.py) -> joined at 13.90 s like join-c.sh.

Reads the Hindi project, never writes there. Run: .venv-voice/bin/python projects/everyday-ai-mummy-birthday-te/build_dub.py [kenney_dir]
Writes: voice/beats/*.wav, voice/voice-full-te.wav, voice/hook-*.wav, audio/dub-te-v1.wav + .mp3, audio/dub-te-v1.json"""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf

ME = os.path.dirname(os.path.abspath(__file__)) + "/"
ROOT = os.path.abspath(ME + "../../") + "/"
HI = ROOT + "projects/everyday-ai-mummy-birthday-hi/"
VB = HI + "video-v9b/voice/voice-full-b.wav"
KEN = (sys.argv[1] if len(sys.argv) > 1 else "/private/tmp/claude-501/s/286730008666/scratchpad/kenney").rstrip("/") + "/"
V, A, TMP = ME + "voice/", ME + "audio/", ME + "voice/_tmp/"
for d in (V + "beats", A, TMP): os.makedirs(d, exist_ok=True)
SR = 44100
OUT = "dub-te-v1"
HOOK_START = 13.9
# the Hindi audio.py graph plays everything 0.15 s BEFORE its timeline.json values (its first input is a trimmed voice
# slice, so the mix's clock starts at that input's 0.15 s delay): hook.wav is 13.91 s with the clang at 8.40, not 8.56.
# The posted picture is cut to hook.wav, so the Telugu hook drops its first 0.15 s to land on the same frames.
HOOK_SHIFT = 0.15



def ff(*a): subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)


def loud(p, peak=True):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr.split("Summary:")[-1]
    return float(r.split("I:")[1].split()[0]), float(r.split("Peak:")[1].split()[0])


def dur(p): return sf.info(p).duration


TRIM = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
TEMPO = {"fast": 1.0, "normal": 0.95, "slow": 0.95}  # the Hindi pace tempo (split_take.py), capped at a 5 % stretch

# beat: take, cut start, cut end (take seconds, inside measured pauses), extra filter, placement
#   place "start" = speech starts where the Hindi beat starts; "end" = speech ends where the Hindi beat ends
BEATS = {
    "01": ("n-a", 0.00, 4.65, "", "start"),
    "02": ("s1-a", 0.00, 2.26, "", "start"),
    "03": ("s1-b", 2.52, 4.49, "", "start"),   # take B: its "haa haa" is clear (take A blurred it)
    "04": ("s1-a", 4.50, 6.58, "", "start"),
    "05": ("s2-a", 0.00, 5.07, "", "start"),
    "06": ("s2-a", 5.27, 10.79, "", "start"),
    "07": ("s3-a", 0.00, 3.51, "", "start"),
    "08": ("s3-a", 3.63, 5.51, "", "start"),
    "09": ("s5-b", 0.03, 3.95, "", "end"),      # he cuts her off: her "Ivvala..." ends where the Hindi line ended
    "10": ("s5-b", 4.04, 9.27, "", "start"),
    "11": ("s5-b", 9.47, 13.25, "", "start"),
    "12": ("s7-a", 0.00, 3.17, "highpass=f=300,lowpass=f=3800,", "start"),
    "14": ("n-a", 5.12, 11.35, "", "start"),
    "15": ("n-a", 11.88, 21.70, "", "start"),
}
# echoes (assemble-b.py echo()): take, start, end, fade-out s
ECHO = {"e1": ("s1-a", 1.38, 2.32, 0.05, "02"), "e2": ("s3-a", 1.76, 2.64, 0.08, "07"), "e3": ("s5-b", 5.59, 7.04, 0.05, "10")}
# hook pieces (audio.py: beta / aaj / shout), from the S5 take; gain chain as the Hindi slices of voice-full-b
HOOK = {"beta": ("s5-b", 0.03, 0.66, "09"), "aaj": ("s5-b", 0.92, 2.78, "09"), "shout": ("s5-b", 4.04, 7.02, "10")}

L = {x["id"]: x for x in json.load(open(ME + "lines.json"))}
marks = {m["beat"][:2]: m for m in json.load(open(HI + "video-v9b/voice/assembly-b.json")) if m["beat"]}
HT = json.load(open(HI + "video-v9c/hook/timeline.json"))


def cut(take, a, b, out, extra="", tempo=1.0, fade_out=0.03, trim=True):
    t = f",atempo={tempo}" if tempo != 1.0 else ""
    ff("-i", V + "takes/" + take + ".mp3", "-af",
       f"atrim={a}:{b},asetpts=N/SR/TB,{TRIM + ',' if trim else ''}afade=t=in:d=0.015,areverse,afade=t=in:d={fade_out},areverse,{extra}aformat=sample_rates={SR}:channel_layouts=mono{t}",
       "-ar", str(SR), "-ac", "1", "-c:a", "pcm_f32le", out)
    return out


def gain(p, target, out, tp_max=-1.5):
    I, _ = loud(p); g = target - I
    ff("-i", p, "-af", f"volume={g:.2f}dB", "-c:a", "pcm_f32le", out)
    I2, TP = loud(out)
    if TP > tp_max:  # a peak over the Hindi beats' own ceiling (loudnorm TP -1.5): a soft limiter, level re-matched
        ff("-i", p, "-af", f"volume={g:.2f}dB,aresample=176400,alimiter=limit={10 ** (tp_max / 20):.4f}:attack=1:release=50:level=0,aresample={SR}",
           "-c:a", "pcm_f32le", TMP + "lim.wav")
        I3, _ = loud(TMP + "lim.wav")
        ff("-i", TMP + "lim.wav", "-af", f"volume={target - I3:.2f}dB", "-c:a", "pcm_f32le", out)
        I2, TP = loud(out)
    return round(g, 2), round(I2, 2), round(TP, 2)


def hindi_lufs(t, d):
    ff("-ss", str(t), "-t", str(d), "-i", VB, TMP + "hi.wav"); return loud(TMP + "hi.wav")[0]


rep = {"beats": [], "echoes": [], "hook": []}
nb = sf.info(VB).frames
track = np.zeros(nb)
# ---------- beats ----------
for bid, (take, a, b, extra, place) in BEATS.items():
    m, ln = marks[bid], L[bid]
    raw = cut(take, a, b, TMP + bid + "-raw.wav", extra)
    d0 = dur(raw)
    tempo = TEMPO[ln["pace"]]
    if d0 / tempo > m["dur"]:  # the pace slow-down only as far as the slot allows; never a speed-up
        tempo = max(tempo, d0 / m["dur"]) if d0 <= m["dur"] else 1.0
    if tempo != 1.0: ff("-i", raw, "-af", f"atempo={tempo}", "-c:a", "pcm_f32le", TMP + bid + "-t.wav"); raw = TMP + bid + "-t.wav"
    target = hindi_lufs(m["t"], m["dur"])
    g, I, TP = gain(raw, target, V + "beats/" + bid + ".wav")
    x, _ = sf.read(V + "beats/" + bid + ".wav")
    t0 = m["t"] if place == "start" else m["t"] + m["dur"] - len(x) / SR
    i0 = int(round(t0 * SR)); track[i0:i0 + len(x)] += x[: nb - i0]
    rep["beats"].append({"id": bid, "take": take, "cut": [a, b], "tempo": tempo, "dur": round(len(x) / SR, 2), "slot": m["dur"],
                         "over": round(len(x) / SR - m["dur"], 2), "b_start": round(t0, 2), "posted_start": round(t0 + HOOK_START, 2),
                         "posted_end": round(t0 + HOOK_START + len(x) / SR, 2), "hindi_lufs": target, "gain_dB": g, "lufs": I, "tp": TP})

# ---------- echoes: assemble-b.py echo() on the Telugu take, levelled to the Hindi echo ----------
for eid, (take, a, b, fo, srcb) in ECHO.items():
    m = marks[eid]; tempo = next(r["tempo"] for r in rep["beats"] if r["id"] == srcb)
    raw = cut(take, a, b, TMP + eid + "-raw.wav", "", tempo, fo, trim=False)
    ff("-i", raw, "-af", "lowpass=f=3000,aecho=0.8:0.7:180|360:0.35|0.2", "-c:a", "pcm_f32le", TMP + eid + "-fx.wav")
    target = hindi_lufs(m["t"], m["dur"])
    g, I, TP = gain(TMP + eid + "-fx.wav", target, V + "beats/" + eid + ".wav", -2.0)
    x, _ = sf.read(V + "beats/" + eid + ".wav")
    i0 = int(round(m["t"] * SR)); track[i0:i0 + len(x)] += x[: nb - i0]
    rep["echoes"].append({"id": eid, "take": take, "cut": [a, b], "dur": round(len(x) / SR, 2), "slot": m["dur"],
                          "posted_start": round(m["t"] + HOOK_START, 2), "posted_end": round(m["t"] + HOOK_START + len(x) / SR, 2),
                          "hindi_lufs": target, "lufs": I})

pk = np.max(np.abs(track))
sf.write(V + "voice-full-te.wav", track, SR, subtype="FLOAT")
rep["voice_track"] = {"samples": len(track), "hindi_samples": nb, "peak_dBFS": round(20 * np.log10(pk), 2)}

# ---------- hook pieces: the same tempo and level gain as their source beat ----------
for k, (take, a, b, srcb) in HOOK.items():
    r = next(r for r in rep["beats"] if r["id"] == srcb)
    p = cut(take, a, b, TMP + "h-" + k + ".wav", "", r["tempo"], 0.04 if k == "aaj" else 0.06)
    ff("-i", p, "-af", f"volume={r['gain_dB']}dB", "-c:a", "pcm_f32le", V + "hook-" + k + ".wav")
    rep["hook"].append({"piece": k, "take": take, "cut": [a, b], "dur": round(dur(V + "hook-" + k + ".wav"), 2),
                        "at": round(HT["times"][k] - HOOK_SHIFT, 2), "ends": round(HT["times"][k] - HOOK_SHIFT + dur(V + "hook-" + k + ".wav"), 2)})

# ---------- hook graph: audio.py with the Telugu pieces (each piece whole, its own fades already in) ----------
def hook(out):
    S = HI + "media/sfx/"; G = 5.7; T = HT["times"]; ins, fl, mix = [], [], []

    def add(path, t, g=1.0, chain=""):
        if "asetrate" in chain:
            o = TMP + "fx%02d.wav" % len(ins)
            ff("-i", path, "-af", "aformat=sample_rates=48000:channel_layouts=stereo" + chain, "-ar", "48000", o)
            path, chain = o, ""
        i = len(ins) // 2; ins.extend(["-i", path]); ms = int(round(t * 1000))
        fl.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo{chain},volume={g},adelay={ms}|{ms}[a{i}]")
        mix.append(f"[a{i}]")
    for k in ("beta", "aaj", "shout"):
        room = ",aecho=1.0:0.92:28|47:0.10|0.06" if k == "shout" else ""
        add(V + "hook-" + k + ".wav", T[k], 10 ** ((G + (0.6 if k == "shout" else -0.8)) / 20), room)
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
    graph = ";".join(fl) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,apad,atrim={HOOK_SHIFT}:{T['end']},asetpts=PTS-STARTPTS,aresample=192000,alimiter=limit=0.84:attack=2:release=60:level=0,aresample=48000[o]"
    ff(*ins, "-filter_complex", graph, "-map", "[o]", "-ar", "48000", "-c:a", "pcm_s16le", out)


hook(A + "hook-te.wav")

# ---------- B: mix.sh's last stage with the Telugu voice, the posted mix's own gain and limit ----------
proof = json.load(open(ME + "bed/proof.json"))["b_rebuilt_vs_mix-full.wav"]
G, LIM = proof["gain_dB"], proof["limit_dB"]
W = HI + "video-v9b/mix/"
ff("-i", V + "voice-full-te.wav", "-i", W + "music-full.wav", "-i", W + "foley-full.wav", "-filter_complex",
   "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[v][1:a][2:a]amix=inputs=3:normalize=0:duration=first",
   "-ar", "48000", "-c:a", "pcm_f32le", TMP + "pre.wav")
ff("-i", TMP + "pre.wav", "-af", f"volume={G}dB,aresample=192000,alimiter=limit={round(10 ** (LIM / 20), 4)}:attack=2:release=60:level=0,aresample=48000",
   "-c:a", "pcm_s16le", A + "b-te.wav")

# ---------- join at 13.90 (join-c.sh) ----------
ff("-i", A + "hook-te.wav", "-i", A + "b-te.wav", "-filter_complex",
   "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:13.9,asetpts=PTS-STARTPTS[a0];"
   "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.005,asetpts=PTS-STARTPTS[a1];[a0][a1]concat=n=2:v=0:a=1[a]",
   "-map", "[a]", "-c:a", "pcm_s16le", A + OUT + ".wav")
ff("-i", A + OUT + ".wav", "-c:a", "libmp3lame", "-b:a", "192k", A + OUT + ".mp3")
I, TP = loud(A + OUT + ".wav")
rep["mix"] = {"gain_dB": G, "limit_dB": LIM, "I_LUFS": I, "TP_dBTP": TP, "dur": round(dur(A + OUT + ".wav"), 3),
              "bed_dur": round(dur(ME + "bed/bed-full.wav"), 3), "posted": json.load(open(ME + "bed/proof.json"))["loudness_posted"]}
json.dump(rep, open(A + OUT + ".json", "w"), indent=1)
# mp3 copies of every beat, echo and hook piece for the review page's per-line players
os.makedirs(V + "mp3", exist_ok=True)
for f in sorted(os.listdir(V + "beats")) + ["hook-beta.wav", "hook-aaj.wav", "hook-shout.wav"]:
    ff("-i", (V + "beats/" if not f.startswith("hook") else V) + f, "-c:a", "libmp3lame", "-b:a", "160k", V + "mp3/" + f[:-4] + ".mp3")
subprocess.run(["rm", "-rf", TMP])
for r in rep["beats"]: print(r)
for r in rep["echoes"] + rep["hook"]: print(r)
print(rep["voice_track"]); print(rep["mix"])
