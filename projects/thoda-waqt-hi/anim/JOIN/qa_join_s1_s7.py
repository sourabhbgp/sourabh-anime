"""QA of the FULL film S1 to S7 (qa_join_s1_s5.py with Scene 6+7, the S5 > S6 join and the ending; worker join7).

Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/JOIN/qa_join_s1_s7.py [--fps 24|30]
Out: work/qa-s7-<fps>/ (strips, sheets, last frame), qa-s7-<fps>.json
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
MP4 = HERE / ("thoda-waqt-FULL.mp4" if FPS == 24 else f"thoda-waqt-FULL-{FPS}fps.mp4")
P = json.load(open(HERE / f"plan-s7-{FPS}.json"))
QA = HERE / "work" / f"qa-s7-{FPS}"
QA.mkdir(parents=True, exist_ok=True)
SR = 48000
R = P["reel_starts"]
# join centres in reel seconds, the frame index of the first new-scene frame / dissolve centre
J = [dict(name="S1>S2 match cut", t=R["s2"], kind="hard"),
     dict(name="S2>S3 dissolve", t=R["s3"], kind="dissolve 0.7 s"),
     dict(name="S3>S4 dissolve", t=R["s4"] + 0.35, kind="dissolve 0.7 s"),
     dict(name="S4>S5 dissolve", t=R["s5"] + 0.35, kind="dissolve 0.7 s"),
     dict(name="S5>S6 dissolve", t=R["s6"] + 0.35, kind="dissolve 0.7 s"),
     dict(name="End", t=P["seconds"], kind="end")]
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
    if j["kind"] == "end":
        a, b = P["total_frames"] - 36, P["total_frames"] - 1
    else:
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
    if n == P["total_frames"] - 1:
        Image.fromarray(im).save(QA / "last-frame.png")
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
    c = min(int(j["t"] * SR), len(x) - SR) if j["kind"] != "end" else len(x) - SR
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
for k in ("s1", "s2", "s3", "s4", "s5", "s6"):
    src = ROOT / "projects/thoda-waqt-hi" / P["files"][k]
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-ac", "2", "-ar", str(SR), "-f",
                                      "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)
    a0 = R[k] + (0.5 if k != "s4" else 0.5)
    t_scene = 0.5 if k != "s4" else 0.5
    dur = {"s1": 34.0, "s2": 29.0, "s3": 44.0, "s4": 6.5, "s5": 11.0, "s6": 20.3}[k]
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
#      anim/S5/S4S5-join-v2.mp4 (S4 frames 62..173 + S5-v2); 30 fps: the rest of Scene 5 against its own file.
def grab(p, a, n):
    o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"select=between(n\\,{a}\\,{a + n - 1})", "-vsync",
                        "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, H, W, 3)[:, ::4, ::4].astype(np.float32)


r5 = round(R["s5"] * FPS)
if FPS == 24:
    a = grab(MP4, r5 - 72, 96)
    b = grab(HERE.parent / "S5/S4S5-join-v2.mp4", 112 - 72, 96)
    rep["s4s5_vs_join_v2"] = dict(frames=len(a), mean_abs=round(float(np.abs(a - b).mean()), 3),
                                  max_frame=round(float(np.abs(a - b).mean((1, 2, 3)).max()), 3))
nd = len(P["d3"])
a = grab(MP4, r5 + nd, 48)
b = grab(HERE.parent / ("S5/S5-v2.mp4" if FPS == 24 else "S5/S5-v2-30fps.mp4"), nd, 48)
rep["s5_after_dissolve_vs_file"] = dict(frames=len(a), mean_abs=round(float(np.abs(a - b).mean()), 3))
# S5 > S6: the reel's frames from 2.5 s before Scene 6's file start to 2.5 s after it against the two files laid as
# designed (Scene 5's file to its frame s6_at, then Scene 6+7's file from its frame 0)
r6 = round(R["s6"] * FPS)
s6a = P["s6_at_s5_file_frame"]
k6 = round(2.5 * FPS)
a = grab(MP4, r6 - k6, 2 * k6)
b = np.concatenate([grab(HERE.parent / ("S5/S5-v2.mp4" if FPS == 24 else "S5/S5-v2-30fps.mp4"), s6a - k6, k6),
                    grab(ROOT / "projects/thoda-waqt-hi" / P["files"]["s6"], 0, k6)])
dd = np.abs(a - b).mean((1, 2, 3))
rep["s5s6_vs_files"] = dict(frames=len(a), mean_abs=round(float(dd.mean()), 3), max_frame=round(float(dd.max()), 3))
# the end: the reel's last 3 s against Scene 6+7's file's last 3 s; the sound's last 0.5 s
k = round(3 * FPS)
a = grab(MP4, P["total_frames"] - k, k)
b = grab(ROOT / "projects/thoda-waqt-hi" / P["files"]["s6"], P["frames_in_files"]["s6"] - k, k)
rep["end_vs_s6_file"] = dict(frames=len(a), mean_abs=round(float(np.abs(a - b).mean()), 3),
                             last_frame_luma=round(float(a[-1].mean()), 1))
e = x[-SR // 2:, 0]
rep["end_audio_rms_db_per_50ms"] = [round(float(20 * np.log10(np.sqrt(np.mean(e[i:i + 2400] ** 2)) + 1e-9)), 1)
                                    for i in range(0, len(e), 2400)]
rep["audio_seconds"] = round(len(x) / SR, 4)
json.dump(rep, open(HERE / f"qa-s7-{FPS}.json", "w"), indent=1)
print(json.dumps({k: v for k, v in rep.items() if k not in ("joins",)}, indent=1)[:6000])
for j in J:
    print(j["name"], "max step", j["max_step"], "scene median", j["median_scene_step"], "click", j["max_sample_step_+-50ms"],
          "p99.9", j["file_p99.9_step"], "rms", j["rms_before_after_250ms"])
