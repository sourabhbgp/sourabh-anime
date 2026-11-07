"""Reel nine "Anjaan aadmi", draft 7: draft 6 (build_v3.py) re-cut on the approved audio-v19 (29.618 s).
Draft 7 retime (media/voice/v19/CUE-SHIFT.md): everything before Papa's line 5 is unchanged. Line 5 is the new
05-naam ("Aur... aapka shubh naam?", same first sound 17.05). From "Kya Papa..." to the ending's start every cut moves by
D1 = -0.078 s (nearest frame). The ending is the new 08-share-follow (23.042-28.352); the final snap is at 28.968, so
shot 16 (Papa to the viewer) holds about 6.6 s, shot 17 keeps its 0.63 s tail. Lip flap for 05 and 08 comes from the
new files (timing.json "file"); measured on them by energy (silence = 35 dB under the peak) and local Whisper:
  05-naam: "Aur" 17.05-17.67, pause 17.67-17.94, "aapka shubh naam?" 17.94-18.71.
  08-share-follow: "Ghar ke din bhar sone wale bhaisaab ko share kijiye." 23.04-25.55, breath 25.55-25.97,
    "Aaye hain toh" 25.97-26.89, pause 26.89-27.31, "follow karke hi jaiyega." 27.31-28.35.
Reaction shot plate: REACTION_PLATE below, with an optional timed frame list (REACTION_FRAMES).

--- draft 6 notes (kept) ---

Run from the project folder:
  ../../.venv-parler/bin/python video/build_v7.py                         # whole film -> out/draft-7.mp4
  ../../.venv-parler/bin/python video/build_v7.py --still 2.7 12.0          # PNG stills -> video/build/stills-v7
  ../../.venv-parler/bin/python video/build_v7.py --frames 60:95 --out /tmp/p.mp4   # preview, no audio
Plates: media/art/v3 (sharpened 2x once with Real-ESRGAN realesr-animevideov3, cached in video/build/hd-v3).
Audio: out/audio-v15.wav (26.77 s), untouched, muxed as AAC. Beat wavs: media/voice/v15/beats, placed at
media/voice/v15/timing.json "start" (checked by cross-correlation against the mix, all 7 within 1 ms).
Draft 6 retime: audio-v15 is back on the v8 times up to 10.99 (01, 02, 03 are the v8 beats again), so shots 1-7 are
draft 4's frames (= draft 5's mapped back: 3.20-6.122 -> 3.20 + (t - 3.20) * 1.15, 6.122-10.552 -> t + 0.438).
Mummy's 04-maaf is a new take (10.99-15.90); its cuts are re-snapped on word starts measured from the v15 beat wav.
After her line a new reaction shot (11R, hero, R-v1) runs to 2 frames before Papa's "Aap" (17.06). Everything from
Papa's line on is draft 5 + 1.32 s (05, 06, 08 and the paper sounds all moved by exactly 1.32 s), re-snapped to frames.
Edit rules for this draft (differ from draft 1 on purpose): hard cuts on frame boundaries, no dissolves; paper swaps
are 2 to 3 frame wipes along the paper's top edge on the sound, the paper lowering (15 -> 16) a 6-frame wipe; creeping
pushes in shots 1 and 3 only, the shot 2 tilt (with a little motion blur), everything from shot 6 on locked; no
stickers, no overlays, no vignette; shots 1, 3 and 4 lifted in the grade. Lip flap from media/art/v3/mouths/<plate>/
(box.json + mouth0..3.png) with states from scripts/lipflap.py on the beat wav; one state list per beat, so Mummy's
04-maaf runs across shots 8, 9 and 11, each shot using its own plate's mouths. Shot 10: no flap.
"""
import argparse, hashlib, json, math, os, shutil, subprocess, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from PIL import Image

PROJ = Path(__file__).resolve().parent.parent
ROOT = PROJ.parent.parent
ART = PROJ / "media/art/v3"
CACHE = PROJ / "video/build"
HD = CACHE / "hd-v3"
AUDIO = PROJ / "out/audio-v19.wav"                 # approved, never written by this script
VOICE = PROJ / "media/voice/v15"                   # beat wavs of the unchanged lines (01-04, 06)
TIMING = PROJ / "media/voice/v19/timing.json"      # beat starts on the v19 film; 05-naam and 08-share-follow carry "file"
ESRGAN = Path.home() / "tools/realesrgan/realesrgan-ncnn-vulkan"
W, H, FPS, END = 1080, 1920, 30, 29.618
NF = int(END * FPS)                       # 888 frames (29.600 s; the audio's last 18 ms sit on the held last frame)

