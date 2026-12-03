#!/usr/bin/env python3
"""Self-check of audio/dub-te-v2.wav (job 3A; copy of check_dub.py). Writes audio/check-v2.json and voice/v2/heard.txt.
- heard: Whisper (large-v3-turbo q4) on every beat, echo and hook piece vs the script (Telugu, roman spelling differs: read it)
- edges: level of the first and last 25 ms of each beat vs the beat's loudest 100 ms (a cut word shows a loud edge)
- audible: in each line window, the voice (dub minus bed) over the bed, Telugu vs Hindi (posted minus bed)
- no Hindi: dub minus bed outside the Telugu windows must be near silent (the bed is voice-free, job 1 proof)
- scenes: every beat starts and ends inside its scene (B scene starts from assembly-b.json)
Run: .venv-voice/bin/python projects/everyday-ai-mummy-birthday-te/check_dub_v2.py"""
import json, os, subprocess
import numpy as np, soundfile as sf, mlx_whisper

ME = os.path.dirname(os.path.abspath(__file__)) + "/"
HI = os.path.abspath(ME + "../everyday-ai-mummy-birthday-hi") + "/"
R = json.load(open(ME + "audio/dub-te-v2.json"))
L = {x["id"]: x for x in json.load(open(ME + "lines.json"))}
MODEL = "mlx-community/whisper-large-v3-turbo-q4"


def db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def rd(p):
    x, sr = sf.read(p, dtype="float64", always_2d=True); return x.mean(axis=1), sr


out = {"heard": [], "edges": [], "audible": [], "scenes": []}
# v2 script in Telugu letters, from the voice/v2 scene files (tags stripped)
import re
SCRIPT = {}
for k, f, n in [("02", "s1-02", 0), ("03", "s1-1", 1), ("04", "s1-1", 2), ("05", "s2-1", 0), ("07", "s3-1", 0), ("08", "s3-1", 1),
                ("09", "s5-1", 0), ("10", "s5-1", 1), ("11", "s5-1", 2), ("01", "n-2", 0), ("15", "n-2", 1)]:
    ln = [x for x in open(ME + "voice/v2/" + f + ".txt").read().splitlines() if x.strip()][n]
    SCRIPT[k] = re.sub(r"\[[^]]*\]\s*", "", ln).strip()
SCRIPT["06"] = "నడిచి వెళ్తే సుమారు ట్వెంటీ వన్ మినిట్స్. మీ దారిలో లక్డీకాపూల్ వస్తుంది, అక్కడ స్వీట్ షాపులు ఉన్నాయి."
SCRIPT.update({k: L[k]["tes"] for k in ("12", "14")})
SCRIPT.update({"e1": "ఎలా ఉన్నాను?", "e2": "కాజు కట్లీ కూడా తెచ్చాను", "e3": "పొద్దుటి నుంచి బుర్ర తింటున్నావ్",
               "beta": "నాన్నా!", "aaj": "పాయసమా, క్యారెట్ హల్వానా?", "shout": "అబ్బా, ఏంటమ్మా! పొద్దుటి నుంచి బుర్ర తింటున్నావ్!"})
# ---------- heard ----------
lines = []
items = [(b["id"], ME + b["file"]) for b in R["beats"]] + [(e["id"], ME + e["file"]) for e in R["echoes"]] + \
        [("hook-" + h["piece"], ME + h["file"]) for h in R["hook"]]
# echoes: Whisper cannot read the lowpass + echo version, so also the dry cut from the take
E = {e["id"]: (e["take"], *e["cut"]) for e in R["echoes"]}
for eid, (tk, a, b) in E.items():
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ME + "voice/" + tk + ".mp3", "-af", f"atrim={a}:{b}", ME + "voice/_" + eid + ".wav"], check=True)
    items.append((eid + "-dry", ME + "voice/_" + eid + ".wav"))
for bid, p in items:
    t = mlx_whisper.transcribe(p, language="te", path_or_hf_repo=MODEL)["text"].strip()
    ref = SCRIPT.get(bid.replace("-dry", "").replace("hook-", ""), "")
    out["heard"].append({"id": bid, "script": ref, "heard": t})
    lines.append(f"{bid:10} script: {ref}\n{'':10} heard:  {t}\n")
open(ME + "voice/v2/heard.txt", "w").write("\n".join(lines))
for eid in E: os.remove(ME + "voice/_" + eid + ".wav")

