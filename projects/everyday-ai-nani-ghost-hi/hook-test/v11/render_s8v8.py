"""v8 (Sourabh on full-v4: the hand on the door lever had wrong physics): new art (B8b-fear, Preact1/2/3: the fist closes
round the lever; ART-MAP "Fix, S8 handle grip") and the lever is PRESSED before peeks 1 and 2 and springs back after
their shuts (media/art/hook11/lever/B8b-lever-1..8.png, one ChatGPT sheet, pasted on the plate at lever/box.json, on
twos). Writes out/s8-v8-picture.mp4 and out/s8-v8-mouths.txt.
v7 (2026-10-29 next session, Sourabh): at the door he whispers "Kaun...? ...Kaun...?" (take kaun-c, S8 audio
media/voice/s8/mix_s8_v5.py, same clock as v3/v4). Lip flap from that take: each voiced run starts closed (the k), opens
on "au", eases down on the n (energy states); no "mm" closures (there is no m). Writes out/s8-v7-picture.mp4 and
out/s8-v7-mouths.txt. Everything else as v6.
v6 (qa-full-v2 #8): on B8 in silence the mouth sheet's closed state (mouths-B8b-fear 0), never B8b-fear's own drawn
open mouth: one mouth style, closed after "...Mummy..." to the cut. Writes out/s8-v6-picture.mp4.
v5: Beta's expression states (ART-MAP 2026-10-29): B8b-fear on B8 when he is silent (the whisper on B8b-fear +
mouths-B8b-fear); after each peek's shut a reaction: Preact1 (a sharp breath, B8's framing), Preact2 (backing away: its own
wider shot), and on peek 3's relief breath Preact3 (relief, B8's framing) before the crack closes. Writes
out/s8-v5-picture.mp4. v4 was: Render scene S8 "Behind him" (1080x1920, 30 fps) on the approved audio clock (media/voice/s8/mix_s8.py; S8 starts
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
import os  # noqa: E402
os.environ["KAUN"] = "kaun-c"
_spec = importlib.util.spec_from_file_location("mix_s8_v5", P / "media/voice/s8/mix_s8_v5.py")  # the clock of v3/v4 (peeks 1, 2 +0.7 s)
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
_B8N = "B8b" if (ART / "B8b-hd.png").exists() else "B8"  # B8b: the arm on the door fixed (face within 1 px of B8)
B8 = {i: grade(load(_B8N, (MB[0], MB[1][i]) if MB else None)) for i in (range(4) if MB else [0])}
def lift(a, boxes, k=3.5):
    """QA s8-v2 #1: under the dark night grade she must read: inside her box (and the far window, its floor patch)
    what is brighter than its local background is lifted (her sari, hair edge, the eye's glint); the dark stays dark"""
    L = a.mean(2)
    bg = gaussian_filter(L, 30)
    gain = np.zeros_like(L)
    for x0, y0, x1, y1, kk in boxes:
        b = np.zeros_like(L)
        b[y0:y1, x0:x1] = 1
        gain = np.maximum(gain, gaussian_filter(b, 20) * kk)
    add = np.clip(L - bg - 2.0, 0, None) * gain
    return np.clip(a + add[..., None] * (a / np.maximum(L, 1.0)[..., None]), 0, 255)


WINDOW = [(1100, 250, 1420, 760, 1.6), (520, 1150, 980, 1450, 1.4), (560, 2120, 900, 2500, 3.0)]  # the far window, its floor patch, the dead diya
HER = {"P8a": [(820, 880, 1030, 1300, 10.0)], "P8b": [(760, 640, 1080, 1520, 9.0)], "P8c": []}
PK = {n: grade(lift(load(n), HER[n] + WINDOW)) for n in ("P8a", "P8b", "P8c")}
# QA s8-v4: peek 3 as bright as peeks 1 and 2 (the corridor's own level, her box left out)
_ref = np.median(PK["P8a"][300:1100, 450:1000])
_cur = np.median(PK["P8c"][300:1100, 450:1000])
PK["P8c"] = np.clip(PK["P8c"] * (_ref / max(_cur, 1.0)), 0, 255)
B8F = grade(load("B8b-fear"))
MBF = [Image.open(ART / f"mouths-B8b-fear-{i}.png").convert("RGBA") for i in range(4)]  # box as mouths-B8 (860, 650, 170)
B8FM = {i: grade(load("B8b-fear", ((860, 650, 170), MBF[i]))) for i in range(4)}  # the whisper on the fear face
PRE = {k: grade(load(k)) for k in ("Preact1", "Preact2", "Preact3")}
# v8: the lever press (frames 1-8 of one sheet) pasted on the plate; B8b-fear (lips closed) and Preact1 share the region
_LB = json.loads((ART / "lever/box.json").read_text())


def _lever(n, k, mouth=None):
    a = load(n, mouth)
    fr = np.asarray(Image.open(ART / f"lever/B8b-lever-{k}.png").convert("RGB")).astype(np.float32)
    a[_LB["y"]:_LB["y"] + _LB["h"], _LB["x"]:_LB["x"] + _LB["w"]] = fr
    return grade(a)


LEV = {"B8": {k: _lever("B8b-fear", k, ((860, 650, 170), MBF[0])) for k in range(1, 9)},
       "P1": {k: _lever("Preact1", k) for k in range(1, 9)}}
PRESS, RELEASE = [2, 2, 3, 3, 4, 4], [4, 4, 5, 5, 6, 6, 7, 7, 8]  # on twos: down in 0.2 s, back up in 0.3 s


def lever_k(t, t_open, t_shut=None):
    """the lever frame at t: pressed in the 6 frames before t_open; springing back in the 9 frames after t_shut"""
    i = int(np.floor((t_open - t) * FPS + 1e-6))
    if 0 <= i < len(PRESS):
        return PRESS[len(PRESS) - 1 - i]
    if t_shut is not None:
        j = int(np.floor((t - t_shut) * FPS + 1e-6))
        if 0 <= j < len(RELEASE):
            return RELEASE[j]
    return None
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
    """v7: the first frame of every voiced run closed (the k of "Kaun"); v6 also closed the "mm" of "Mummy" """
    w = int(M8.SR / FPS)
    e = np.array([np.sqrt((x[i * w:(i + 1) * w] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(len(st))])
    out = st.copy()
    i = 0
    while i < len(st):
        if st[i] > 0:
            j = i
            while j < len(st) and st[j] > 0:
                j += 1
            out[i] = 0  # v7: the k of "Kaun" (no m in the line: no interior closures)
            out[j - 1] = min(out[j - 1], 1)  # the n: half-closed before the lips meet (never wide -> shut in one frame)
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
    u = R5.ease((t - (G(M8.T_WHISPER) - 0.15)) / 0.6) if t >= G(M8.T_WHISPER) - 0.15 else 0.0  # in on his face by the whisper (his face is small)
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


def _n6d():
    """N6d (he sits up, feet down off the bed: an edit of N5g-ext) normalised like S5/S6's plate"""
    im = Image.open(ART / "N6d-hd.png").convert("RGB")
    sc = 2160 / 2057
    im = im.resize((round(im.size[0] * sc), round(im.size[1] * sc)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)[:, 36:].copy()
    a[:5] = a[5]; a[:, -5:] = a[:, -6:-5]; a[-5:] = a[-6]
    return grade(a)


N6D = _n6d()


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
        # QA s8-v4: R8d framed on the leaf's right part, its handle (left, x ~640) out of frame; R8v3 untouched
        return view(R8D, 2.10 + 0.05 * u, 720, 1925)  # the lower leaf and its edge (handle at y 920 to 1290 out)
    if G(M8.T_RELIEF) <= t < G(M8.T_SHUT3) - 0.6:  # v5: his relief, breath out (B8's framing)
        return b8_view(t, B8FM[0])  # QA v4b: Preact3's chin/neck were see-through (art fault): the clean door face
    for t0, t1, n in PEEKS:
        if t0 <= t < t1:
            u = (t - t0) / (t1 - t0)
            w = FULLW * R5.ease((t - t0) / OPEN)
            if n == "P8c":
                w = min(w, FULLW * (1 - R5.ease((t - (t1 - 0.45)) / 0.45)))
            if n != "P8c":
                # the coordinator: the dead diya fully OUT of frame (frame bottom above its smoke at panel y ~2100)
                f = view(crack(PK[n], w), 1.26 + 0.10 * R5.ease(u), 720, 1010)  # a slow push into the corridor
                k_sh = (t - (t1 - 4 / FPS)) / (4 / FPS)  # QA #7: the shut: the leaf's dark edge sweeps in from the
                if k_sh > 0:  # right (hinges on the right) over the last 4 frames
                    xe = W * (1 - R5.ease(min(1.0, k_sh + 0.25)))
                    kk = np.clip((np.arange(W) - xe) / 8.0 + 0.5, 0, 1)[None, :, None]
                    f = f * (1 - kk) + (EDGE * 0.55)[None, None, :] * kk
                return f
            # peek 3: he looks around (the camera drifts left, then right, within P8c), a still beat on his relief,
            # then the black door edge sweeps in from the left across the frame (0.28 s) to the hit
            z = 1.30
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
            f = view(a, z, 720 + dx, 1000)
            return f
    if t < G(M8.T_FEET[1]):  # QA s8-v4: on step 2 he is up: cut to B8 there. QA #4: the two steps: his room (S7's last frame), the camera turning with him to
        u = R5.ease((t - START) / (G(M8.T_FEET[1]) - START))  # the door
        z = 1.12 + 0.05 * u  # S7's door framing (one camera), he gets up: N6d on the two steps
        return view(N6D, z, *R5.at(z, R5.FACE_B, R5.BF_FRAME))
    if t >= G(M8.T_SHUT2):  # v5: after peek 2 he backs away (its own wider shot)
        u = R5.ease((t - G(M8.T_SHUT2)) / (G(M8.T_OPEN3) - G(M8.T_SHUT2)))
        return view(PRE["Preact2"], 1.0 + 0.03 * u, 720, 1027)
    if t >= G(M8.T_SHUT1):  # v5: after peek 1 a sharp breath
        k = lever_k(t, G(M8.T_OPEN2), G(M8.T_SHUT1))  # v8: lever back up after peek 1, pressed before peek 2
        return b8_view(t, LEV["P1"][k] if k else PRE["Preact1"])
    k = lever_k(t, G(M8.T_OPEN1))  # v8: pressed before peek 1
    if k:
        return b8_view(t, LEV["B8"][k])
    t0, st = LIP
    if t < t0 - 0.1 or t >= t0 + len(st) / FPS:  # silent: fear, lips closed (the sheet's state 0)
        return b8_view(t, B8FM[0])
    return b8_view(t, B8FM[mouth_at(t)])


def finish(f, fi):
    rng = np.random.default_rng(9100_000 + fi)
    return np.clip(f + rng.normal(0, 3.4, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    f0, f1 = round(START * FPS), round(END * FPS)
    if args.frames:
        d = OUT / "frames" / "s8v8"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s8-v8-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        ff.stdin.write(finish(frame_at(fi / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    with open(OUT / "s8-v8-mouths.txt", "w") as fh:
        for fi in range(f0, f1):
            t = fi / FPS
            if G(M8.T_WHISPER) <= t < G(M8.T_OPEN1):
                fh.write(f"{fi} {t:.3f} B8 {mouth_at(t)}\n")
    print("wrote", dst, "mouths-B8:", HAS_MB)


if __name__ == "__main__":
    main()
