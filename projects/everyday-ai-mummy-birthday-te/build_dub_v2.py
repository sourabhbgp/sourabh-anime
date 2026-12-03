#!/usr/bin/env python3
"""Telugu dub v2 (job 3A): Sourabh's notes on v1. A copy of build_dub.py (v1 stays as it was) with the v2 takes
(voice/v2/takes; picks and reasons in REPORT-JOB3A.md), Ask Maps in Telugu (Janaki), the longer S5 line 09, louder echoes, and the
timeline json the video worker (job 3B) re-times the mouths from.

v1 description:

Takes (ElevenLabs Text to Dialogue, eleven_v4, language te; voice/tts.py) -> beats cut at the pauses -> each beat in its
Hindi slot (B time from the Hindi assembly-b.json) and levelled to its Hindi beat (ebur128 integrated, static gain) ->
voice/voice-full-te.wav (same length as voice-full-b.wav) -> the Hindi mix's last stage with the Telugu track in place of
voice-full-b.wav (music-full + foley-full untouched, the same static gain and limiter as the posted mix) -> hook rebuilt
with the three Telugu hook pieces (the same SFX graph as the Hindi audio.py) -> joined at 13.90 s like join-c.sh.

Reads the Hindi project, never writes there. Run: .venv-voice/bin/python projects/everyday-ai-mummy-birthday-te/build_dub_v2.py [kenney_dir]
Writes: voice/v2/beats/*.wav, voice/v2/voice-full-te-v2.wav, voice/v2/hook-*.wav, voice/v2/mp3/, audio/hook-te-v2.wav,
audio/b-te-v2.wav, audio/dub-te-v2.wav + .mp3, audio/dub-te-v2.json"""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf

ME = os.path.dirname(os.path.abspath(__file__)) + "/"
ROOT = os.path.abspath(ME + "../../") + "/"
HI = ROOT + "projects/everyday-ai-mummy-birthday-hi/"
VB = HI + "video-v9b/voice/voice-full-b.wav"
KEN = (sys.argv[1] if len(sys.argv) > 1 else "/private/tmp/claude-501/s/286730008666/scratchpad/kenney").rstrip("/") + "/"
V, A, TMP = ME + "voice/", ME + "audio/", ME + "voice/_tmp2/"
W2 = V + "v2/"
for d in (W2 + "beats", A, TMP): os.makedirs(d, exist_ok=True)
SR = 44100
OUT = "dub-te-v2"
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
# take paths are relative to voice/ ("takes/.." = v1 takes, "v2/takes/.." = v2 takes). A cut "a" may be a list of
# (start, end) ranges joined with a 30 ms crossfade (used to shorten one breath pause).
BEATS = {
    "01": ("v2/takes/n-A", 0.00, 4.26, "", "start"),       # "Saurabh" spelled in roman: heard "సోరబ" (v1 "సావరబ")
    "02": ("v2/takes/s1-D", 0.00, 2.46, "", "start"),      # excited single-line take, question lifts
    "03": ("v2/takes/s1-B", 4.36, 6.05, "", "start"),
    "04": ("v2/takes/s1-C", 5.46, 7.51, "", "start"),
    "05": ("v2/takes/s2-A", 0.21, 5.41, "", "start"),      # Telugu to Ask Maps
    "06": ("v2/test/am-janaki", 0.00, 7.26, "", "start"),  # Ask Maps in Telugu, voice Janaki
    "07": ("v2/takes/s3-B", 0.00, 4.84, "", "start"),
    "08": ("v2/takes/s3-B", 5.16, 7.02, "", "start"),
    "09": ("v2/takes/s5-C", [(0.00, 2.97), (3.22, 5.23)], None, "", "end"),  # breath pause 0.70 -> 0.45; ends where Hindi ended
    "10": ("v2/takes/s5-C", 5.56, 10.83, "", "start"),
    "11": ("v2/takes/s5-B", 11.21, 15.66, "", "start"),
    "12": ("takes/s7-a", 0.00, 3.17, "highpass=f=300,lowpass=f=3800,", "start"),  # Neha: v1 take kept
    "14": ("takes/n-a", 5.12, 11.35, "", "start"),         # v1 take kept (no name in it)
    "15": ("v2/takes/n-A", 5.00, 14.44, "", "start"),      # "part-two" heard as "Part 2"
}
# echoes (assemble-b.py echo()): take, start, end, fade-out s, source beat
ECHO = {"e1": ("v2/takes/s1-D", 1.74, 2.46, 0.05, "02"), "e2": ("v2/takes/s3-B", 3.42, 4.84, 0.08, "07"),
        "e3": ("v2/takes/s5-C", 7.22, 8.59, 0.05, "10")}
