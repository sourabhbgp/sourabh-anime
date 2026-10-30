"""Render scene S5 v2 "The shadow" (Sourabh: no suspense in v1) on the approved audio clock (media/voice/s5/mix_s5_v5.py,
same clock in v6; S5 starts at 46.02 global), after out/s4-v2.mp4; mux out/s5-v2.mp4. QA s5 v1 lessons carried:
the light-off is never a colour mask over him; the door opens GRADUALLY over the creak; the door states are one
registered camera (N5h/N5i/N5j register on N5g at 0 px) and only their DOOR/STRIP region is composited onto N5g, so
Beta stays N5g's frozen, dark figure (the coordinator: those panels still carry the old lit-phone Beta); Mummy's lip
flap is read at a push of about 1.3; Beta reacts (N5g frozen, eyes open; N5k2 relief).
  N5g      the dark room, him frozen under the blanket as the steps come (a slow push)
  N5h      the diya's flickering glow growing under the door as she nears, the feet sliding into it (steps 5 and 6)
  hold     the silence after the music's hard cut
  creak    the door opens gradually (N5i's door region revealed by an edge that travels with the leaf, eased)
  N5i      the ambiguous diya-lit face in the gap (the face colder and darker outside the flame), the flame flutter
  N5j      she leans in (the gap widens the same way), the push to about 1.3 on her, her lip flap (mouths-N5j)
  N5k2     his relief and "Haan, Mummy" (mouths-N5k2 when drawn)
  close    back on N5g: the door closes over 5 frames ending on the thud; her glow under the door leaves with her steps
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s5v2.py [--frames 52.0,57.3]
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
sys.path.insert(0, str(P / "media/voice/s5"))  # mix_s5_v5 imports its siblings
_spec = importlib.util.spec_from_file_location("mix_s5_v5", P / "media/voice/s5/mix_s5_v5.py")
M5 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M5)

ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
T0 = 46.02
L = dict(steps=M5.STEP_T, cut=M5.MUSIC_CUT, creak=M5.T_CREAK, creak_end=M5.T_CREAK + (M5.CREAK[1] - M5.CREAK[0]),
         mu=M5.T_MU, be=M5.T_BE, close=M5.T_CLOSE + 0.30, away=M5.AWAY_T, end=M5.LEN)
G = lambda x: T0 + x  # noqa: E731
START, END = 46.00, G(L["end"])
LEAN = (G(L["mu"]) - 0.45, G(L["mu"]) - 0.10)  # she leans in: the gap widens N5i -> N5j
K_CUT = G(L["be"]) - 0.05                        # N5k2 on his breath
BACK = G(L["close"]) - 6 / FPS                   # back on the door, which closes over 5 frames to the thud

MOUTH = {}
for n in ("N5j", "N5k2"):
    if (ART / f"mouths-{n}-0.png").exists() and (ART / f"mouths/{n}/box.json").exists():
        MOUTH[n] = (tuple(json.loads((ART / f"mouths/{n}/box.json").read_text())["box"]),
                    [Image.open(ART / f"mouths-{n}-{i}.png").convert("RGBA") for i in range(4)])


def norm(im):
    w, h = im.size
    nw = round(w * 2160 / h)
    im = im.resize((nw, 2160), Image.LANCZOS)
    if nw > 1440:
        l = (nw - 1440) // 2
        im = im.crop((l, 0, l + 1440, 2160))
    return np.asarray(im).astype(np.float32)


def raw(n, state=None):
    im = Image.open(ART / f"{n}-hd.png").convert("RGB")
    if state is not None and n in MOUTH:
        (x, y, s), ms = MOUTH[n]
        m = ms[state] if ms[state].size == (s, s) else ms[state].resize((s, s), Image.LANCZOS)
        im.paste(m, (x, y), m)
    return norm(im)


SC = 2160 / 2057
DOOR_BOX = [int(v * SC) for v in (560, 380, 1110, 1590)]  # the door, its frame and the floor strip (raw px -> norm)
DX = int(36 * SC)  # the normalised 2057-tall panels are cropped 36 px each side


def region(n, base):
    """n's door/strip region where it differs from N5g, feathered; nothing outside the box (never his figure)"""
    d = gaussian_filter(np.abs(n - base).max(2), 2)
    m = np.clip((d - 8.0) / 12.0, 0, 1)
    x0, y0, x1, y1 = DOOR_BOX
    x0, x1 = x0 - DX, x1 - DX
    box = np.zeros_like(m)
    box[y0:y1, x0:x1] = 1
    m = gaussian_filter(m * gaussian_filter(box, 10), 4)
    return np.clip(m * 1.4, 0, 1)[..., None]


def grade(a):
    return np.clip(a * 1.08 + 2.0, 0, 255)