# ---------- edges ----------
for b in R["beats"]:
    x, sr = rd(ME + b["file"])
    n, w = int(0.025 * sr), int(0.1 * sr)
    peak = max(db(x[i:i + w]) for i in range(0, len(x) - w, w // 2))
    out["edges"].append({"id": b["id"], "head_dB_below_peak": round(peak - db(x[:n]), 1), "tail_dB_below_peak": round(peak - db(x[-n:]), 1)})

hv, hsr = rd(HI + "video-v9b/voice/voice-full-b.wav")
for m in json.load(open(HI + "video-v9b/voice/assembly-b.json")):
    if not m["beat"] or m["beat"][0] == "e": continue
    x = hv[int(m["t"] * hsr):int((m["t"] + m["dur"]) * hsr)]; n, w = int(0.025 * hsr), int(0.1 * hsr)
    peak = max(db(x[i:i + w]) for i in range(0, len(x) - w, w // 2))
    out["edges"].append({"id": "HINDI " + m["beat"][:2], "head_dB_below_peak": round(peak - db(x[:n]), 1), "tail_dB_below_peak": round(peak - db(x[-n:]), 1)})
# ---------- audible / no Hindi ----------
dub, sr = rd(ME + "audio/dub-te-v2.wav")
bed, _ = rd(ME + "bed/bed-full.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", HI + "out/final-instagram-c.mp4", "-vn", "-ac", "2", "-ar", "48000", ME + "audio/_posted.wav"], check=True)
post, _ = rd(ME + "audio/_posted.wav"); os.remove(ME + "audio/_posted.wav")
lag = json.load(open(ME + "bed/proof.json"))["posted_c_vs_hook+B_rebuilt"]["aac_lag_samples"]
post = post[lag:]
n = min(len(dub), len(bed), len(post)); dub, bed, post = dub[:n], bed[:n], post[:n]
voice_te, voice_hi = dub - bed, post - bed
mask = np.zeros(n, bool)
wins = [(b["id"], b["posted_start"], b["posted_end"]) for b in R["beats"]] + \
       [(e["id"], e["posted_start"], e["posted_end"]) for e in R["echoes"]] + \
       [("hook-" + h["piece"], h["at"], h["ends"]) for h in R["hook"]]
for bid, a, e in wins:
    i, j = int(a * sr), int(e * sr); mask[max(0, i - int(0.1 * sr)):j + int(0.6 * sr)] = True  # echo tails ring on
    li = L.get(bid if not bid.startswith("hook") else {"hook-beta": "H1", "hook-aaj": "H2", "hook-shout": "H3"}[bid])
    sh = 0.15 if bid.startswith("hook") else 0.0  # the posted hook plays 0.15 s before its timeline (build_dub.py HOOK_SHIFT)
    hi_i, hi_j = int((li["start"] - sh) * sr), int((li["end"] - sh) * sr)
    out["audible"].append({"id": bid, "te_voice_over_bed_dB": round(db(voice_te[i:j]) - db(bed[i:j]), 1),
                           "hi_voice_over_bed_dB": round(db(voice_hi[hi_i:hi_j]) - db(bed[hi_i:hi_j]), 1)})
rest = voice_te[~mask]
# the limiter acts on the summed signal, so dub minus bed is not exactly zero next to speech: report it per 0.5 s block
blk = int(0.5 * sr); idx = np.where(~mask)[0]
worst = -200.0; worst_t = 0
for k in range(0, len(idx) - blk, blk):
    seg = idx[k:k + blk]
    if seg[-1] - seg[0] != blk - 1: continue
    v = db(voice_te[seg])
    if v > worst: worst, worst_t = v, seg[0] / sr
out["no_hindi"] = {"residual_outside_te_windows_dB": round(db(rest), 1), "worst_0.5s_block_dB": round(worst, 1),
                   "worst_at_s": round(worst_t, 2), "bed_level_dB": round(db(bed), 1)}

# ---------- scenes ----------
A = json.load(open(HI + "video-v9b/voice/assembly-b.json"))
sc = [(x["scene"].split()[0], x["t"] + 13.9) for x in A if x["scene"][:1] == "S" and x["scene"][1:2].isdigit()]
starts = []
for s, t in sc:
    if s not in [q for q, _ in starts]: starts.append((s, t))
starts.append(("end", 13.9 + 126.865))
for bid, a, e in wins[:-3]:
    sc_i = max(k for k, (_, t) in enumerate(starts[:-1]) if t <= a + 1e-6)
    out["scenes"].append({"id": bid, "scene": starts[sc_i][0], "start": a, "end": e, "scene_end": round(starts[sc_i + 1][1], 2),
                          "inside": e <= starts[sc_i + 1][1]})
json.dump(out, open(ME + "audio/check-v2.json", "w"), indent=1, ensure_ascii=False)
for k in ("edges", "audible", "scenes"):
    for r in out[k]: print(k, r)
print(out["no_hindi"])