# ---------- reaction shot (11R) ----------
# REACTION_PLATE: the plate of the silent reaction shot after Mummy's line (the son's flat dead stare). Sourabh wants it
# redrawn (son looking AT Mummy, in the room); for now it stays on R-v1.png. To swap, drop the new plate into
# media/art/v3 and change this one name.
REACTION_PLATE = "R-v1.png"
# Optional timed frames inside the shot, read from media/art/v3 next to the plate: <stem>-blink.png (eyes closed) and
# <stem>-lip.png (lips slightly parted), e.g. R-v2-blink.png for R-v2.png. Same pixel size as the plate.
# (frame suffix, start in s from the shot's first frame, length in s). A missing file is skipped, so with neither file
# the shot is the one plate, as now.
REACTION_FRAMES = [("-blink", 0.40, 0.10),       # plate A, then blink B for 0.1 s (3 frames)
                   ("-lip", 0.70, 0.20)]         # then the lip part C for 0.2 s, then back to A
# The shot's start and length follow the audio: it opens when Mummy's "na" ends (15.90, unchanged since v15) and
# runs to 1 frame before the frame holding Papa's first sound of line 5 (05-naam speech_start, 17.05 -> frame 510).
REACTION_IN = 15.90
_T19 = {b["id"]: b for b in json.loads(TIMING.read_text())["beats"]}
F_REACT = round(REACTION_IN * FPS)                                   # 477
F_PAPA5 = math.floor(_T19["05-naam"]["speech_start"] * FPS) - 1      # 510 (17.000; "Aur" at 17.05)

