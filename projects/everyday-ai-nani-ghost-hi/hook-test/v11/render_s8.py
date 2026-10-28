"""Render scene S8 "Behind him" (1080x1920, 30 fps) on the approved audio clock (media/voice/s8/mix_s8.py; S8 starts
at 94.80 global, after S7), appended to out/s7-v2's picture -> out/s8-v1.mp4 with out/upto-s8-audio-v1.wav as is.
  B8    him at his door: a slow push onto his face; "Mummy...? ...Mummy..." with mouths-B8 (when exported)
  P8a   peek 1 (on the latch): the crack opens over the creak (the door edges sliding apart), the corridor, her far;
        a slow push into it; shut softly: back on B8
  P8b   peek 2: she is closer (the far bangle clink); shut fast: back on B8
  P8c   peek 3: the corridor empty; the crack closes slowly as the door is shut; back on B8
  R8    on the hit: she is beside him (the first hook's face): a sharp 5 px jolt, then hold
  black from T_BLACK
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s8.py [--frames 96.5,99.0]
"""
import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

H = Path(__file__).resolve().parent
P = H.parents[1]
sys.path.insert(0, str(H))
sys.path.insert(0, str(P / "media/voice/s5"))
sys.path.insert(0, str(P / "media/voice/s8"))
_spec = importlib.util.spec_from_file_location("mix_s8_v2", P / "media/voice/s8/mix_s8_v2.py")  # the approved v2
M8 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M8)
import render_s5v6 as R5  # noqa: E402  (lip-flap states, ease)

ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
G = lambda x: M8.G0 + x  # noqa: E731
START, END = M8.G0, G(M8.LEN)
OPEN = 0.35  # the crack opens over the creak
PEEKS = [(G(M8.T_OPEN1), G(M8.T_SHUT1), "P8a"), (G(M8.T_OPEN2), G(M8.T_SHUT2), "P8b"),
         (G(M8.T_OPEN3), G(M8.T_SHUT3), "P8c")]  # v2: peek 3 to the hit: the look-around, the relief, the door closing


def load(n, mouth=None):
    im = Image.open(ART / f"{n}-hd.png").convert("RGB")
    if mouth is not None:
        (x, y, s), m = mouth
        m = m if m.size == (s, s) else m.resize((s, s), Image.LANCZOS)
        im.paste(m, (x, y), m)
    a = np.asarray(im).astype(np.float32).copy()
    E = 5
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    return a


def grade(a):
    return np.clip(a * 1.08 + 2.0, 0, 255)


HAS_MB = (ART / "mouths-B8-0.png").exists()
MB = None
if HAS_MB:
    MB = (tuple(json.loads((ART / "mouths/B8/box.json").read_text())["box"]),
          [Image.open(ART / f"mouths-B8-{i}.png").convert("RGBA") for i in range(4)])
B8 = {i: grade(load("B8", (MB[0], MB[1][i]) if MB else None)) for i in (range(4) if MB else [0])}
PK = {n: grade(load(n)) for n in ("P8a", "P8b", "P8c")}
R8 = grade(load("R8v3"))  # v2 (Sourabh): she steps out from behind the door's edge on his side, one milky eye
R8D = grade(load("R8d"))  # the door closing from his POV

# the crack: the corridor between the two dark door edges (P8 panels); closed = the edges' own dark
_a = PK["P8a"]
_cols = _a.mean((0, 2))
EDGE = np.median(_a[:, :200].reshape(-1, 3), 0)  # the near door edge's colour
CX = 720.0  # the crack's centre (drawing px)
FULLW = 900.0
yy, xx = np.mgrid[0:2559, 0:1440].astype(np.float32)


def crack(a, w):
    """the panel seen through a crack of width w (px) about CX: outside it the dark door edges"""
    if w >= FULLW:
        return a
    m = np.clip((w / 2 - np.abs(xx - CX)) / 6.0 + 0.5, 0, 1)[..., None]
    shade = EDGE * (0.85 + 0.15 * np.clip(np.abs(xx - CX) / 700.0, 0, 1))[..., None]
    return a[:2559] * m + shade * (1 - m)


def _m_closes(x, st):
    """QA s8-v1 #6: the lips close on each m of "Mum-my": the first frame of every voiced run, and the quietest
    interior frame of each run (the "mm" between "Mu" and "my") with its neighbour"""
    w = int(M8.SR / FPS)
    e = np.array([np.sqrt((x[i * w:(i + 1) * w] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(len(st))])
    out = st.copy()
    i = 0
    while i < len(st):
        if st[i] > 0:
            j = i
            while j < len(st) and st[j] > 0:
                j += 1
            out[i] = 0
            if j - i >= 6:
                k = i + 2 + int(np.argmin(e[i + 2:j - 2]))
                out[k:k + 2] = 0
            i = j
        else:
            i += 1
    return out


_WX = M8.dec(*M8.WHISPER)
LIP = (G(M8.T_WHISPER), _m_closes(_WX, R5.states(_WX)))


def mouth_at(t):
    t0, st = LIP
    i = int(np.floor((t - t0) * FPS + 1e-6))
    return int(min(st[i], 2)) if 0 <= i < len(st) else 0


def view(a, z, cx, cy):
    im = Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8))
    sc = (H_ / im.size[1]) * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    k = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (k, 0, cx - hw, 0, k, cy - hh), resample=Image.BICUBIC)).astype(np.float32)


