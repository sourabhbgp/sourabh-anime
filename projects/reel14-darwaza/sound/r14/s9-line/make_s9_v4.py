"""r14 v4 scene 9: Beta 45's line TIRED and distracted, not nice, not rude (his note 2026-12-09 00:05 on v3: "too
nice, too caring; make him tired, like he is just getting the call done"). Each pick is ONE generation used whole: no
pause cut, no join, no pitch shift. v4 pick 1 [flat] tempo 1.00; v4 pick 2 [flat] "kaisi ho." tempo 1.013 (2.34 s
spoken, slot 2.31 s); "v3" = the v3 pick 1 ([calmly], natural, too nice) through the same chain for the A/B.
For each pick (cands_v4.py output, cand-v4/; the v3 pick from cand-v3/): run the r13 voice pass (sound/r13/voices_r13.py, unchanged except: output folder, and the
"s9 beta" new take = the pick, placed so it ends at the old line's end 96.58) -> work/<pick>/stems/voice-s9.wav; then
swap that scene stem into the r13 mix stems (scene + music + voice, all at the r13 master gain), r13 glue + limiter on a
window (2.5 s pre-roll), cut 2 s before the line to 4 s after it. The old line goes through the same window chain.
Clock: r12 seconds (= the r13 sound clock, NEW-TAKES.md); the r13 picture with the flight restored is +4.0667 s.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/s9-line/make_s9_v4.py"""
import json, os, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
import mlx_whisper
from scipy.signal import resample_poly
sys.path.insert(0, "sound/r13")
from r13lib import phrases

SR = 48000; D = Path("sound/r14/s9-line"); R13 = Path("sound/r13")
# take: tempo (one whole generation each, semis 0)
PICKS = {"r14v3-s09a-b": 1.0, "r14v4-s09b-a": 1.0, "r14v4-s09d-a": 1.013}
NAMES = {"r14v3-s09a-b": "v3pick1", "r14v4-s09b-a": "pick1", "r14v4-s09d-a": "pick2"}
CAND = {p: ("cand-v3" if p.startswith("r14v3") else "cand-v4") for p in PICKS}
OLD_END, HER_ON, FLIGHT = 96.58, 96.82, 4.0667
C = {**json.load(open(D / "cands-v3.json")), **json.load(open(D / "cands-v4.json"))}; dg = json.load(open(R13 / "reel-r13.json"))["gain_vs_r12_db"]
def db(g): return 10 ** (g / 20)
def rd(p): return sf.read(p, always_2d=True)[0]

src = Path(R13 / "voices_r13.py").read_text()
src = src.replace('D = Path("sound/r13")', 'D = Path(os.environ["OUT"])').replace("import json, subprocess", "import json, os, subprocess")
old_s9 = re.search(r'    "s9 beta": dict\(file=.*?\),\n(?=    "s9 mummy")', src, re.S).group(0)

def tighten(x, a, b, new):
    mid, cut = (a + b) / 2, (b - a) - new
    p1, p2 = x[:int((mid - cut / 2) * SR)], x[int((mid + cut / 2) * SR):]
    k = int(0.02 * SR); u = np.linspace(0, np.pi / 2, k)
    return np.concatenate([p1[:-k], p1[-k:] * np.cos(u) + p2[:k] * np.sin(u), p2[k:]])

starts, fit = {}, {}
for p, tempo in PICKS.items():
    y = sf.read(D / f"{CAND[p]}/{p}.wav")[0]
    ph = phrases(y, rel=-45, gap=0.05); ln = (ph[-1][1] - ph[0][0]) / tempo; fit[p] = round(ln, 2)
    at = round(OLD_END - ln, 2); starts[p] = at
    assert at >= 94.27 - 1e-6, (p, at)
    new = (f'    "s9 beta": dict(file="{D}/{CAND[p]}/{p}.wav", erase=({min(at, 94.49) - 0.10:.2f}, 96.68),\n'
           f'                    parts=[({at:.2f}, 0.0, 9.0, [])], semis=0.0, tempo={tempo},\n'
           f'                    why="r14 v4: tired and distracted, one whole take, pick {p}"),\n')
    out = D / "work-v4" / p; (out / "stems").mkdir(parents=True, exist_ok=True)
    (out / "voices_s9.py").write_text(src.replace(old_s9, new))
    subprocess.run([sys.executable, str(out / "voices_s9.py")], check=True, env=dict(os.environ, OUT=str(out)),
                   stdout=subprocess.DEVNULL)

scene, music, voice = (rd(R13 / f"stems/{k}.wav") for k in ("scene", "music", "voice"))
s9_old = rd(R13 / "stems/voice-s9.wav")
A0, A1 = 89.5, 103.0                                   # processing window (pre-roll for the glue)
C0 = min(starts.values()) - 2.0; C1 = OLD_END + 4.0   # the clip: 2 s before the earliest start, 4 s after the end
i0, i1 = int(A0 * SR), int(A1 * SR)