# v2: echoes raised over the Hindi echo level (Sourabh: read clearly, still a memory), lighter lowpass and echo
ECHO_LIFT = {"e1": 4.0, "e2": 4.0, "e3": 3.0}
# v2: the call (09) and the broken line (11) sat 1.6 to 1.7 dB under the Hindi over the bed (check_dub_v2): +1 dB each
GAIN_ADJ = {"09": 1.0, "11": 1.0}
ECHO_FX = "lowpass=f=3600,aecho=0.8:0.7:180|360:0.28|0.15"
# hook pieces (audio.py: beta / aaj / shout), from the S5 take. The long 09 wording does not fit before the shout (it
# needs about 4.3 s, the hook has 1.86 s), so H2 keeps "Payasama, carrot halwana?"
HOOK = {"beta": ("v2/takes/s5-C", 0.00, 0.58, "09"), "aaj": ("v2/takes/s5-C", 0.92, 2.74, "09"),
        "shout": ("v2/takes/s5-C", 5.56, 8.59, "10")}
ROMAN = {"01": "Ivvala Saurabh valla Amma birthday... Saurabh ki gurte ledu.",
         "02": "Nanna! Choodu... ela unnanu?", "03": "Haa haa... baagunnav le.", "04": "Nanna, gudiki teesuke...",
         "05": "Birla Mandir ki vellali. Daarilo sweet shop cheppu... nadichi ela vellali?",
         "06": "Nadichi velithe sumaaru twenty-one minutes. Mee daarilo Lakdikapul vastundi, akkada sweet shops unnayi.",
         "07": "Idigo Nanna, gudi prasadam. Neeku ishtamaina kaju katli kuda techaanu.",
         "08": "Amma, tarvata! Akkada pettey.", "09": "Nanna! Payasama, carrot halwana? Em cheyamantav... nee kosam?",
         "10": "Abba, entamma! Podduti nunchi burra tintunnav! Edo okati chey, game lo unna ippudu!",
         "11": "Annam pettaanu, kanna... time unnappudu... tinu.", "12": "Annayya! Ammaki wish chesaava? Gift enti?",
         "14": "Eleven daatipoyindi... shops kuda moosesaaru. Amma birthday ayipovadaniki okka gante undi.",
         "15": "Meeru Saurabh aithe, em chestaru? Comment lo cheppandi. Amma birthday marchipoye mee intlo vaallaki ee video pampandi, part two kosam follow avvandi.",
         "e1": "ela unnanu?", "e2": "kaju katli kuda techaanu", "e3": "podduti nunchi burra tintunnav",
         "beta": "Nanna!", "aaj": "Payasama, carrot halwana?", "shout": "Abba, entamma! Podduti nunchi burra tintunnav!"}
SPK = {"01": "NARRATOR", "02": "MUMMY", "03": "BETA", "04": "MUMMY", "05": "MUMMY", "06": "ASKMAPS", "07": "MUMMY",
       "08": "BETA", "09": "MUMMY", "10": "BETA", "11": "MUMMY", "12": "NEHA", "14": "NARRATOR", "15": "NARRATOR",
       "e1": "MUMMY", "e2": "MUMMY", "e3": "BETA", "beta": "MUMMY", "aaj": "MUMMY", "shout": "BETA"}

L = {x["id"]: x for x in json.load(open(ME + "lines.json"))}
marks = {m["beat"][:2]: m for m in json.load(open(HI + "video-v9b/voice/assembly-b.json")) if m["beat"]}
HT = json.load(open(HI + "video-v9c/hook/timeline.json"))


def src(take, a, b):
    """the take file and the cut range; a list of ranges is joined first (30 ms crossfade at each join)"""
    if not isinstance(a, list): return V + take + ".mp3", a, b
    parts = []
    for x, y in a:
        ff("-i", V + take + ".mp3", "-af", f"atrim={x}:{y},asetpts=N/SR/TB", "-ar", str(SR), "-ac", "1", "-c:a", "pcm_f32le", TMP + "part.wav")
        parts.append(sf.read(TMP + "part.wav")[0])
    n = int(0.03 * SR); ramp = np.linspace(0, 1, n); y = parts[0]
    for p in parts[1:]:
        y = np.concatenate([y[:-n], y[-n:] * (1 - ramp) + p[:n] * ramp, p[n:]])
    o = TMP + "joined-" + take.replace("/", "_") + ".wav"; sf.write(o, y, SR, subtype="FLOAT")
    return o, 0, len(y) / SR