A = {n: raw(n) for n in ("N5g", "N5h", "N5i", "N5j")}
BASE = A["N5g"]
M_H, M_I, M_J = region(A["N5h"], BASE), region(A["N5i"], BASE), region(A["N5j"], BASE)
yy, xx = np.mgrid[0:2160, 0:1440].astype(np.float32)
# N5i's face colder and darker outside the diya's own warm glow (the frightening beat)
_Li = gaussian_filter(A["N5i"].mean(2) * M_I[..., 0], 3)
FL_I = np.unravel_index(int(np.argmax(_Li)), _Li.shape)  # the flame (y, x)
_near = np.exp(-(((xx - FL_I[1]) / 45.0) ** 2 + ((yy - FL_I[0]) / 60.0) ** 2))[..., None]
N5I = A["N5i"] * (_near + (1 - _near) * np.array([0.45, 0.52, 0.66], np.float32))  # only the flame keeps its warmth
# the door's gap edge in each state (the leaf's edge, x in norm px): measured from where the regions start
GAP_X0 = 775.0  # the latch side of the frame (the shut door's gap starts here; norm px, measured on row 1000)
GAP_XI = 830.0  # N5i's leaf edge (a hand's width)
GAP_XJ = 905.0  # N5j's leaf edge (wider, she leans in)


def wipe(a_from, m_from, a_to, m_to, x_from, x_to, u):
    """the door moving between two states: the gap (left of the leaf edge) shows the target state; right of the edge,
    the leaf of the state it is leaving slides with the edge (a translation of that region, no double leaf); the last
    3 frames' worth (u > 0.85) settle on the target leaf"""
    xe = x_from + (x_to - x_from) * u
    shift = int(round(xe - x_from))
    lf = BASE * (1 - m_from) + a_from * m_from
    lt = BASE * (1 - m_to) + a_to * m_to
    mm = np.maximum(m_from, m_to)
    slid = np.roll(lf, shift, axis=1)
    k_gap = np.clip((xe - xx) / 6.0 + 0.5, 0, 1)[..., None]
    right = slid * (1 - np.clip((u - 0.85) / 0.15, 0, 1)) + lt * np.clip((u - 0.85) / 0.15, 0, 1)
    door = lt * k_gap + right * (1 - k_gap)
    return BASE * (1 - mm) + door * mm


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def flicker(fi, amp=0.08):
    rng = np.random.default_rng(6600 + fi)
    return 1.0 + amp * np.sin(fi * 1.9) + amp * 0.6 * rng.normal()


def glow_plate(t, fi):
    """N5g with N5h's diya glow under the door: growing as she nears (from step 4), sliding in with the feet (steps
    5 and 6), flickering; after the door shuts it slides away and fades with her steps"""
    s = L["steps"]
    if t < G(s[3]) - 0.2:
        return BASE
    if t < G(L["close"]):
        a = ease((t - (G(s[3]) - 0.2)) / (G(s[5]) - G(s[3]) + 0.2))
        off = 90 * (1 - ease((t - G(s[4])) / (G(s[5]) - G(s[4]))))
    else:
        u = ease((t - G(L["away"][0]) + 0.2) / (G(L["away"][1]) - G(L["away"][0]) + 0.6))
        a, off = 1 - u, -90 * u
    m = np.roll(M_H, int(off), axis=1) * a * flicker(fi)
    h = np.roll(A["N5h"], int(off), axis=1)
    return BASE * (1 - np.clip(m, 0, 1)) + h * np.clip(m, 0, 1)


# ---------------------------------------------------------------- lip flap from the dry lines
SR = M5.M.SR