# ---------- the edit ----------
# Each shot: first frame (shot runs to the next shot's first frame), plate, camera, talking beat, grade.
# Frame numbers (draft 6, audio-v15), word starts measured on the v15 beat wavs, sounds at their v15 times:
#   shot 3 at 94 (3.133): "Suniye" onset 3.18.                shot 4 at 200 (6.667): 0.21 s before "Kaun" 6.88.
#   shot 5 at 224 (7.467): step 4 (sound at 7.48).               shot 6 at 243 (8.100): yawn from 8.05.
#   shot 7 at 262 (8.733): "Mummy" onset 8.78 in 03-main-hoon.  shot 8 at 328 (10.933): "Arre" onset 10.99
#     (H-v2 is drawn mouth-open, so the cut lands 1.7 frames before the word).
#   new 04-maaf take, measured: "Arre" 10.99-11.52, "Maaf" 11.895 (f at 12.28), "kijiyega" 12.36, "bhaisaab" closure
#     12.795 / release 12.81 (s at 13.00, ends 13.31), "Din mein" 13.66-14.50, "kabhi dekha nahi na" 14.75-15.89.
#   shot 9 at 356 (11.867): "Maaf" 11.895.                     shot 10 at 384 (12.800): "bhaisaab" 12.795-12.81.
#   shot 11 at 410 (13.667): "Din" 13.66.                      shot 11R at 477 (15.900): "na" ends 15.86-15.90; the
#     paper dip (16.02) plays over the hero's face.             shot 12 at 510 (17.000): 1.8 frames before "Aap" 17.06.
#   (draft 6 v15 times; draft 7 below)
#   Draft 7 (audio-v19), each cut = draft 6 time + shift, nearest frame:
#   shot 13 at 562 (18.733): line 5 ends 18.712 (was 564, 0.010 after 18.79).
#   shot 14 swap at 629 (20.967): paper-up 20.812 (was 631).   shot 15 at 653 (21.767): paper snap 21.742 (was 655).
#   shot 16 at 670 (22.333): paper lowers 22.312 (was 672).    shot 17 at 869 (28.967): final snap 28.968 (was 784,
#     + D2 2.848). Shot 16 holds 6.63 s (the line runs 23.04-28.35), shot 17 0.70 s to the end (888 frames).
# Camera: ("lock", scale, centre) | ("push", s0, s1, focus, t0, t1) | ("tilt", scale, c0, c1, t0, t1)
#   scale is relative to "cover" (1.00 fills 1080x1920); centre, focus, c0, c1 in plate pixels.
# Grade: None or a gamma (< 1 lifts the shadows and mids; highlights barely move).
LIFT = 0.86
SHOTS = [
    # n  frame plate         camera                                                         beat           grade
    (1,    0, "B-v1.png",  ("push", 1.00, 1.08, (470, 565), 0.40, 1.90),                    None,          LIFT),  # straight in at door height: drifting left toward the door (x 345) pushed Mummy out of the right edge
    (2,   60, "C-v6.png",  ("tilt", 1.50, (208, 1232), (685, 245), 2.30, 3.10),             None,          None),
    (3,   94, "D-v1.png",  ("push", 1.00, 1.06, (729, 840), 3.133, 6.667),                  "01-suniye",   LIFT),
    (4,  200, "E-v1.png",  ("lock", 1.00, None),                                            None,          LIFT),
    (5,  224, "C-v6.png",  ("lock", 1.80, (260, 1210)),                                     None,          None),  # both flip-flops (plate 110-310, 1215-1255) at mid frame, floor light (55-310, 1240-1300) and its streaks below; window bottom on the plate edge
    (6,  243, "A-v2.png",  ("lock", 1.00, None),                                            None,          None),
    (7,  262, "G-v2.png",  ("lock", 1.00, None),                                            "03-main-hoon", None),
    (8,  328, "H-v2.png",  ("lock", 1.00, None),                                            "04-maaf",     None),
    (9,  356, "I-v2.png",  ("lock", 1.00, None),                                            "04-maaf",     None),
    (10, 384, "G2-v2.png", ("lock", 1.00, None),                                            None,          None),
    (11, 410, "I2-v2.png", ("lock", 1.08, (560, 760)),                                      "04-maaf",     None),
    ("11R", F_REACT, REACTION_PLATE, ("lock", 1.00, None),                                  None,          None),  # hero's reaction, no mouth; paper dip heard over it
    (12, F_PAPA5, "F-v1.png", ("lock", 1.00, None),                                         "05-naam",     None),  # opens with the paper already down
    (13, 562, "J-v1.png",  ("lock", 1.00, None),                                            "06-kya-papa", None),
    (14, 629, "J2-v1.png", ("lock", 1.00, None),                                            None,          None),
    (15, 653, "K2-v2.png", ("lock", 1.00, None),                                            None,          None),
    (16, 670, "K-v3.png",  ("lock", 1.00, None),                                            "08-share-follow", None),
    (17, 869, "K2-v2.png", ("lock", 1.00, None),                                            None,          None),
]
# In-frame paper swaps: (incoming shot n, frames, paper top edge y in the outgoing plate -> in the incoming plate).
# The incoming plate is revealed above (paper down) or below (paper up) a soft line that travels along the paper's
# top edge, so the paper seems to slide. The last frame of each swap is fully the new plate. Edges read off the plates.
SWAPS = {14: (3, 1120, 595)}     # paper whips up (paper-up 20.812, shake); fully up at frame 631 (21.033)
# (draft 5's wipes for 16 and 17 showed a seam and popping legs on the redrawn K plates: now SLIDES below)
# Paper slides (draft 6, replace the wipe for 16 and 17): the K2-v2 newspaper (with his fingers) is cut out with a mask
# and moved over the K-v3 plate, so the paper itself travels; its top edge goes y_from -> y_to (plate px), eased out
# (fast start, soft landing). Last frame of the swap is fully the new plate. Mask: polygon on K2-v2's paper (top at y 372, under the hair), 2 px blur.
PAPER_MASK = "K2-v2-paper-mask.png"
SLIDES = {16: (6, 375, 1128, 4),  # paper drops to his lap (quartic ease-out: the sheet's bottom covers K-v3's lap paper,
                                  #   plate y 1150-1400, from the first frame); lands on the lap paper (top 1150)
          17: (2, 1150, 375, 1)}  # paper snaps up from the lap; frame 784 the sheet half way (bottom 1422, lap paper hidden)
