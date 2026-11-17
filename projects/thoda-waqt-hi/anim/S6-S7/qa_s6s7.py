"""Scenes 6+7 v1 QA helper (reel-qa scripted checks + frame sheets; Scene 5 v2's qa_s5_v2.py adapted).
Run: .venv-parler/bin/python anim/S6-S7/qa_s6s7.py <mp4>
Writes work/qa-<name>/: contact sheets at 2 fps, a strip per join and per inner change (6 frames before to 12 after),
every frame of each talking / laughing / blink window cropped from the OUTPUT at its own screen position (labelled with
the chart state), and scripted.txt (ffprobe, black, freeze, flicker, dropout, loudness, silence)."""
import importlib.util, json, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
mp4 = Path(sys.argv[1]).resolve()
OUT = HERE / "work" / f"qa-{mp4.stem}"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
T0 = -0.35


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


rep = []
p = run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,sample_rate,channels,nb_frames",
         "-show_entries", "format=duration", "-of", "json", str(mp4)])
rep.append("ffprobe: " + json.dumps(json.loads(p.stdout)))
o = run(["ffmpeg", "-i", str(mp4), "-vf", "blackdetect=d=0.2:pix_th=0.10,freezedetect=n=0.003:d=1.5", "-an", "-f", "null", "-"]).stderr
rep.append("black/freeze: " + (" | ".join(l.split("] ")[-1] for l in o.splitlines() if "black_" in l or "freeze_" in l) or "none"))
rep.append("flicker: " + run([sys.executable, str(ROOT / "scripts/flicker_scan.py"), str(mp4)]).stdout.strip())
rep.append("dropout: " + run([sys.executable, str(ROOT / "scripts/dropout_scan.py"), str(mp4)]).stdout.strip())
o = run(["ffmpeg", "-i", str(mp4), "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"]).stderr
rep.append("loudness: " + o.split("Integrated loudness:")[1].split("LRA")[0].replace("\n", " ").strip() + " | true peak "
           + o.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0].strip() + " dBFS")
o = run(["ffmpeg", "-i", str(mp4), "-af", "silencedetect=n=-45dB:d=1.0", "-vn", "-f", "null", "-"]).stderr
rep.append("silence >1 s under -45 dB: " + (" | ".join(l.split("] ")[-1] for l in o.splitlines() if "silence_" in l) or "none"))
(OUT / "scripted.txt").write_text("\n".join(rep) + "\n")
print("\n".join(rep))

fps = eval(json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate",
                           "-of", "json", str(mp4)]).stdout)["streams"][0]["r_frame_rate"])
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True).stdout
n = len(raw) // (W * H * 3)
F = np.frombuffer(raw, np.uint8)[: n * W * H * 3].reshape(n, H, W, 3)
t_of = lambda i: T0 + i / fps
i_of = lambda t: int(round((t - T0) * fps))