def states(x, start_closed=0.0, cap=2):
    w = int(SR / FPS)
    n = int(np.ceil(len(x) / w)) + 1
    e = np.array([np.sqrt((x[i * w:(i + 1) * w + w // 2] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(n)])
    r = e / max(np.percentile(e[e > 0], 95), 1e-9)
    st = np.where(r < 0.12, 0, np.where(r < 0.32, 1, np.where(r < 0.62, 2, 3)))
    st[: int(round(start_closed * FPS))] = 0
    out = st.copy()
    i = 0
    while i < len(out):
        j = i + 1
        while j < len(out) and st[j] == st[i]:
            j += 1
        if j - i == 1 and i + 1 < len(out):
            out[i + 1] = out[i]
            i += 2
        else:
            i = j
    out = np.minimum(out, cap)
    out = np.where((out == 2) & (np.arange(len(out)) % 6 >= 4), 1, out)
    return out


LIP = {"N5j": (G(L["mu"]), states(M5.M.dec(*M5.M.MU))), "N5k2": (G(L["be"]), states(M5.M.dec(*M5.M.BE), start_closed=0.55))}


def mouth_at(n, t):
    t0, st = LIP[n]
    i = int(np.floor((t - t0) * FPS + 1e-6))
    return int(st[i]) if 0 <= i < len(st) else 0


_JM = {i: raw("N5j", i) for i in range(4)} if "N5j" in MOUTH else {0: A["N5j"]}
N5K2 = {i: grade(raw("N5k2", i)) for i in range(4)} if "N5k2" in MOUTH else {0: grade(raw("N5k2"))}

# ---------------------------------------------------------------- camera (one path on the door shots)
FACE_J = ((760 + 90 - 36) * SC, (620 + 90) * SC)  # Mummy's face in N5j (mouth box centre)
DOOR = (760.0, 980.0)


def cam(t):
    s = L["steps"]
    if t < G(s[5]):  # the steps: a slow push toward the door
        u = (t - START) / (G(s[5]) - START)
        return 1.0 + 0.06 * ease(u), 720 + (DOOR[0] - 720) * ease(u), 1080 + (DOOR[1] - 1080) * ease(u)
    if t < LEAN[0]:  # the silence, the creak, her face: creeping on the door
        u = (t - G(s[5])) / (LEAN[0] - G(s[5]))
        return 1.06 + 0.10 * u, DOOR[0], DOOR[1]
    if t < K_CUT:  # she leans in: the push to about 1.3 on her face, then held, creeping
        u = ease((t - LEAN[0]) / 0.9)
        z = 1.16 + 0.14 * u + 0.02 * max(0.0, (t - LEAN[0] - 0.9) / (K_CUT - LEAN[0]))
        return z, DOOR[0] + (FACE_J[0] - DOOR[0]) * u, DOOR[1] + (FACE_J[1] + 160 - DOOR[1]) * u
    u = ease((t - BACK) / (END - BACK))  # back on the door: its framing at the start of the creak, easing out
    return 1.10 - 0.04 * u, DOOR[0], DOOR[1]


def view(a, z, cx, cy):
    im = Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8))
    sc = (H_ / im.size[1]) * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    k = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (k, 0, cx - hw, 0, k, cy - hh), resample=Image.BICUBIC)).astype(np.float32)


def door_plate(t, fi):
    """the door states on N5g (his figure always N5g's)"""
    if t < G(L["creak"]):
        return glow_plate(t, fi)
    fl = flicker(fi, 0.05)
    if t < G(L["creak_end"]):  # the door opens over the creak, eased
        u = ease((t - G(L["creak"])) / (G(L["creak_end"]) - G(L["creak"])))
        return wipe(A["N5h"], M_H, N5I, M_I, GAP_X0, GAP_XI, u)
    if t < LEAN[0]:  # her face in the gap, the flame flutter
        a = BASE * (1 - M_I) + N5I * M_I
        return BASE * (1 - M_I) + (a * (1 + (fl - 1) * 1.5)) * M_I
    if t < LEAN[1]:  # she leans in: the gap widens the same way
        u = ease((t - LEAN[0]) / (LEAN[1] - LEAN[0]))
        return wipe(N5I, M_I, A["N5j"], M_J, GAP_XI, GAP_XJ, u)
    if t < BACK:
        j = _JM[mouth_at("N5j", t)] if "N5j" in MOUTH else A["N5j"]
        a = BASE * (1 - M_J) + j * M_J
        return BASE * (1 - M_J) + (a * fl) * M_J
    # the door closes over 5 frames ending on the thud (the gap narrows back to shut), then her glow under it leaves
    u = ease((t - BACK) / (G(L["close"]) - BACK))
    if u < 1:  # left of the travelling leaf edge the door is still open (N5j); right of it, shut with the glow
        return wipe(A["N5h"], M_H, A["N5j"], M_J, GAP_XJ, GAP_X0, u)
    return glow_plate(t, fi)


def frame_at(t, fi):
    if K_CUT <= t < BACK:  # N5k2: his relief and his line, a slow push
        u = (t - K_CUT) / (BACK - K_CUT)
        p = N5K2[mouth_at("N5k2", t)] if "N5k2" in MOUTH else N5K2[0]
        return view(p, 1.0 + 0.03 * ease(u), 720, 1080)
    z, cx, cy = cam(t)
    return view(grade(door_plate(t, fi)), z, cx, cy)


def finish(f, fi):
    rng = np.random.default_rng(7700_000 + fi)
    return np.clip(f + rng.normal(0, 3.4, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    f0, f1 = round(START * FPS), round(END * FPS)
    if args.frames:
        d = OUT / "frames" / "s5v2"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s5-v2-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        ff.stdin.write(finish(frame_at(fi / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    with open(OUT / "s5-v2-mouths.txt", "w") as fh:
        for fi in range(f0, f1):
            t = fi / FPS
            n = "N5j" if LEAN[1] <= t < K_CUT else ("N5k2" if K_CUT <= t < BACK else None)
            if n:
                fh.write(f"{fi} {t:.3f} {n} {mouth_at(n, t)}\n")
    print("wrote", dst, "mouths:", sorted(MOUTH))


if __name__ == "__main__":
    main()
