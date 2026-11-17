"""QA of the S1 to S5 reel (qa_join.py with Scene 5 and the S4 > S5 join added; worker join5).

Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/JOIN/qa_join_s1_s5.py [--fps 24|30]
Out: work/qa-s5-<fps>/ (strips, sheets), qa-s5-<fps>.json
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FPS = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 24
SUFFIX = __import__("os").environ.get("JOIN_SUFFIX", "")   # join8: "-qafix"
MP4 = HERE / (f"thoda-waqt-S1-S5{SUFFIX}.mp4" if FPS == 24 else f"thoda-waqt-S1-S5{SUFFIX}-{FPS}fps.mp4")
P = json.load(open(HERE / f"plan-s5-{FPS}{SUFFIX}.json"))
QA = HERE / "work" / f"qa-s5-{FPS}{SUFFIX}"
QA.mkdir(parents=True, exist_ok=True)
SR = 48000
R = P["reel_starts"]
# join centres in reel seconds, the frame index of the first new-scene frame / dissolve centre
J = [dict(name="S1>S2 match cut", t=R["s2"], kind="hard"),
     dict(name="S2>S3 dissolve", t=R["s3"], kind="dissolve 0.7 s"),
     dict(name="S3>S4 dissolve", t=R["s4"] + 0.35, kind="dissolve 0.7 s"),
     dict(name="S4>S5 dissolve", t=R["s5"] + 0.35, kind="dissolve 0.7 s")]
rep = {}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


# ---- probe
pr = json.loads(run(["ffprobe", "-v", "error", "-show_entries",
                     "stream=codec_name,width,height,r_frame_rate,sample_rate,channels,duration,nb_frames",
                     "-of", "json", str(MP4)]).stdout)
rep["probe"] = pr["streams"]

# ---- black, freeze, silence, loudness
o = run(["ffmpeg", "-nostats", "-i", str(MP4), "-vf", "blackdetect=d=0.2:pix_th=0.10,freezedetect=n=0.003:d=1.5",
         "-af", "silencedetect=n=-45dB:d=1.0,ebur128=peak=true", "-f", "null", "-"]).stderr
rep["black"] = [l.split("]")[-1].strip() for l in o.splitlines() if "black_start" in l]
rep["freeze"] = [l.split("]")[-1].strip() for l in o.splitlines() if "freeze_start" in l or "freeze_duration" in l]
rep["silence"] = [l.split("]")[-1].strip() for l in o.splitlines() if "silence_start" in l or "silence_end" in l]
s = o[o.rfind("Summary:"):]
rep["loudness"] = dict(I=float(s.split("I:")[1].split("LUFS")[0]), LRA=float(s.split("LRA:")[1].split("LU")[0]),
                       TP=float(s.split("Peak:")[1].split("dBFS")[0]))
st = [float(l.split("S:")[1].split()[0]) for l in o.splitlines() if " S:" in l and "TARGET" in l]
rep["shortterm_max"] = max(st) if st else None

# ---- flicker and dropout scans (project scripts, every frame)
for sc in ("flicker_scan.py", "dropout_scan.py"):
    r = run([sys.executable, str(ROOT / "scripts" / sc), str(MP4)])
    rep[sc] = (r.stdout + r.stderr).strip().splitlines()[-25:]

# ---- frames: every frame from 6 before to 12 after each join (dissolves: around the whole dissolve), strips
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(MP4), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
W, H = 1080, 1920
want = {}
for j in J:
    c = round(j["t"] * FPS)
    a, b = (c - 6, c + 12) if j["kind"] == "hard" else (c - round(0.35 * FPS) - 6, c + round(0.35 * FPS) + 12)
    j["frames"] = [a, b]
    for n in range(a, b + 1):
        want[n] = j["name"]
diffs, lum, strips = [], [], {j["name"]: [] for j in J}
prev = None
n = 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    im = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    small = im[::8, ::8].astype(np.float32)
    lum.append(float(small.mean()))
    if prev is not None:
        diffs.append(float(np.abs(small - prev).mean()))
    prev = small
    if n in want:
        strips[want[n]].append((n, Image.fromarray(im).resize((216, 384))))
    n += 1
rep["frames_decoded"] = n
d = np.array(diffs)
rep["frame_diff"] = dict(median=float(np.median(d)), p99=float(np.percentile(d, 99)), max=float(d.max()),
                         top=[(int(i + 1), round(float(d[i]), 1), round((i + 1) / FPS, 3))
                              for i in np.argsort(d)[::-1][:12]])
for j in J:
    a, b = j["frames"]
    j["diff_in_window"] = [round(float(x), 2) for x in d[a - 1:b]]
    j["max_step"] = round(float(d[a - 1:b].max()), 2)
    j["median_scene_step"] = round(float(np.median(d[max(0, a - 120):a - 1])), 2)
    ims = strips[j["name"]]
    cols = 8
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 216, rows * 384))
    for i, (fn, im) in enumerate(ims):
        sheet.paste(im, ((i % cols) * 216, (i // cols) * 384))
        ImageDraw.Draw(sheet).text(((i % cols) * 216 + 4, (i // cols) * 384 + 4), f"{fn} {fn / FPS:.3f}",
                                   fill=(255, 255, 0))
    p = QA / f"join-{j['name'].split()[0].replace('>', '-')}.jpg"
    sheet.save(p, quality=85)
    j["sheet"] = str(p.relative_to(HERE))

# ---- sound across each join: 10 ms RMS from 1 s before to 1 s after, largest sample step (clicks)
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(MP4), "-ac", "2", "-ar", str(SR), "-f", "f32le",
                                  "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)
step_all = np.abs(np.diff(x[:, 0]))
p999 = float(np.percentile(step_all, 99.9))
for j in J:
    c = int(j["t"] * SR)
    seg = x[c - SR:c + SR, 0]
    rms = 20 * np.log10(np.sqrt(np.mean(seg[:len(seg) // 480 * 480].reshape(-1, 480) ** 2, 1)) + 1e-9)
    j["rms10ms_db_-1s_to_+1s"] = [round(float(v), 1) for v in rms[::5]]
    w = np.abs(np.diff(x[c - 2400:c + 2400, 0]))
    j["max_sample_step_+-50ms"] = round(float(w.max()), 4)
    j["file_p99.9_step"] = round(p999, 4)
    j["rms_before_after_250ms"] = [round(float(20 * np.log10(np.sqrt(np.mean(x[c - 12000:c, 0] ** 2)) + 1e-9)), 1),
                                   round(float(20 * np.log10(np.sqrt(np.mean(x[c:c + 12000, 0] ** 2)) + 1e-9)), 1)]
rep["joins"] = J

# ---- A/V sync: each scene's span of the reel audio against that scene's own MP4 audio (its picture's sound).
#      Envelope cross-correlation (5 ms hops) over +-200 ms; 0 ms = the scene's sound sits where its picture put it.
def env(sig):
    m = np.abs(sig.mean(1)) if sig.ndim == 2 else np.abs(sig)
    m = m[:len(m) // 240 * 240].reshape(-1, 240).mean(1)
    return np.log(m + 1e-4)


sync = {}
for k in ("s1", "s2", "s3", "s4", "s5"):
    src = ROOT / "projects/thoda-waqt-hi" / P["files"][k]
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-ac", "2", "-ar", str(SR), "-f",
                                      "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)
    a0 = R[k] + (0.5 if k != "s4" else 0.5)
    t_scene = 0.5 if k != "s4" else 0.5
    dur = {"s1": 34.0, "s2": 29.0, "s3": 44.0, "s4": 6.5, "s5": 11.5}[k]
    seg_r = env(x[int(a0 * SR):int((a0 + dur) * SR)])
    seg_s = env(y[int(t_scene * SR):int((t_scene + dur) * SR)])
    nn = min(len(seg_r), len(seg_s))
    seg_r, seg_s = seg_r[:nn] - seg_r[:nn].mean(), seg_s[:nn] - seg_s[:nn].mean()
    best = max(range(-40, 41), key=lambda L: float(np.dot(seg_r[max(0, L):nn + min(0, L)],
                                                          seg_s[max(0, -L):nn - max(0, L)])))
    cc = float(np.corrcoef(seg_r[max(0, best):nn + min(0, best)], seg_s[max(0, -best):nn - max(0, best)])[0, 1])
    sync[k] = dict(lag_ms=best * 5, corr=round(cc, 3))
rep["sync_vs_scene_files"] = sync

# ---- S4 > S5 against the approved join: 24 fps reel frames from 3 s before the dissolve to 1 s after it against
#      anim/S5/S4S5-join-v5.mp4 (S4 frames 62..173 + S5-v5; v5 2026-11-17); 30 fps: the rest of Scene 5 against its own file.
def grab(p, a, n):
    o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"select=between(n\\,{a}\\,{a + n - 1})", "-vsync",
                        "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, H, W, 3)[:, ::4, ::4].astype(np.float32)


r5 = round(R["s5"] * FPS)
if FPS == 24:
    a = grab(MP4, r5 - 72, 96)
    b = grab(HERE.parent / "S5/S4S5-join-v5.mp4", 112 - 72, 96)
    rep["s4s5_vs_join_v5"] = dict(frames=len(a), mean_abs=round(float(np.abs(a - b).mean()), 3),
                                  max_frame=round(float(np.abs(a - b).mean((1, 2, 3)).max()), 3))
nd = len(P["d3"])
a = grab(MP4, r5 + nd, 48)
b = grab(HERE.parent / ("S5/S5-v5.mp4" if FPS == 24 else "S5/S5-v5-30fps.mp4"), nd, 48)
rep["s5_after_dissolve_vs_file"] = dict(frames=len(a), mean_abs=round(float(np.abs(a - b).mean()), 3))


# ---- Scene 5's sound in the reel = S5 v5's (audio/S5/S5-FINAL-music.wav, mix_s5.py v5): the reel's scene-level wav
#      (before the reel gain/limiter) against the S5 file from the end of the 0.2 s handover crossfade; and the final
#      MP4's laugh window (S5 t 11.2 to 12.3) against the S5 v5 and v4 MP4s (level-matched residual).
def wav(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f",
                                         "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)


au = json.load(open(HERE / f"audio-s5-{FPS}.json"))
lvl = wav(HERE / "work" / f"reel-s5-{FPS}-scenelevel.wav")
s5w = wav(HERE.parents[1] / "audio/S5/S5-FINAL-music.wav")
a5 = int(round(R["s4"] * SR)) + int(round(7.25 * SR))     # as join_s1_s5.build_audio at["s5a"]
res = {}
if a5 is not None:
    k0 = int(0.25 * SR)
    n5 = min(len(s5w) - k0, len(lvl) - a5 - k0) - int(0.6 * SR)     # before the reel's 0.55 s end fade
    d = lvl[a5 + k0:a5 + k0 + n5] - s5w[k0:k0 + n5]
    res["scenelevel_vs_S5_FINAL_v5_max_abs"] = float(np.abs(d).max())
    res["scenelevel_vs_S5_FINAL_v5_resid_db"] = round(float(10 * np.log10(np.mean(d ** 2) / np.mean(s5w[k0:k0 + n5] ** 2) + 1e-20)), 1)
t_a, t_b = R["s5"] + 11.2 + 0.35, R["s5"] + 12.3 + 0.35   # reel seconds (Scene 5's file time = its t + 0.35)
seg = x[int(t_a * SR):int(t_b * SR)].mean(1)
for tag, f in (("v5", "S5/S5-v5.mp4" if FPS == 24 else "S5/S5-v5-30fps.mp4"), ("v4", "S5/S5-v4.mp4")):
    y = wav(HERE.parent / f).mean(1)
    best = None
    for L in range(-1440, 1441, 8):                     # +-30 ms (AAC priming; 30 fps: S5 sound 1/60 s off its picture)
        i0 = int((11.2 + 0.35) * SR) + L
        yy = y[i0:i0 + len(seg)]
        if len(yy) < len(seg):
            continue
        g = float(np.dot(seg, yy) / (np.dot(yy, yy) + 1e-12))
        r = float(10 * np.log10(np.mean((seg - g * yy) ** 2) / np.mean(seg ** 2)))
        best = r if best is None or r < best else best
    res[f"laugh_window_vs_{tag}_resid_db"] = round(best, 1)
rep["s5_audio_is_v5"] = res
json.dump(rep, open(HERE / f"qa-s5-{FPS}{SUFFIX}.json", "w"), indent=1)
print(json.dumps({k: v for k, v in rep.items() if k not in ("joins",)}, indent=1)[:6000])
for j in J:
    print(j["name"], "max step", j["max_step"], "scene median", j["median_scene_step"], "click", j["max_sample_step_+-50ms"],
          "p99.9", j["file_p99.9_step"], "rms", j["rms_before_after_250ms"])