SHOT10_NOFLAP = True             # Mummy's "bhaisaab!" is off screen over the hero: no flap (shot 10 has no beat)
HD_SCALE = {}                    # all plates Real-ESRGAN x2 (shot 5 is now a 1.8x crop: about 1 HD px per output px)
# Mouth states each plate can carry (draft 5). H-v2 is drawn with a dropped jaw (shock): never closed or half open,
# only open (m2) and wide (m3). J-v1 is drawn sighing with the jaw partly down: no closed m0, rests on m1.
MOUTH_MAP = {"H-v2.png": {0: 2, 1: 2, 2: 3, 3: 3},
             "J-v1.png": {0: 1}}
# Blink: (shot, first frame, frames, eyes-closed patch dir). F-v1's eyes closed by Codex, mouth patches pasted on top.
# Draft 7: a list. F-v1 blinks in the pause after "Aur" (17.67-17.94; mouth closed 527-536). K-v3 has no closed-eye
# patch (only blink/F-v1 exists), so the long ending hold has no blink.
BLINKS = [(12, 530, 3, "blink/F-v1")]   # 17.667-17.767 s
MB_SAMPLES = 5                   # motion blur sub-frames during the shot 2 tilt (180 degree shutter)
STICKERS = []                    # Sourabh: no stickers in this reel
OVERLAYS = ()                    # Sourabh: no overlays, no sweat drops

def smooth(p):
    p = min(1.0, max(0.0, p)); return p * p * (3 - 2 * p)

def ease(p):            # cosine in-out: starts and stops at rest
    p = min(1.0, max(0.0, p)); return 0.5 - 0.5 * math.cos(math.pi * p)

def ease_tilt(p):       # starts at rest, longer settle at the end ("eases to a stop")
    p = min(1.0, max(0.0, p)); return ease(p ** 0.8)

def shot_index(n):      # frame -> index into SHOTS
    i = 0
    while i + 1 < len(SHOTS) and SHOTS[i + 1][1] <= n: i += 1
    return i

# ---------- plates (with optional mouths), sharpened ----------
def mouth_dir(plate):
    d = ART / "mouths" / Path(plate).stem
    if (d / "box.json").exists() and all((d / f"mouth{i}.png").exists() for i in range(4)):
        return d
    return None

def upscale(src_img, key, sc=2):
    HD.mkdir(parents=True, exist_ok=True)
    out = HD / f"{key}-x{sc}.png"
    if out.exists(): return out
    tmp = HD / f"{key}-src.png"; src_img.save(tmp)
    if ESRGAN.exists():
        subprocess.run([str(ESRGAN), "-i", str(tmp), "-o", str(out), "-m", str(ESRGAN.parent / "models"),
                        "-n", "realesr-animevideov3", "-s", str(sc)], check=True, capture_output=True)
    else:
        src_img.resize((src_img.width * sc, src_img.height * sc), Image.LANCZOS).save(out)
    tmp.unlink()
    return out

def plate_variants(plate, with_mouths=True, sc=2, eyes=None):
    """HD plate paths: [plate] or [plate + mouth0..3] when mouths exist. Mouths are pasted before the upscale.
    eyes: a patch dir (box.json + eyes.png) pasted under the mouths, for the blink variants."""
    base = Image.open(ART / plate).convert("RGB")
    stem = Path(plate).stem
    if eyes:
        e = ART / eyes; ex, ey, _ = json.loads((e / "box.json").read_text())["box"]
        ei = Image.open(e / "eyes.png").convert("RGBA"); base.paste(ei, (ex, ey), ei)
        stem += "-blink"
    d = mouth_dir(plate) if with_mouths else None
    if not d:
        h = hashlib.md5((ART / plate).read_bytes()).hexdigest()[:8]
        return [upscale(base, f"{stem}-{h}", sc)], None
    x, y, size = json.loads((d / "box.json").read_text())["box"]
    paths = []
    for i in range(4):
        m = Image.open(d / f"mouth{i}.png").convert("RGBA")
        if m.size != (size, size): m = m.resize((size, size), Image.LANCZOS)
        im = base.copy(); im.paste(m, (x, y), m)
        h = hashlib.md5((ART / plate).read_bytes() + (d / f"mouth{i}.png").read_bytes()
                        + ((ART / eyes / "eyes.png").read_bytes() if eyes else b"")).hexdigest()[:8]
        paths.append(upscale(im, f"{stem}-m{i}-{h}", sc))
    return paths, d