def cut(take, a, b, out, extra="", tempo=1.0, fade_out=0.03, trim=True):
    t = f",atempo={tempo}" if tempo != 1.0 else ""
    f, a, b = src(take, a, b)
    ff("-i", f, "-af",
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
    target = hindi_lufs(m["t"], m["dur"]) + GAIN_ADJ.get(bid, 0.0)
    g, I, TP = gain(raw, target, W2 + "beats/" + bid + ".wav")
    x, _ = sf.read(W2 + "beats/" + bid + ".wav")
    t0 = m["t"] if place == "start" else m["t"] + m["dur"] - len(x) / SR
    i0 = int(round(t0 * SR)); track[i0:i0 + len(x)] += x[: nb - i0]
    rep["beats"].append({"id": bid, "take": take, "cut": [a, b], "tempo": tempo, "dur": round(len(x) / SR, 2), "slot": m["dur"],
                         "over": round(len(x) / SR - m["dur"], 2), "file": "voice/v2/beats/" + bid + ".wav",
                         "speaker": SPK[bid], "roman": ROMAN[bid], "b_start": round(t0, 2), "posted_start": round(t0 + HOOK_START, 2),
                         "posted_end": round(t0 + HOOK_START + len(x) / SR, 2), "hindi_lufs": target, "gain_dB": g, "lufs": I, "tp": TP})

# ---------- echoes: assemble-b.py echo() on the Telugu take, levelled to the Hindi echo ----------
for eid, (take, a, b, fo, srcb) in ECHO.items():
    m = marks[eid]; tempo = next(r["tempo"] for r in rep["beats"] if r["id"] == srcb)
    raw = cut(take, a, b, TMP + eid + "-raw.wav", "", tempo, fo, trim=False)
    ff("-i", raw, "-af", ECHO_FX, "-c:a", "pcm_f32le", TMP + eid + "-fx.wav")
    target = hindi_lufs(m["t"], m["dur"]) + ECHO_LIFT[eid]
    g, I, TP = gain(TMP + eid + "-fx.wav", target, W2 + "beats/" + eid + ".wav", -2.0)
    x, _ = sf.read(W2 + "beats/" + eid + ".wav")
    i0 = int(round(m["t"] * SR)); track[i0:i0 + len(x)] += x[: nb - i0]
    rep["echoes"].append({"id": eid, "take": take, "cut": [a, b], "dur": round(len(x) / SR, 2), "slot": m["dur"],
                          "posted_start": round(m["t"] + HOOK_START, 2), "posted_end": round(m["t"] + HOOK_START + len(x) / SR, 2),
                          "file": "voice/v2/beats/" + eid + ".wav", "speaker": SPK[eid], "roman": ROMAN[eid],
                          "hindi_lufs": round(target - ECHO_LIFT[eid], 1), "lift_dB": ECHO_LIFT[eid], "lufs": I})

pk = np.max(np.abs(track))
sf.write(W2 + "voice-full-te-v2.wav", track, SR, subtype="FLOAT")
rep["voice_track"] = {"samples": len(track), "hindi_samples": nb, "peak_dBFS": round(20 * np.log10(pk), 2)}

# ---------- hook pieces: the same tempo and level gain as their source beat ----------
for k, (take, a, b, srcb) in HOOK.items():
    r = next(r for r in rep["beats"] if r["id"] == srcb)
    p = cut(take, a, b, TMP + "h-" + k + ".wav", "", r["tempo"], 0.04 if k == "aaj" else 0.06)
    ff("-i", p, "-af", f"volume={r['gain_dB'] - GAIN_ADJ.get(srcb, 0.0)}dB", "-c:a", "pcm_f32le", W2 + "hook-" + k + ".wav")
    rep["hook"].append({"piece": k, "take": take, "cut": [a, b], "dur": round(dur(W2 + "hook-" + k + ".wav"), 2),
                        "file": "voice/v2/hook-" + k + ".wav", "speaker": SPK[k], "roman": ROMAN[k],
                        "at": round(HT["times"][k] - HOOK_SHIFT, 2), "ends": round(HT["times"][k] - HOOK_SHIFT + dur(W2 + "hook-" + k + ".wav"), 2)})

# ---------- S2 caption phrases (job 3B word-by-word cards): phrase times from the pauses of the placed beat ----------
PHRASES = {"05": ["Birla Mandir ki vellali.", "Daarilo sweet shop cheppu...", "nadichi ela vellali?"],
           "06": ["Nadichi velithe sumaaru 21 minutes.", "Mee daarilo Lakdikapul vastundi,", "akkada sweet shops unnayi."]}
for r in rep["beats"]:
    if r["id"] not in PHRASES: continue
    o = subprocess.run(["ffmpeg", "-i", ME + r["file"], "-af", "silencedetect=n=-35dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]; se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
    gaps = [(a, b) for a, b in zip(ss, se) if 0.05 < a and b < r["dur"] - 0.05]
    assert len(gaps) == len(PHRASES[r["id"]]) - 1, (r["id"], gaps)
    edges = [0.0] + [g for ab in gaps for g in ab] + [r["dur"]]
    r["phrases"] = [{"text": t, "posted_start": round(r["posted_start"] + edges[2 * k], 2), "posted_end": round(r["posted_start"] + edges[2 * k + 1], 2)}
                    for k, t in enumerate(PHRASES[r["id"]])]
rep["note"] = ("Job 3A v2 beats on the POSTED timeline (seconds). Beats and echoes: posted_start/posted_end. Hook pieces: at/ends "
               "are posted seconds too (the hook starts at 0). Mouths: run lipflap on each 'file'. Echoes are lowpassed memory "
               "voices over the grey flashes (no mouth). The mix (dub-te-v2.wav) is written after this file.")
json.dump(rep, open(A + OUT + ".json", "w"), indent=1, ensure_ascii=False)  # early copy for job 3B; rewritten with the mix below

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
        add(W2 + "hook-" + k + ".wav", T[k], 10 ** ((G + (0.6 if k == "shout" else -0.8)) / 20), room)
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


hook(A + "hook-te-v2.wav")

# ---------- B: mix.sh's last stage with the Telugu voice, the posted mix's own gain and limit ----------
proof = json.load(open(ME + "bed/proof.json"))["b_rebuilt_vs_mix-full.wav"]
G, LIM = proof["gain_dB"], proof["limit_dB"]
W = HI + "video-v9b/mix/"
ff("-i", W2 + "voice-full-te-v2.wav", "-i", W + "music-full.wav", "-i", W + "foley-full.wav", "-filter_complex",
   "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[v][1:a][2:a]amix=inputs=3:normalize=0:duration=first",
   "-ar", "48000", "-c:a", "pcm_f32le", TMP + "pre.wav")
ff("-i", TMP + "pre.wav", "-af", f"volume={G}dB,aresample=192000,alimiter=limit={round(10 ** (LIM / 20), 4)}:attack=2:release=60:level=0,aresample=48000",
   "-c:a", "pcm_s16le", A + "b-te-v2.wav")

# ---------- join at 13.90 (join-c.sh) ----------
ff("-i", A + "hook-te-v2.wav", "-i", A + "b-te-v2.wav", "-filter_complex",
   "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:13.9,asetpts=PTS-STARTPTS[a0];"
   "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.005,asetpts=PTS-STARTPTS[a1];[a0][a1]concat=n=2:v=0:a=1[a]",
   "-map", "[a]", "-c:a", "pcm_s16le", A + OUT + ".wav")
ff("-i", A + OUT + ".wav", "-c:a", "libmp3lame", "-b:a", "192k", A + OUT + ".mp3")
I, TP = loud(A + OUT + ".wav")
rep["mix"] = {"gain_dB": G, "limit_dB": LIM, "I_LUFS": I, "TP_dBTP": TP, "dur": round(dur(A + OUT + ".wav"), 3),
              "bed_dur": round(dur(ME + "bed/bed-full.wav"), 3), "posted": json.load(open(ME + "bed/proof.json"))["loudness_posted"]}
json.dump(rep, open(A + OUT + ".json", "w"), indent=1, ensure_ascii=False)
# mp3 copies of every beat, echo and hook piece for the review page's per-line players
os.makedirs(W2 + "mp3", exist_ok=True)
for f in sorted(os.listdir(W2 + "beats")) + ["hook-beta.wav", "hook-aaj.wav", "hook-shout.wav"]:
    ff("-i", (W2 + "beats/" if not f.startswith("hook") else W2) + f, "-c:a", "libmp3lame", "-b:a", "160k", W2 + "mp3/" + f[:-4] + ".mp3")
subprocess.run(["rm", "-rf", TMP])
for r in rep["beats"]: print(r)
for r in rep["echoes"] + rep["hook"]: print(r)
print(rep["voice_track"]); print(rep["mix"])