FACE_B8 = (945.0, 735.0)  # his face in B8 (the mouth box centre, drawing px)


def b8_view(t, a):
    """a slow push onto his face over the whisper, then it holds at the door, creeping"""
    u = R5.ease((t - (G(M8.T_WHISPER) - 0.15)) / 0.6)  # in on his face by the whisper (his face is small)
    z = 1.0 + 1.35 * u + 0.05 * max(0.0, (t - G(M8.T_OPEN1)) / (G(M8.T_HIT) - G(M8.T_OPEN1)))
    sc = (H_ / a.shape[0]) * z
    fx, fy = 540.0, 860.0
    cx = 720 + (FACE_B8[0] - (fx - W / 2) / sc - 720) * u
    cy = 1027 + (FACE_B8[1] - (fy - H_ / 2) / sc - 1027) * u
    return view(a, z, cx, cy)


def _s7_last():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-sseof", "-0.034", "-i", str(OUT / "s67-v3-picture.mp4"),
                          "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw[:W * H_ * 3], np.uint8).reshape(H_, W, 3).astype(np.float32)


S7_LAST = _s7_last()  # (the frame itself, 1080 x 1920: the camera moves on it within its own pixels)


def frame_at(t, fi):
    if t >= G(M8.T_BLACK):
        return np.full((H_, W, 3), 3.0, np.float32)
    HIT0 = np.floor(G(M8.T_HIT) * FPS) / FPS  # QA #5: R8v3 on the frame that holds the hit's onset
    if t >= HIT0:  # she is beside him: a sharp jolt, then hold
        n = round((t - HIT0) * FPS)
        j = [(5, -3), (-3, 2), (1.5, -1), (-0.5, 0.5)][n] if n < 4 else (0, 0)
        z = 1.0 + 0.06 * R5.ease((t - G(M8.T_HIT)) / 0.25) + 0.01 * (t - G(M8.T_HIT))  # a fast tiny push-in, then hold
        return view(R8, z, R8.shape[1] / 2 - j[0], R8.shape[0] / 2 - j[1])
    if G(M8.T_SHUT3) <= t < np.floor(G(M8.T_HIT) * FPS) / FPS:  # R8d: the door sweeping almost shut (a fast eased pan with it)
        u = R5.ease((t - G(M8.T_SHUT3)) / (G(M8.T_HIT) - G(M8.T_SHUT3)))
        return view(R8D, 1.0 + 0.04 * u, 720 + 60 * u, 1280)
    for t0, t1, n in PEEKS:
        if t0 <= t < t1:
            u = (t - t0) / (t1 - t0)
            w = FULLW * R5.ease((t - t0) / OPEN)
            if n == "P8c":
                w = min(w, FULLW * (1 - R5.ease((t - (t1 - 0.45)) / 0.45)))
            if n != "P8c":
                f = view(crack(PK[n], w), 1.0 + 0.10 * R5.ease(u), 720, 1280)  # a slow push into the corridor
                k_sh = (t - (t1 - 4 / FPS)) / (4 / FPS)  # QA #7: the shut: the leaf's dark edge sweeps in from the
                if k_sh > 0:  # right (hinges on the right) over the last 4 frames
                    xe = W * (1 - R5.ease(min(1.0, k_sh + 0.25)))
                    kk = np.clip((np.arange(W) - xe) / 8.0 + 0.5, 0, 1)[None, :, None]
                    f = f * (1 - kk) + (EDGE * 0.55)[None, None, :] * kk
                return f
            # peek 3: he looks around (the camera drifts left, then right, within P8c), a still beat on his relief,
            # then the black door edge sweeps in from the left across the frame (0.28 s) to the hit
            z = 1.18
            look = t - G(M8.T_EMPTY)
            if look < 0:
                dx = 0.0
            elif look < 0.75:
                dx = -160 * R5.ease(look / 0.75)
            elif look < 1.5:
                dx = -160 + 320 * R5.ease((look - 0.75) / 0.75)
            else:
                dx = 160 - 160 * R5.ease((look - 1.5) / 0.6)
            a = crack(PK[n], w)
            f = view(a, z, 720 + dx, 1280)
            return f
    if t < G(M8.T_WHISPER) - 0.15:  # QA #4: the two steps: his room (S7's last frame), the camera turning with him to
        u = R5.ease((t - START) / (G(M8.T_WHISPER) - 0.15 - START))  # the door
        return view(S7_LAST, 1.0 + 0.10 * u, 540 - 40 * u, 960 - 60 * u)
    a = B8[mouth_at(t)] if HAS_MB else B8[0]
    return b8_view(t, a)


def finish(f, fi):
    rng = np.random.default_rng(9100_000 + fi)
    return np.clip(f + rng.normal(0, 3.4, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    f0, f1 = round(START * FPS), round(END * FPS)
    if args.frames:
        d = OUT / "frames" / "s8"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s8-v2-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        ff.stdin.write(finish(frame_at(fi / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    with open(OUT / "s8-v2-mouths.txt", "w") as fh:
        for fi in range(f0, f1):
            t = fi / FPS
            if G(M8.T_WHISPER) <= t < G(M8.T_OPEN1):
                fh.write(f"{fi} {t:.3f} B8 {mouth_at(t)}\n")
    print("wrote", dst, "mouths-B8:", HAS_MB)


if __name__ == "__main__":
    main()