_BEATS = {}
def mouth_states(beat):
    """One state list per beat (cached), placed at the beat's start on the film."""
    if beat not in _BEATS:
        b = _T19[beat]
        wav = PROJ / b["file"] if b.get("file") else VOICE / "beats" / f"{beat}.wav"   # new lines: their own file
        o = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(wav), str(FPS)],
                           capture_output=True, text=True, check=True).stdout
        _BEATS[beat] = (b["start"], json.loads(o)["states"])
    return _BEATS[beat]

# ---------- camera ----------
_PSIZE = {}
def plate_size(plate):
    if plate not in _PSIZE: _PSIZE[plate] = Image.open(ART / plate).size
    return _PSIZE[plate]

def window(plate, s, cx, cy):
    """Cover scale k (output px per plate px) and the clamped top-left of the window, for scale s centred on cx, cy."""
    pw, ph = plate_size(plate)
    k = max(W / pw, H / ph) * 1.003 * s          # 0.3 % overscan: no edge pixels ever sampled, no black edges
    ww, wh = W / k, H / k
    left = min(max(cx - ww / 2, 0.0), pw - ww)
    top = min(max(cy - wh / 2, 0.0), ph - wh)
    return k, left, top

def camera(i, t):
    _n, _f, plate, cam, _b, _g = SHOTS[i]
    pw, ph = plate_size(plate)
    kind = cam[0]
    if kind == "lock":
        s, c = cam[1], cam[2] or (pw / 2, ph / 2)
        return window(plate, s, *c)
    if kind == "push":                             # window centre drifts toward focus as the camera moves in
        _, s0, s1, focus, t0, t1 = cam
        s = s0 + (s1 - s0) * ease((t - t0) / (t1 - t0))
        zp = (s - 1.0) / max(1e-6, max(s0, s1) - 1.0) if max(s0, s1) > 1.0 else 0.0
        return window(plate, s, pw / 2 + (focus[0] - pw / 2) * zp, ph / 2 + (focus[1] - ph / 2) * zp)
    if kind == "tilt":                             # interpolate the clamped windows, so the easing is kept exactly
        _, s, c0, c1, t0, t1 = cam
        k, l0, u0 = window(plate, s, *c0)
        _, l1, u1 = window(plate, s, *c1)
        p = ease_tilt((t - t0) / (t1 - t0))
        return k, l0 + (l1 - l0) * p, u0 + (u1 - u0) * p
    raise ValueError(kind)

SS = 2   # supersample: draw at 2x and box-reduce, so line art does not shimmer in the slow pushes
_IMG = {}
def render_plate(path, plate, k, left, top):
    """HD plate (2x) sampled for the window; k and left/top are in original plate pixels."""
    im = _IMG.get(path)
    if im is None:
        im = _IMG[path] = Image.open(path).convert("RGB")
    up = im.size[0] / plate_size(plate)[0]        # 2.0 (or 4.0) for the Real-ESRGAN plates
    kk = k / up
    step = 1.0 / (kk * SS)
    out = im.transform((W * SS, H * SS), Image.AFFINE,
                       (step, 0, left * up + step / 2 - 0.5, 0, step, top * up + step / 2 - 0.5), Image.BICUBIC)
    return np.asarray(out.reduce(SS)).astype(np.float32)

_LUT = {}
def grade(px, g):
    if g is None: return px
    if g not in _LUT: _LUT[g] = (255.0 * (np.arange(256) / 255.0) ** g).astype(np.float32)
    return _LUT[g][np.clip(px + 0.5, 0, 255).astype(np.uint8)]

def draw_stickers(frame, t): pass      # STICKERS is empty in this reel
def draw_overlays(frame, t): pass      # OVERLAYS is empty in this reel

# ---------- frames ----------
CTX = {}
def plate_for(i, t):
    """HD path for shot i at film time t: the mouth state picked from the beat's one state list."""
    variants, beat = CTX["plates"][i]
    if SHOTS[i][0] == "11R":                         # timed reaction frames (blink, lip), else the plate
        j = round(t * FPS) - SHOTS[i][1]
        for path, a, nfr in CTX.get("react", []):
            if a <= j < a + nfr: return path
    if beat is None: return variants[0]
    st0, st = CTX["states"][beat]
    f = round((t - st0) * FPS)
    k = st[f] if 0 <= f < len(st) else 0
    k = MOUTH_MAP.get(SHOTS[i][2], {}).get(k, k)
    for bi, (num, b0, bn, _e) in enumerate(BLINKS):
        if SHOTS[i][0] == num and b0 <= round(t * FPS) < b0 + bn:
            return CTX["blink"][bi][k]
    return variants[k]

