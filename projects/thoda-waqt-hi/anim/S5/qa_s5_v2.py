"""Scene 5 v2 QA helper (v1 qa_s5.py plus: every mouth/laugh/hand frame cropped from the OUTPUT at its own screen
position, labelled with the chart state; the S4 title frames). Scene 5 QA helper (reel-qa scripted checks + frame sheets). Run: .venv-parler/bin/python anim/S5/qa_s5.py <mp4>
Writes work/qa-<name>/: contact sheets at 2 fps, a strip per join (6 frames before to 12 after), face crops at 2x
(every frame of the talking / laughing / blink windows), and scripted.txt (ffprobe, black, freeze, flicker, dropout,
loudness, silence)."""
import json, subprocess, sys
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
o = run(["ffmpeg", "-i", str(mp4), "-vf", "blackdetect=d=0.2:pix_th=0.10,freezedetect=n=0.003:d=1.0", "-an", "-f", "null", "-"]).stderr
rep.append("black/freeze: " + " | ".join(l.split("] ")[-1] for l in o.splitlines() if "black_" in l or "freeze_" in l) or "none")
rep.append("flicker: " + run([sys.executable, str(ROOT / "scripts/flicker_scan.py"), str(mp4)]).stdout.strip())
rep.append("dropout: " + run([sys.executable, str(ROOT / "scripts/dropout_scan.py"), str(mp4)]).stdout.strip())
o = run(["ffmpeg", "-i", str(mp4), "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"]).stderr
rep.append("loudness: " + o.split("Integrated loudness:")[1].split("LRA")[0].replace("\n", " ").strip() + " | true peak "
           + o.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0].strip() + " dBFS")
o = run(["ffmpeg", "-i", str(mp4), "-af", "silencedetect=n=-45dB:d=1.0", "-vn", "-f", "null", "-"]).stderr
rep.append("silence >1 s under -45 dB: " + (" | ".join(l.split("] ")[-1] for l in o.splitlines() if "silence_" in l) or "none"))
(OUT / "scripted.txt").write_text("\n".join(rep) + "\n")
print("\n".join(rep))

fps = eval(json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                                      "stream=r_frame_rate", "-of", "json", str(mp4)], capture_output=True, text=True).stdout)
           ["streams"][0]["r_frame_rate"])
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True).stdout
n = len(raw) // (W * H * 3)
F = np.frombuffer(raw, np.uint8)[: n * W * H * 3].reshape(n, H, W, 3)
t_of = lambda i: T0 + i / fps
i_of = lambda t: int(round((t - T0) * fps))

# contact sheets at 2 fps
idx = list(range(0, n, int(round(fps / 2))))
for s in range(0, len(idx), 18):
    tiles = []
    for i in idx[s:s + 18]:
        im = Image.fromarray(F[i]).resize((270, 480))
        ImageDraw.Draw(im).text((6, 6), f"{t_of(i):.2f}", fill=(255, 255, 0))
        tiles.append(im)
    sh = Image.new("RGB", (270 * 6, 480 * 3))
    for k, im in enumerate(tiles):
        sh.paste(im, ((k % 6) * 270, (k // 6) * 480))
    sh.save(OUT / f"contact-{s // 18}.jpg", quality=85)


def strip(name, i0, i1, crop=None, scale=0.25, cols=9):
    tiles = []
    for i in range(max(0, i0), min(n, i1)):
        im = Image.fromarray(F[i])
        if crop:
            im = im.crop(crop)
            im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        else:
            im = im.resize((int(W * scale), int(H * scale)))
        ImageDraw.Draw(im).text((4, 4), f"{i} {t_of(i):.3f}", fill=(255, 255, 0))
        tiles.append(im)
    w, h = tiles[0].size
    rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (w * cols, h * rows))
    for k, im in enumerate(tiles):
        sh.paste(im, ((k % cols) * w, (k // cols) * h))
    sh.save(OUT / f"{name}.jpg", quality=88)


import importlib.util
_spec = importlib.util.spec_from_file_location("b5", str(HERE / "build_s5_v2.py"))
_argv = sys.argv[:]; sys.argv = [sys.argv[0]]
B = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(B)
sys.argv = _argv
CH = json.loads((HERE / "work" / "charts-v2.json").read_text())
SHOT = {"S5-01": 0, "S5-02": 1, "S5-04": 3}


def scr_box(face, t, pad=10):
    """screen px box of a face/hand patch at time t (through the shot's camera)."""
    pl, x, y, s = B.F2BOX[face]
    sh = B.SHOTS[SHOT[pl]]
    _, ox, oy, bw, bh = B.base_plate(pl)
    bx, by, bwp, bhp = B.box_at(sh, t)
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
        st = CH[face].get(str(B.f24(t)), "plate")
        ImageDraw.Draw(im).text((4, 4), f"{i} {t:.3f} {st}", fill=(255, 255, 0))
        tiles.append(im)
    w = max(im.width for im in tiles); h = max(im.height for im in tiles)
    rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (w * cols, h * rows))
    for k, im in enumerate(tiles):
        sh.paste(im, ((k % cols) * w, (k // cols) * h))
    sh.save(OUT / f"{name}.jpg", quality=90)


face_strip("mouth-him02", "him02", 2.2, 4.75, scale=1.4, cols=8)
face_strip("mouth-a02", "a02", 4.8, 5.75, scale=1.4, cols=8)
face_strip("laugh-him04", "him04", 9.86, 12.35, scale=0.9, cols=10)
face_strip("laugh-a04", "a04", 9.86, 12.35, scale=0.9, cols=10)
face_strip("laugh-b04", "b04", 9.86, 12.35, scale=0.9, cols=10)
face_strip("hands-unc01", "unc01", 0.6, 2.55, scale=1.6, cols=10)
face_strip("hands-unc02", "unc02", 2.25, 3.9, scale=1.0, cols=10)
face_strip("hands-unc04", "unc04", 10.5, 12.35, scale=0.7, cols=10)
strip("title-in", 0, i_of(0.36), scale=0.25, cols=9)
for c in (0.0, 2.4, 5.6, 10.0):
    strip(f"join-{c:05.2f}", i_of(c) - 6 - int(0.13 * fps), i_of(c) + 12 + int(0.13 * fps), scale=0.2, cols=10)
# faces at 2x of the frame (crops on screen px)
strip("blink-703", i_of(6.80), i_of(7.25), crop=(330, 620, 830, 1120), scale=0.9, cols=6)
strip("laugh-04", i_of(9.9), i_of(12.3), crop=(60, 820, 1040, 1300), scale=0.45, cols=8)
print("frames", n, "->", OUT)
