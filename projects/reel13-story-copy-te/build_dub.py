#!/usr/bin/env python3
"""Poora Telugu dub: the posted bed (music + fx + amb) + the Hindi's wordless sounds (laughs, breaths) + the Telugu
lines, each at its Hindi line's level, room and pan, through the posted limiter. Writes audio/dub-te-<v>.wav + .json,
audio/te-voice.wav (the Telugu voice alone, same clock, post-gain), audio/kept-voice.wav, audio/beats.json.
Run from anywhere: .venv-voice/bin/python projects/reel13-story-copy-te/build_dub.py [v1]"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import lfilter, fftconvolve, correlate
from scipy.ndimage import maximum_filter1d, minimum_filter1d
sys.dont_write_bytecode = True
ME = Path(__file__).resolve().parent; HI = ME.parent / "reel13-story-copy"; SR = 48000
sys.path.insert(0, str(ME / "bed")); sys.path.insert(0, str(ME / "voice"))
from build_bed import chain, rd  # noqa: E402
from split_te import load as load_take, env  # noqa: E402
OUT = sys.argv[1] if len(sys.argv) > 1 else "v1"
LJ = json.load(open(ME / "lines.json")); L = {d["id"]: d for d in LJ["lines"]}; G = json.load(open(ME / "bed/proof.json"))["G"]
# take, pieces (from, to) in the beat wav (cut in real silence) -> where its first sound lands
P = {
 "01": ("s1-b/01", [(0, .91, 2.70), (.91, 2.60, 3.56), (2.60, 9, 5.13)]),
 "02": ("s1r-b/02", [(0, 1.09, 7.96), (1.09, 9, 8.97)]),
 "03": ("s1r-b/03", [(0, 9, 10.40)]),
 "04": ("s1x-b/04", [(0, .94, 11.86), (.94, 2.52, 12.70), (2.52, 9, 14.07)]),
 "05": ("s2r-b/05", [(0, .72, 31.10), (.72, 9, 31.76)]),
 "06": ("s2r-c/06", [(0, .68, 34.02), (.68, 1.64, 34.67), (1.64, 9, 35.58)]),
 "07": ("s3y-b/07", [(0, 1.0, 60.32), (1.0, 9, 61.30)]),
 "08": ("s3y-b/08", [(0, 1.35, 62.52), (1.35, 3.33, 63.98), (3.33, 4.5, 65.95), (4.5, 9, 66.95)]),
 "09": ("s3-a/09", [(0, 1.07, 69.30), (1.07, 2.02, 71.13), (2.02, 9, 72.10)]),
 "10": ("s3x-b/10q", [(0, 9, 73.48)]),
 "11": ("s3y-c/11", [(0, 9, 75.06)]),
 "12": ("s4r-b/12", [(0, .94, 81.80), (.94, 1.95, 82.80), (1.95, 3.07, 83.80), (3.07, 9, 84.74)]),
 "13": ("s4r-c/13", [(0, .96, 98.80), (.96, 9, 99.85)]),
 "14": ("s6-c/14", [(0, 9, 113.44)]),
 "15": ("s3k-c/15", [(0, .92, 116.39), (.92, 9, 117.32)]),
 "16": ("s6-a/16", [(0, 1.9, 119.16), (1.9, 9, 121.30)]),
}
CLASS, KITCH = (0.65, 7, 3, 5), (0.40, 4, 7, 9)
# room IR, wet dB under, pan, pan mix (1 = full, .85 = half 2's), extra chain, phrase ride
TR = {"01": (CLASS, 19, None, 1, "", True), "05": (CLASS, 19, .30, 1, "", False), "06": (CLASS, 12, .30, 1, "highshelf=f=6000:g=-2.5", True),
      "07": (KITCH, 18, .25, 1, "", False), "08": (KITCH, 20, 0.0, 1, "", True), "09": (KITCH, 20, -.05, 1, "", True), "10": (KITCH, 18, -.2, 1, "", False),
      "11": (KITCH, 18, .2, 1, "", False), "12": (CLASS, 17, .25, .85, "", False), "13": (CLASS, 19, -.10, .85, "", True), "14": (CLASS, 21, -.10, .85, "", False)}
for k in ("02", "03", "04"): TR[k] = TR["01"]
for k in ("15", "16"): TR[k] = TR["14"]
VCHAIN = "highpass=f=80,acompressor=threshold=0.1:ratio=2.5:attack=2:release=80:knee=6:makeup=1"
def db(x): return 10 ** (x / 20)
def speech(x, th=36): e = env(x); k = np.nonzero(e > e.max() - th)[0]; return int(k[0] * 240), int((k[-1] + 1) * 240)
def ff(x, c):
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", td + "/i.wav", "-af", c, "-ar", str(SR), "-c:a", "pcm_f32le", td + "/o.wav"], check=True); y = rd(td + "/o.wav")
    y = y[:len(x)]; return np.pad(y, ((0, len(x) - len(y)), (0, 0)))
def kw(x):
    x = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585], x, axis=0)
    return lfilter([1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621], x, axis=0)
def lufs(x): y = kw(x); blk, hop = int(.4 * SR), int(.1 * SR); ms = [(y[i:i + blk] ** 2).mean(0).sum() for i in range(0, max(1, len(y) - blk + 1), hop)]; return float(-.691 + 10 * np.log10(np.mean(ms) + 1e-12))
def make_ir(rt, pre_ms, seed):
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; r = np.random.default_rng(seed)
    tail = np.convolve(r.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same"); ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * .35
    for d, g in [(.005, .5), (.008, .4), (.012, .3), (.016, .25)]: ir[p + int(d * SR)] += g
    return ir / np.abs(ir).max() * .9
IRS = {}
def wet(x, ir):
    if ir not in IRS: IRS[ir] = [make_ir(ir[0], ir[1], s) for s in ir[2:]]
    m = x.mean(1); return np.stack([fftconvolve(m, h)[:len(m)] for h in IRS[ir]], 1)
def room(x, under, ir, ref=None):
    w = wet(x, ir); a, b = (x, w) if ref is None else (ref, wet(ref, ir)); return x + w * db(lufs(a) - under - lufs(b))
def pan(x, p):
    if p is None: return x
    m = x.mean(1); a = (p + 1) * np.pi / 4; return np.stack([m * np.cos(a), m * np.sin(a)], 1) * np.sqrt(2)
def act_db(x, th=25): e = env(x); e = e[e > e.max() - th]; return float(10 * np.log10(np.mean(10 ** (e / 10))))
def limit(x, ceil):
    la = int(.004 * SR); g = np.minimum(1, ceil / (maximum_filter1d(np.abs(x).max(1), 2 * la + 1) + 1e-12)); g = minimum_filter1d(g, 2 * la + 1); r = np.exp(-1 / (.08 * SR)); o = g.copy()
    for i in range(1, len(g)): o[i] = min(g[i], o[i - 1] * r + (1 - r) * g[i])
    return x * o[:, None]
def ramp(x, a, b):
    x = x.copy(); a, b = int(a * SR), int(b * SR); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]; return x
def s2_take(f, src_out, gain, under, extra, start, laugh_from):
    """a Scene 2 take rebuilt exactly as sound/s2/build_s2.py placed it: (whole, laugh only), reel start time"""
    x = np.repeat(load_take(HI / f"voice/s2/{f}")[:int(src_out * SR)][:, None], 2, 1); n = len(x)
    x[:480] *= (np.sin(np.linspace(0, np.pi / 2, 480)) ** 2)[:, None]; k = int(.12 * SR); x[-k:] *= (np.cos(np.linspace(0, np.pi / 2, k)) ** 2)[:, None]
    x = ff(x, VCHAIN + ("," + extra if extra else "")) * db(gain + 9.27); lg = x.copy(); i = int(laugh_from * SR); lg[:i] = 0; lg[i:i + 720] *= np.linspace(0, 1, 720)[:, None]
    return pan(room(x, under, CLASS), .30), pan(room(lg, under, CLASS, ref=x), .30), 29 + start
def words_of(i, src, spans_map):
    """per word and per character times on the reel clock, from the API's alignment mapped through the pieces"""
    t, rid = src.split("/"); J = json.load(open(ME / f"voice/takes/{t}.json")); al = J["alignment"]
    seg = next(s for s in J["voice_segments"] if J["rows"][s["dialogue_input_index"]][0] == rid)
    ci = range(seg["character_start_index"], seg["character_end_index"]); tk = load_take(ME / f"voice/takes/{t}.mp3"); bt = sf.read(ME / f"voice/beats/{src}.wav")[0]
    o0 = int(max(0, seg["start_time_seconds"] - 1) * SR); reg = tk[o0:int((seg["end_time_seconds"] + 1.5) * SR)]; off = (o0 + int(np.argmax(correlate(reg, bt, "valid")))) / SR
    def mp(x):
        x -= off
        for a, b, shift, p, q in spans_map:
            if x < b or (a, b) == (spans_map[-1][0], spans_map[-1][1]): return round(float(np.clip(x, p, q) + shift), 3)
    out, cur, tag = [], None, False
    for k in ci:
        c = al["characters"][k]; s, e = mp(al["character_start_times_seconds"][k]), mp(al["character_end_times_seconds"][k])
        if c == "[": tag = True
        if tag:
            tag = c != "]"; continue
        if c.isspace(): cur = None; continue
        if c in ".,!?…": continue
        if cur is None: cur = dict(te="", start=s, end=e, chars=[]); out.append(cur)
        cur["te"] += c; cur["end"] = e; cur["chars"].append([c, s, e])
    return out