def shot_pixels(i, t, n):
    plate, cam, g = SHOTS[i][2], SHOTS[i][3], SHOTS[i][5]
    path = plate_for(i, t)
    if cam[0] == "tilt" and cam[4] - 1 / FPS < t < cam[5] + 1 / FPS:     # moving: average sub-frames (half shutter)
        acc = None
        for j in range(MB_SAMPLES):
            tj = t + (j / (MB_SAMPLES - 1) - 0.5) * 0.5 / FPS
            px = render_plate(str(path), plate, *camera(i, tj))
            acc = px if acc is None else acc + px
        px = acc / MB_SAMPLES
    else:
        px = render_plate(str(path), plate, *camera(i, t))
    return grade(px, g)

def swap_mask(i, n):
    """For a paper swap into shot i: weight of the new plate per output row (H x 1 x 1), or None outside the swap."""
    num, f0 = SHOTS[i][0], SHOTS[i][1]
    if num not in SWAPS: return None
    nfr, y_out, y_in = SWAPS[num]
    j = n - f0
    if j >= nfr - 1: return None                    # last frame of the swap and after: fully the new plate
    p = (j + 1) / nfr
    y = y_out + (y_in - y_out) * smooth(p) if nfr > 2 else y_out + (y_in - y_out) * p
    k, left, top = camera(i, n / FPS)
    Y = (y - top) * k                               # output row of the paper edge
    rows = np.arange(H, dtype=np.float32)
    soft = 6.0
    if y_in > y_out:                                # paper goes down: new plate above the travelling edge
        w = np.clip((Y - rows) / soft + 0.5, 0, 1)
    else:                                           # paper goes up: new plate below the edge
        w = np.clip((rows - Y) / soft + 0.5, 0, 1)
    return w[:, None, None]

def paper_slide(i, n, acc):
    """Shots in SLIDES: move the masked K2 paper over the K-v3 base. Returns the frame, or None outside the slide."""
    num, f0 = SHOTS[i][0], SHOTS[i][1]
    if num not in SLIDES: return None
    nfr, y_from, y_to, pw = SLIDES[num]
    j = n - f0
    if j >= nfr - 1: return None
    p = (j + 1) / nfr
    e = 1 - (1 - p) ** pw                           # ease out (pw 1: linear)
    y = y_from + (y_to - y_from) * e
    k_idx = next(q for q, sh in enumerate(SHOTS) if sh[2].startswith("K2"))
    t = n / FPS
    paper = shot_pixels(k_idx, t, n)                # K2 plate, locked: same window as K-v3 (same plate size)
    k, left, top = camera(k_idx, t)
    mask = render_plate(str(ART / PAPER_MASK), SHOTS[k_idx][2], k, left, top)[..., :1] / 255.0
    base = acc if not SHOTS[i][2].startswith("K2") else shot_pixels(i - 1, t, n)   # base is always K-v3
    dy = int(round((y - 375) * k))                  # paper top sits at y 375 in K2-v2
    sp, sm = np.zeros_like(paper), np.zeros_like(mask)
    if dy >= 0:
        sp[dy:], sm[dy:] = paper[:H - dy], mask[:H - dy]
    else:
        sp[:dy], sm[:dy] = paper[-dy:], mask[-dy:]
    return base * (1 - sm) + sp * sm

def frame_at(n):
    t = n / FPS
    i = shot_index(n)
    acc = shot_pixels(i, t, n)
    sl = paper_slide(i, n, acc)
    if sl is not None:
        acc = sl
    m = None if sl is not None else swap_mask(i, n)
    if m is not None:
        prev = shot_pixels(i - 1, t, n)
        acc = prev * (1 - m) + acc * m
    draw_stickers(acc, t)
    draw_overlays(acc, t)
    return np.clip(acc + 0.5, 0, 255).astype(np.uint8).tobytes()