idx = list(range(0, n, int(round(fps / 2))))
for s in range(0, len(idx), 18):
    sh = Image.new("RGB", (270 * 6, 480 * 3))
    for k, i in enumerate(idx[s:s + 18]):
        im = Image.fromarray(F[i]).resize((270, 480))
        ImageDraw.Draw(im).text((6, 6), f"{t_of(i):.2f}", fill=(255, 255, 0))
        sh.paste(im, ((k % 6) * 270, (k // 6) * 480))
    sh.save(OUT / f"contact-{s // 18}.jpg", quality=85)


def strip(name, i0, i1, crop=None, scale=0.25, cols=9):
    tiles = []
    for i in range(max(0, i0), min(n, i1)):
        im = Image.fromarray(F[i])
        im = im.crop(crop) if crop else im
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        ImageDraw.Draw(im).text((4, 4), f"{i} {t_of(i):.3f}", fill=(255, 255, 0))
        tiles.append(im)
    w, h = tiles[0].size
    sh = Image.new("RGB", (w * cols, h * ((len(tiles) + cols - 1) // cols)))
    for k, im in enumerate(tiles):
        sh.paste(im, ((k % cols) * w, (k // cols) * h))
    sh.save(OUT / f"{name}.jpg", quality=88)


_spec = importlib.util.spec_from_file_location("b67", str(HERE / "build_s6s7.py"))
_argv = sys.argv[:]
sys.argv = [sys.argv[0]]
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)
sys.argv = _argv
CH = json.loads((HERE / "work" / f"charts-{"v2" if "v2" in mp4.stem else "v1"}.json").read_text())["charts"]
SHOT = {"S6-03": 3, "S6-04a": 4, "S6-04b": 4, "S6-04c": 4, "S7-01a": 5, "S7-01b": 5, "S7-02a": 6, "S7-02b": 6,
        "S7-03a": 7}


def scr_box(face, t, pad=10):
    pl, x, y, s = B.FBOX[face]
    sh = B.SHOTS[SHOT[pl] - 1]
    ox, oy, bw, bh = B._inner(B.PW, B.PH)
    sc, cx, cy = sh["cam"](t)
    bx, by, bwp, bhp = B.at_box(cx, cy, sc)
    X0, Y0, cw, chh = ox + bw * bx / 100, oy + bh * by / 100, bw * bwp / 100, bh * bhp / 100
    f = lambda px, py: ((px - X0) / cw * W, (py - Y0) / chh * H)
    a, b = f(x, y)
    c, d = f(x + s, y + s)
    return (int(max(0, a - pad)), int(max(0, b - pad)), int(min(W, c + pad)), int(min(H, d + pad)))


def face_strip(name, face, t0, t1, scale=1.0, cols=8):
    tiles = []
    for i in range(max(0, i_of(t0)), min(n, i_of(t1))):
        t = t_of(i)
        im = Image.fromarray(F[i]).crop(scr_box(face, t))
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        st = CH.get(face, {}).get(str(B.f24(t)), "lids" if face.startswith("him64") else "plate")
        ImageDraw.Draw(im).text((4, 4), f"{i} {t:.3f} {st}", fill=(255, 255, 0))
        tiles.append(im)
    w = max(im.width for im in tiles)
    h = max(im.height for im in tiles)
    sh = Image.new("RGB", (w * cols, h * ((len(tiles) + cols - 1) // cols)))
    for k, im in enumerate(tiles):
        sh.paste(im, ((k % cols) * w, (k // cols) * h))
    sh.save(OUT / f"{name}.jpg", quality=90)


face_strip("mouth-him63", "him63", 4.15, 6.45, scale=0.9, cols=10)
face_strip("mouth-him71a", "him71a", 9.25, 10.38, scale=1.6, cols=10)
face_strip("mouth-mum71b", "mum71b", 10.6, 12.2, scale=1.6, cols=10)
face_strip("laugh-him71b", "him71b", 12.1, 12.7, scale=1.6, cols=10)
face_strip("laugh-him72a", "him72a", 12.5, 13.65, scale=0.7, cols=10)
face_strip("laugh-mum72a", "mum72a", 12.5, 13.65, scale=0.7, cols=10)
face_strip("laugh-him72b", "him72b", 13.55, 14.5, scale=0.7, cols=10)
face_strip("laugh-mum72b", "mum72b", 13.55, 14.5, scale=0.7, cols=10)
face_strip("laugh-two73a", "two73a", 14.3, 15.6, scale=1.0, cols=10)
face_strip("blink-7.3", "him64a", 7.15, 7.42, scale=0.8, cols=8)
face_strip("blink-turn", "him64b", 8.25, 8.4, scale=0.8, cols=8)
face_strip("blink-turn-c", "him64c", 8.4, 8.55, scale=0.8, cols=8)
cl = B.CLK
marks = [0.0] + list(cl["cuts"].values()) + [cl["swaps"]["s601_a_b"], cl["swaps"]["s604_smile_blink"],
                                               cl["swaps"]["s604_turn"], cl["swaps"]["s701_reach"],
                                               cl["swaps"]["s702_pulse"], 16.2]
for c in marks:
    strip(f"join-{c:05.2f}", i_of(c) - 6 - int(0.13 * fps), i_of(c) + 12 + int(0.13 * fps), scale=0.2, cols=10)
strip("end", n - 12, n, scale=0.3, cols=6)
print("frames", n, "->", OUT)