def chain(S, name):
    tmp = D / "_w"; tmp.mkdir(exist_ok=True)
    sf.write(tmp / "pre.wav", S[i0:i1], SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "pre.wav"), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % db(-9.0),
                    "-c:a", "pcm_f32le", str(tmp / "glue.wav")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "glue.wav"), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_f32le", str(tmp / "lim.wav")], check=True)
    # round, not int (v1's int()+1 only made up for a float truncation); the chain adds no delay: the old clip
    # matches reel-r13.wav sample for sample (old_window_vs_reel_r13_db in the json)
    y = rd(tmp / "lim.wav"); a, b = round((C0 - A0) * SR), round((C1 - A0) * SR); y = y[a:b]
    k = int(0.15 * SR); f = np.linspace(0, 1, k); y[:k] *= f[:, None]; y[-k:] *= f[::-1][:, None]
    sf.write(D / f"{name}.wav", y.astype(np.float32), SR, subtype="PCM_24")
    for x in tmp.iterdir(): x.unlink()
    tmp.rmdir()
    return y

base = scene + music + voice
old_clip = chain(base, "listen-v4-old")
ref = rd(R13 / "reel-r13.wav")[round(C0 * SR):round(C1 * SR)]
k = int(0.15 * SR); mid = slice(k, len(ref) - k)
check = 20 * np.log10(np.sqrt(np.mean((old_clip[mid] - ref[mid]) ** 2)) / np.sqrt(np.mean(ref[mid] ** 2)))

def whisper(x):
    r = mlx_whisper.transcribe(resample_poly(x, 1, 3).astype(np.float32),   # Whisper arrays are 16 kHz
                               path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                               language="hi", temperature=0.0, condition_on_previous_text=False)
    return r["text"].strip()

res = dict(line="Mummy, office mein hoon, kaisi ho?", replaces="Mummy, two minute hain bas.",
           v1_rejected="Mummy, office mein hoon. Jaldi batao, kaisi ho? (sped 1.12-1.20x: 'like 2x')", v2_rejected="mood switch inside the line: tired part 1, happy 'Kaisi ho' ([tired] ... [warmly])", v3_rejected="natural, but too nice and caring ([calmly]); wants tired, not rude, just getting the call done", slot=[94.27, OLD_END],
           clock="r12 s = r13 sound clock (sound/r13/NEW-TAKES.md); r13 picture with the flight restored = +4.0667 s",
           old=dict(take="r13-s09b2-b", start=94.49, end=OLD_END, len_s=2.09, gap_to_her_s=round(HER_ON - OLD_END, 2),
                    start_flight=round(94.49 + FLIGHT, 3), end_flight=round(OLD_END + FLIGHT, 3)),
           her_line_onset=HER_ON, clip=dict(start=round(C0, 2), end=round(C1, 2)),
           old_window_vs_reel_r13_db=round(float(check), 1), picks={})
res["_old_wh"] = whisper(old_clip.mean(1))
for p, tempo in PICKS.items():
    n = NAMES[p]
    s9 = rd(D / "work-v4" / p / "stems/voice-s9.wav")
    S = base + (s9 - s9_old) * db(dg)
    chain(S, f"listen-v4-{n}")
    jv = json.load(open(D / "work-v4" / p / "voices-r13.json"))["new_takes"]["s9 beta"]
    line = (s9.mean(1) * db(dg))[int((jv["new_speech"][0] - 0.1) * SR):int((jv["new_speech"][1] + 0.25) * SR)]
    sf.write(D / f"v4-{n}-{p}.wav", line.astype(np.float32), SR, subtype="PCM_24")   # the line as it sits in the voice stem (office room)
    ph = phrases(line, rel=-45, gap=0.05)
    res["picks"][n] = dict(take=p, file=f"v4-{n}-{p}.wav", source=f"voice/beats/{p}/09-beta-office.wav",
        start=jv["new_speech"][0], end=jv["new_speech"][1], len_s=round(jv["new_speech"][1] - jv["new_speech"][0], 2),
        moved_earlier_s=round(94.49 - jv["new_speech"][0], 2), gap_to_her_s=round(HER_ON - jv["new_speech"][1], 2),
        start_flight=round(jv["new_speech"][0] + FLIGHT, 3), end_flight=round(jv["new_speech"][1] + FLIGHT, 3),
        tempo=tempo, natural_len_s=C[p]["len_s"], fit_len_s=fit[p], semis=0.0, edits="none (one whole generation)",
        tag=C[p]["tag"], one_tone_gate={k: C[p][k] for k in ("f0_p1", "f0_kaisi", "f0_p2_with_rise", "f0_diff_pct", "f0_diff_with_rise_pct", "db_p1", "db_p2", "db_diff", "gate") + (("f0_ho", "ho_rise_pct") if p.startswith("r14v4") else ())}, f0_hz=jv["f0_new"],
        gain_db=jv["gain_db"], whisper_file="see whisper-v4.json")
    clip = rd(D / f"listen-v4-{n}.wav").mean(1)
    res["picks"][n]["_wh"] = dict(dry_line=whisper(line), in_mix=whisper(clip))
wh = {k: v.pop("_wh") for k, v in res["picks"].items()}; wh["old_in_mix"] = res.pop("_old_wh")
json.dump(wh, open(D / "whisper-v4.json", "w"), ensure_ascii=False, indent=1)
json.dump(res, open(D / "s9-line-v4.json", "w"), indent=1)
print("ok")