def init(ctx):
    CTX.update(ctx)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out/draft-7.mp4")
    ap.add_argument("--frames", default=None, help="a:b frame range (preview, no audio)")
    ap.add_argument("--still", nargs="*", type=float, help="write PNG stills at these times to video/build/stills-v7")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    args = ap.parse_args()
    assert Path(args.out).resolve() != (PROJ / "out/draft-6.mp4").resolve(), "draft 6 is kept"
    os.chdir(PROJ)
    assert not STICKERS and not OVERLAYS
    assert all(SHOTS[k][1] < SHOTS[k + 1][1] for k in range(len(SHOTS) - 1)) and SHOTS[0][1] == 0
    plates, states = [], {}
    for idx, (num, f0, plate, cam, beat, g) in enumerate(SHOTS):
        variants, d = plate_variants(plate, with_mouths=beat is not None, sc=HD_SCALE.get(num, 2))
        b = beat if (d and beat) else None
        if b: states[b] = mouth_states(b)
        plates.append(([str(v) for v in variants], b))
        f1 = SHOTS[idx + 1][1] if idx + 1 < len(SHOTS) else NF
        print(f"shot {str(num):>3}: frames {f0}-{f1 - 1} ({f0 / FPS:.3f}-{f1 / FPS:.3f} s) {plate} {cam[0]}"
              f"{', lip flap ' + b if b else (' (no mouths found for ' + beat + ')' if beat else '')}"
              f"{', lifted' if g else ''}", file=sys.stderr)
    ctx = {"plates": plates, "states": states}
    ctx["blink"] = []
    for num, b0, bn, eyes in BLINKS:
        plate = next(sh[2] for sh in SHOTS if sh[0] == num)
        ctx["blink"].append([str(v) for v in plate_variants(plate, True, HD_SCALE.get(num, 2), eyes=eyes)[0]])
        print(f"blink: shot {num}, frames {b0}-{b0 + bn - 1} ({b0 / FPS:.3f} s), {eyes}", file=sys.stderr)
    ctx["react"] = []
    ri = next(k for k, sh in enumerate(SHOTS) if sh[0] == "11R")
    rlen = SHOTS[ri + 1][1] - SHOTS[ri][1]
    for suf, a, d in REACTION_FRAMES:
        name = Path(REACTION_PLATE).stem + suf + ".png"
        if not (ART / name).exists(): continue
        if Image.open(ART / name).size != plate_size(REACTION_PLATE):
            sys.exit(f"{name} is {Image.open(ART / name).size}, {REACTION_PLATE} is {plate_size(REACTION_PLATE)}: must match")
        a0, n0 = round(a * FPS), max(1, round(d * FPS))
        assert a0 + n0 <= rlen, f"{name} runs past the reaction shot ({rlen} frames)"
        ctx["react"].append((str(plate_variants(name, False)[0][0]), a0, n0))
        print(f"reaction: {name} frames {SHOTS[ri][1] + a0}-{SHOTS[ri][1] + a0 + n0 - 1}", file=sys.stderr)
    if not ctx["react"]: print(f"reaction: {REACTION_PLATE} only (no -blink / -lip frames)", file=sys.stderr)
    if args.still:
        init(ctx); (CACHE / "stills-v7").mkdir(parents=True, exist_ok=True)
        for t in args.still:
            n = min(NF - 1, round(t * FPS))
            Image.frombytes("RGB", (W, H), frame_at(n)).save(CACHE / "stills-v7" / f"t{t:06.2f}.png")
        return
    a, b = (0, NF) if not args.frames else map(int, args.frames.split(":"))
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if not args.frames:
        cmd += ["-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2"]
    cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "15", "-tune", "animation", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-r", str(FPS), "-movflags", "+faststart", "-t", f"{(b - a) / FPS:.4f}" if args.frames else f"{END:.4f}", str(tmp)]   # full film: run to the audio's end
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(args.jobs, initializer=init, initargs=(ctx,)) as pool:
        for k, buf in enumerate(pool.imap(frame_at, range(a, b), chunksize=4)):
            enc.stdin.write(buf)
            if k % 120 == 0: print(f"  frame {a + k}/{b}", file=sys.stderr)
    enc.stdin.close(); assert enc.wait() == 0
    shutil.move(tmp, out)
    print(f"wrote {out}", file=sys.stderr)

if __name__ == "__main__":
    main()