if __name__ == "__main__":
    V = rd(ME / "bed/voice.wav"); N = len(V); B = rd(ME / "bed/bed.wav")
    def put(dst, x, t0): o = int(round(t0 * SR)); dst[o:o + len(x)] += x[:N - o]
    # ---- wordless Hindi voice that stays ----
    keep = np.zeros((N, 2)); log = {}
    for a, b, f1, f2 in [(15.72, 17.60, .03, .1), (73.08, 73.40, .05, .03), (74.43, 74.95, .04, .15), (118.06, 118.60, .04, .15)]:
        keep[int(a * SR):int(b * SR)] += ramp(V[int(a * SR):int(b * SR)], f1, f2)
    bw, bl, bt0 = s2_take("bully-t2.mp3", 4.25, 1.06, 19, "", 2.058, 3.12); kw_, kl, kt0 = s2_take("kid2-t1.mp3", 4.6, 2.29, 12, "highshelf=f=6000:g=-2.5", 5.026, 3.48)
    def snap(x, a, b, t0):                                       # cue times are rounded to 1 ms: find the exact sample
        o = int(round(t0 * SR)); w = V[int(a * SR):int(b * SR)]; return max(range(o - 60, o + 61), key=lambda k: float((x[int(a * SR) - k:int(b * SR) - k] * w).sum())) / SR
    bt0 = snap(bw, 31.2, 33.8, bt0); kt0 = snap(kw_, 35.6, 37.3, kt0)
    t = np.zeros((N, 2)); put(t, bw, bt0); put(t, kw_, kt0); r = slice(int(31.0 * SR), int(38.6 * SR)); log["s2 takes rebuilt minus the posted voice stem (dB, level of stem)"] = [round(float(20 * np.log10(np.sqrt(np.mean(z[r] ** 2)))), 1) for z in (t - V, V)]
    put(keep, bl, bt0); put(keep, kl, kt0 + .40)
    br = np.repeat(load_take(HI / "voice/s456/s6v3/takes/s6l3-v3b.mp3")[int(.02 * SR):int(.27 * SR)][:, None], 2, 1); br = ff(ramp(br, .04, .08), VCHAIN) * db(4.4 + 8.89)
    br = room(np.concatenate([br, np.zeros((int(.5 * SR), 2))]), 21, CLASS); put(keep, pan(br, -.10) * .85 + br * .15, 120.98)
    # ---- the Telugu lines ----
    te = np.zeros((N, 2)); rep = []; beats = []
    for i, (src, pcs) in P.items():
        d = L[i]; ir, under, pp, mixp, extra, ride = TR[i]; x = sf.read(ME / f"voice/beats/{src}.wav")[0]; t0 = pcs[0][2]; n = int(8 * SR); line = np.zeros(n); spans = []; smap = []
        for a, b, at in pcs:
            y = x[int(a * SR):int(min(b, len(x) / SR) * SR)].copy(); p, q = speech(y); pre = min(p, int(.05 * SR)); z = y[p - pre:min(len(y), q + int(.14 * SR))]; f = int(.015 * SR)
            k = max(pre, 48); z[:min(f, k)] *= np.linspace(0, 1, min(f, k)); z[-2 * f:] *= np.linspace(1, 0, 2 * f)
            o = int((at - t0) * SR) + int(.1 * SR) - pre; line[o:o + len(z)] += z; spans.append((at, at + (q - p) / SR)); smap.append((a, b, at - (int(a * SR) + p) / SR, (int(a * SR) + p) / SR, (int(a * SR) + q) / SR))
        if ride and len(spans) > 1:                                   # posted phrase ride: > 1.5 dB off the median phrase is brought to 1.5
            lv = [act_db(line[int((a - t0 + .1) * SR):int((b - t0 + .1) * SR)]) for a, b in spans]; m = float(np.median(lv)); e = np.ones(n)
            for (a, b), l in zip(spans, lv):
                dl = l - m; c = float(np.clip(-(dl - np.sign(dl) * 1.5), -4, 4)) if abs(dl) > 1.5 else 0; e[int((a - t0 + .07) * SR):int((b - t0 + .2) * SR)] = db(c)
            line *= np.convolve(np.pad(e, 600, mode="edge"), np.ones(1200) / 1200, "same")[600:600 + n]
        z = np.repeat(line[:, None], 2, 1); z = ff(z * db(-20 - act_db(line)), VCHAIN + ("," + extra if extra else ""))
        z = room(z, under, ir, ref=z[:int((spans[-1][1] - t0 + .2) * SR)])
        if pp is not None: z = pan(z, pp) * mixp + z * (1 - mixp)
        href = V[int(d["start"] * SR):int(d["end"] * SR)]; hm = href.mean(1); tgt, hl, pk = act_db(hm), lufs(href), float(np.abs(href).max()) * db(1.0)
        sp = slice(int(.1 * SR), int((spans[-1][1] - t0 + .1) * SR))
        for _ in range(3): z = z * db(((tgt - act_db(z[sp].mean(1))) + (hl - lufs(z[sp]))) / 2); z = limit(z, pk)
        tail = min(n, int((spans[-1][1] - t0 + .1 + .8) * SR)); z = ramp(z[:tail], .002, .1); put(te, z, t0 - .1)
        rep.append(dict(id=i, take=src, start=round(t0, 2), end=round(spans[-1][1], 2), hindi=[d["start"], d["end"]], room_end=d["room_end"], spans=[[round(a, 2), round(b, 2)] for a, b in spans], te_db=round(act_db(z[sp].mean(1)), 1), hindi_db=round(tgt, 1),
                        te_lufs=round(lufs(z[sp]), 1), hindi_lufs=round(lufs(href), 1)))
        w = words_of(i, src, smap); ro = d["roman"].replace("...", " ").replace("Thank you", "Thank_you").split()
        if len(ro) == len(w):
            for a, b in zip(w, ro): a["roman"] = b.strip(".,!?").replace("_", " ")
        else: log.setdefault("word count", []).append([i, len(ro), [q["te"] for q in w]])
        beats.append(dict(id=i, scene=int(d["scene"]), shot=d["shot"], speaker=d["speaker"], roman=d["roman"], te=d["te"], english=d["gloss"], start=round(t0, 2), end=round(spans[-1][1], 2), phrases=[[round(a, 2), round(b, 2)] for a, b in spans], on_camera=d["camera"], hindi_start=d["start"], hindi_end=d["end"], words=w))
    y = chain(B + keep + te) * G
    sf.write(ME / f"audio/dub-te-{OUT}.wav", y, SR, subtype="PCM_24")
    sf.write(ME / "audio/te-voice.wav", (te * G).astype(np.float32), SR, subtype="FLOAT"); sf.write(ME / "audio/kept-voice.wav", keep.astype(np.float32), SR, subtype="FLOAT")
    json.dump(dict(clock="poora-final.mp4 seconds (129.5 s, 30 fps)", note="start/end/phrases measured on the sound (5 ms). words[].start/end and chars are ElevenLabs' own alignment mapped onto the mix: good to about 0.05 s inside a phrase; trust te-voice.wav where they differ.",
                   kept_hindi_wordless=[dict(what=a, start=b, end=c) for a, b, c in LJ["keep"]], lines=beats), open(ME / "audio/beats.json", "w"), ensure_ascii=False, indent=1)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(ME / f"audio/dub-te-{OUT}.wav"), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = r[r.rfind("Summary"):]; I = float(s.split("I:")[1].split("LUFS")[0]); TP = float(s.split("Peak:")[1].split("dBFS")[0])
    json.dump(dict(lufs=I, true_peak=TP, samples=len(y), seconds=len(y) / SR, log=log, lines=rep), open(ME / f"audio/dub-te-{OUT}.json", "w"), ensure_ascii=False, indent=1)
    print("LUFS", I, "TP", TP, "samples", len(y), N, log)
    for q in rep: print(q["id"], q["take"], f"{q['start']:.2f}-{q['end']:.2f} hi {q['hindi']} room {q['room_end']}", "<-- OVER ROOM" if q["end"] > q["room_end"] else "", "dB", q["te_db"], q["hindi_db"], "lufs", q["te_lufs"], q["hindi_lufs"], q["spans"])
    for b in beats: print(b["id"], [(q.get("roman", q["te"].encode("unicode_escape").decode()[:6]), q["start"], q["end"]) for q in b["words"]])
