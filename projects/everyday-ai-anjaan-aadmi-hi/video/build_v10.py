"""Reel nine "Anjaan aadmi", draft 10: draft 9 with Papa's approved film-style head (K6) in the ending.
Draft 10: in every ending pose that shows his face (base, palm, namaste, tilt) the K4 head is replaced by K6-head.png
(video/tools/k6_matte.py cut-out, k6_faces.py mouth / blink patches from K6-face-grid, k6_compose.py body without the
old head + room rebuilt, head placed and skin-matched). The head is composited straight at HD (2x plate) on the
Real-ESRGAN body plate, so the hair edge keeps K6's own detail (k6_variants). Tilt: the K6 head turns about its centre
by up to TILT degrees (in-between angles on the way in and out), the neck bends with it, the mouth turns with it.
Draft 9 notes follow.
Draft 9: draft 8 with Papa's new ending poses (media/art/v3/papa-end, K4-*).
Draft 9: shots 15, 16 and 17 move from K2-v2 / K-v3 to the K4 plates, composited by video/tools/k4_compose.py onto
K4-base (room identical in every pose; only Papa's changed area is pasted, feathered) and shown through one fixed
1.3x crop centred on Papa (camera locked, shoes out of frame). Poses on shot 16 (K4_TIMELINE): base, palm on "ko share
kijiye", base and a blink in the breath, head tilt on "Aaye hain toh..." through the pause, base on "follow karke hi",
namaste on "jaiyega" held to the final snap; pose changes are 4-frame crossfades (Papa's area only, the room is the
same pixels); the paper snaps (21.767 up, 22.333 down, 28.967 up) are hard cuts on the sound. Lip flap and blink
from K4-face-grid (video/tools/k4_faces.py: cells registered to K4-face-crop, mouth/eye patches), on every pose
through the pose's face transform (tilt: rotated with the head). Shirt shifted toward F-v1's lighter lavender.
Draft 8 notes follow.
Draft 8: draft 7 with the new reaction shot (R3-b.png, blink and funny lips).
Draft 8: the son's reaction (11R) now runs 15.90 -> 17.90 (frames 477-536, 2.00 s) on R3-b.png: Papa's "Aur..." is
heard off screen over the son's face; the cut to Papa (shot 12) lands in the pause before "aapka" (17.94), at 17.900.
On R3-b: base stare, a blink at 0.45 s (half 2 / full 3 / half 2 frames), wavy lips from 0.85 s, duck pout from 1.35 s to
the cut with one quick blink at 1.65 s; mouth changes are 2-frame crossfades of the patch only, camera locked.
Patches: media/art/v3/reaction/R3-b-<name>.png (video/tools/make_reaction_patches.py). Papa's blink in the pause after
"Aur" is now off screen and is dropped; there is no room for one after "naam" (shot 12 ends 18.733, "naam" ends 18.71).
Everything else is draft 7.

--- draft 7 notes (kept) ---
Draft 7: draft 6 (build_v3.py) re-cut on the approved audio-v19 (29.618 s).
Draft 7 retime (media/voice/v19/CUE-SHIFT.md): everything before Papa's line 5 is unchanged. Line 5 is the new
05-naam ("Aur... aapka shubh naam?", same first sound 17.05). From "Kya Papa..." to the ending's start every cut moves by
D1 = -0.078 s (nearest frame). The ending is the new 08-share-follow (23.042-28.352); the final snap is at 28.968, so
shot 16 (Papa to the viewer) holds about 6.6 s, shot 17 keeps its 0.63 s tail. Lip flap for 05 and 08 comes from the
new files (timing.json "file"); measured on them by energy (silence = 35 dB under the peak) and local Whisper:
  05-naam: "Aur" 17.05-17.67, pause 17.67-17.94, "aapka shubh naam?" 17.94-18.71.
  08-share-follow: "Ghar ke din bhar sone wale bhaisaab ko share kijiye." 23.04-25.55, breath 25.55-25.97,
    "Aaye hain toh" 25.97-26.89, pause 26.89-27.31, "follow karke hi jaiyega." 27.31-28.35.
Reaction shot plate: REACTION_PLATE below (draft 8: R3-b with the timed patch list REACTION_TIMELINE).

--- draft 6 notes (kept) ---

Run from the project folder:
  ../../.venv-parler/bin/python video/build_v9.py                         # whole film -> out/draft-9.mp4
  ../../.venv-parler/bin/python video/build_v9.py --still 2.7 12.0          # PNG stills -> video/build/stills-v10
  ../../.venv-parler/bin/python video/build_v8.py --frames 60:95 --out /tmp/p.mp4   # preview, no audio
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
# REACTION_PLATE: the silent reaction shot after Mummy's line. Draft 8: Sourabh's approved R3-b.png (941 x 1670, same
# cover framing as every plate: no stretch, 0.3 % overscan, centred, locked).
REACTION_PLATE = "R3-b.png"
# Patch frames on R3-b (media/art/v3/reaction/R3-b-<name>.png, plate size, R3-b's own pixels outside each mask).
# Eye and mouth masks never overlap, so an eye patch and a mouth patch combine exactly ("duck+blink").
REACTION_DIR = "reaction"
# Timeline, in frames from the shot's first frame (30 fps): (first frame, state). A state is one patch name, "base", or
# "a>b@w" for a crossfade frame (w of b over a; the patch area only, everything else is identical in a and b).
REACTION_TIMELINE = [                      # draft 9 (QA-D8 items 3, 5, 6): hard swaps, longer full blink, thinner lips
    (0,  "base"),                          # 0.00 base stare
    (12, "halfblink"), (13, "blink"), (18, "halfblink"), (20, "base"),   # 16.30: blink, half 1 / FULL 5 / half 2
    (22, "wavy9"),                         # f499 (16.633): wavy lips, hard swap (wavy9: thinned stroke, tail painted out)
    (32, "duck"),                          # f509 (16.967): duck pout, hard swap; still before Papa's "Aur" (17.05, f511)
    (49, "duck+halfblink"), (50, "duck+blink"), (52, "duck+halfblink"), (53, "duck"),   # 1.633: one quick blink
]
SECOND_BLINK = True              # False drops the 1.65 s blink (the first thing to go if the shot reads busy)
# The shot opens when Mummy's "na" ends (15.90, unchanged since v15) and now runs on over Papa's "Aur..." (17.05-17.67,
# heard off screen). The cut to Papa lands in the pause before "aapka" (17.94, measured on 05-naam for draft 7): the
# last frame that starts before it, minus one, so Papa's first frame is in the pause and his mouth is just parting.
AAPKA = 17.94
REACTION_IN = 15.90
_T19 = {b["id"]: b for b in json.loads(TIMING.read_text())["beats"]}
F_REACT = round(REACTION_IN * FPS)                                   # 477
F_PAPA5 = math.floor(AAPKA * FPS) - 1                                # 537 (17.900; "aapka" at 17.94)

# ---------- Papa's ending (draft 9) ----------
K4_PLATE = "papa-end/K4-base.png"                 # plate size and frame of reference for shots 15-17
K4_DIR = CACHE / "k4"                             # k4_compose.py / k4_faces.py output: K4c-<pose>.png, face.json, patches
K4_CAM = ("lock", 1.30, (450, 725))               # fixed crop, about 1.3x on Papa: plate x 89-811, y 84-1366 (shoes from 1405)
K4_FADE = 4                                       # draft 10: only the base <-> tilt head turn (in-between angles, frames); arm poses are hard swaps
TILT = 10.0                                       # draft 10: K6 head tilt, degrees (crown to screen right), k6_compose.TILT_MAX
# (first frame, pose) on the film. Word times: 08-share-follow, energy + local Whisper (see the report).
K4_TIMELINE = [
    (653, "paperup"),                             # 21.767 paper snaps up (hard, on the sound)
    (670, "base"),                                # 22.333 paper lowers (hard, on the sound); line starts 23.04
    (739, "palm"),                                # draft 10: 24.633, hard swap on a mouth change (QA-D9: start ~24.6, full by 24.75)
    (765, "base"),                                # 25.500, hard swap on a mouth change (palm held to ~25.45), before the blink
    (779, "tilt"),                                # 25.967 "Aaye hain toh...", held through the pause (to 27.31): head turns in
    (819, "base"),                                # 27.300 "follow karke hi": head turns back
    (837, "namaste"),                             # 27.900 "jaiyega", hard swap on a mouth change, held past the last word to the snap
    (869, "paperup"),                             # 28.967 final snap (hard), to the end
]
K4_HARD = {653, 670, 739, 765, 837, 869}          # paper snaps and arm poses: hard cuts (never two arms on screen)
K4_BLINKS = [(767, 4)]                            # 25.567-25.667: eyes closed 4 frames, in the breath
# Lip flap state (scripts/lipflap.py 0..3) -> face-grid cell: 0 rest = the plate's own mouth (no patch), 1 slightly
# open (cell 2), 2 half open (cell 3), 3 wide "aa" (cell 4); in OO_WINDOWS an open mouth is the round "oo" (cell 5).
K4_MOUTH = {0: 0, 1: 2, 2: 3, 3: 4}
OO_WINDOWS = [(23.83, 23.98), (24.83, 24.94), (26.45, 26.80), (27.31, 27.46)]   # "so(ne)", "ko", "toh", "fo(llow)" (energy)

def k4_pose(n):
    """(pose a, pose b, weight of b) at film frame n."""
    cur, prev, f0 = K4_TIMELINE[0][1], None, K4_TIMELINE[0][0]
    for f, ps in K4_TIMELINE:
        if n >= f: prev, cur, f0 = cur, ps, f
    j = n - f0
    if prev is None or f0 in K4_HARD or j >= K4_FADE - 1:
        return cur, cur, 0.0
    return prev, cur, (j + 1) / K4_FADE

def k4_face(n):
    """(mouth cell or 0, eyes closed) at frame n, from the 08-share-follow state list."""
    eyes = any(b0 <= n < b0 + bn for b0, bn in K4_BLINKS)
    st0, st = CTX["states"]["08-share-follow"]
    f = round((n / FPS - st0) * FPS)
    k = st[f] if 0 <= f < len(st) else 0
    cell = K4_MOUTH[k]
    if cell >= 3 and any(a <= n / FPS < b for a, b in OO_WINDOWS): cell = 5     # half or wide open on an "o": round
    if eyes: cell = 0
    return cell, eyes

def k4_key(n):
    """Plate variant for frame n: (pose, mouth cell, eyes closed, tilt angle or None), crossfade partner, weight.
    Between base and tilt there is no crossfade: the head turns through eased in-between angles instead."""
    a, b, w = k4_pose(n)
    cell, eyes = k4_face(n)
    def key(ps, ang=None):
        return (ps, cell if ps != "paperup" else 0, bool(eyes and ps == "base"), ang)
    if w > 0 and {a, b} == {"base", "tilt"}:
        e = w * w * (3 - 2 * w)
        ang = round(TILT * (e if b == "tilt" else 1 - e), 3)
        return key("tiltA", ang), None, 0.0
    return key(a), (key(b) if w > 0 else None), w

def k4_variants(needed):
    """HD (2x) file for every plate variant in needed (k4_key). Pose plates (K4c-<pose>, k4_compose.py) are upscaled
    whole and put back on the upscaled K4c-base outside Papa's area (grown, soft), so the room is the very same pixels
    in every pose. A variant with a face patch (mouth/eyes, crop px -> plate px via face.json) or an in-between tilt is
    built at plate size, the region where it differs from its pose plate is upscaled alone and put back there only.
    Tilt: the patch goes on K4c-base and the head is then bent (k4_compose.make_tilt), so the mouth turns with it."""
    from scipy import ndimage
    sys.path.insert(0, str(PROJ / "video/tools"))
    from k4_compose import apply_affine, make_tilt
    head_b = np.load(K4_DIR / "base-headmask.npy")
    face = json.loads((K4_DIR / "face.json").read_text())
    poses = sorted({ps for _f, ps in K4_TIMELINE})
    plates = {ps: Image.open(K4_DIR / f"K4c-{ps}.png").convert("RGB") for ps in poses}
    arr = {ps: np.asarray(plates[ps]).astype(np.float32) for ps in poses}
    keys = {ps: hashlib.md5(plates[ps].tobytes()).hexdigest()[:8] for ps in poses}
    base_hd = upscale(plates["base"], f"K4c-base-{keys['base']}")
    B = np.asarray(Image.open(base_hd).convert("RGB")).astype(np.float32)
    def put_back(V, P, m, out):
        m = ndimage.binary_dilation(m, iterations=3).astype(np.float32)
        m = ndimage.gaussian_filter(np.asarray(Image.fromarray(m).resize(V.shape[1::-1], Image.BILINEAR)), 2.0)
        m = np.clip(m * 1.5, 0, 1)[..., None]
        Image.fromarray(np.clip(P + m * (V - P) + 0.5, 0, 255).astype(np.uint8)).save(out)
    hd = {"base": str(base_hd)}
    for ps in poses:
        if ps == "base": continue
        out = HD / f"K4c-{ps}-{keys[ps]}-steady.png"
        if not out.exists():
            V = np.asarray(Image.open(upscale(plates[ps], f"K4c-{ps}-{keys[ps]}")).convert("RGB")).astype(np.float32)
            put_back(V, B, np.asarray(Image.open(K4_DIR / f"K4c-{ps}-area.png")) > 0, out)
        hd[ps] = str(out)
    res = {}
    for k in sorted(needed, key=str):
        ps, cell, eyes, ang = k
        if ps in hd and not cell and not eyes and ang is None:
            res[k] = hd[ps]; continue
        src = "base" if ps in ("tilt", "tiltA") else ps
        im = arr[src].copy()
        for nm in ([f"mouth{cell}"] if cell else []) + (["eyes1"] if eyes else []):
            pt = np.asarray(Image.open(K4_DIR / f"{nm}.png").convert("RGBA")).astype(np.float32)
            wp = apply_affine(pt, np.array(face["base" if src == "base" else src], float), im.shape[:2])
            al = np.clip(wp[..., 3:] / 255.0, 0, 1)
            im = im * (1 - al) + wp[..., :3] * al
        if ps in ("tilt", "tiltA"):
            im = make_tilt(im, head_b, None if ps == "tilt" else ang)
        ref = "tilt" if ps == "tilt" else ("base" if ps == "tiltA" else ps)
        diff = np.abs(im - arr[ref]).max(2) > 0.5
        if not diff.any():
            res[k] = hd[ref]; continue
        ys, xs = np.nonzero(diff)
        x0, y0 = max(0, xs.min() - 24), max(0, ys.min() - 24)
        x1, y1 = min(im.shape[1], xs.max() + 25), min(im.shape[0], ys.max() + 25)
        reg = Image.fromarray(np.clip(im[y0:y1, x0:x1] + .5, 0, 255).astype(np.uint8))
        h = hashlib.md5(reg.tobytes()).hexdigest()[:8]
        dst = HD / f"K4c-{ps}-m{cell}{'-blink' if eyes else ''}{'' if ang is None else f'-a{ang}'}-{h}-steady.png"
        if not dst.exists():
            up = np.asarray(Image.open(upscale(reg, f"K4v-{h}")).convert("RGB")).astype(np.float32)
            P = np.asarray(Image.open(hd[ref]).convert("RGB")).astype(np.float32)
            V = P.copy(); V[2 * y0:2 * y1, 2 * x0:2 * x1] = up
            put_back(V, P, diff, dst)
        res[k] = str(dst)
    return res

K6_DIR = CACHE / "k6"                             # k6_matte / k6_faces / k6_compose output

def k6_variants(needed):
    """HD file for every plate variant in needed (k4_key). Body plates (k6_compose body-<pose>: K4c pose plate without
    the old head, room rebuilt; paperup = K4c-paperup) are upscaled whole, and every pose is put back on the upscaled
    base body outside Papa's changed area, so the room is the very same pixels in every pose. The K6 head (mouth cell,
    blink, tilt angle) is then composited at HD by k6_compose.compose_variant (tilt: base body, neck bent)."""
    from scipy import ndimage
    sys.path.insert(0, str(PROJ / "video/tools"))
    import k6_compose
    poses = sorted({ps for _f, ps in K4_TIMELINE})
    src = {ps: K6_DIR / f"body-{ps}.png" for ps in poses if ps != "tilt"}      # paperup: only paper and Papa on the base room
    plates = {ps: Image.open(p).convert("RGB") for ps, p in src.items()}
    keys = {ps: hashlib.md5(plates[ps].tobytes()).hexdigest()[:8] for ps in plates}
    base_hd = upscale(plates["base"], f"K6b-base-{keys['base']}")
    B = np.asarray(Image.open(base_hd).convert("RGB")).astype(np.float32)
    def put_back(V, P, m):
        m = ndimage.binary_dilation(m, iterations=3).astype(np.float32)
        m = ndimage.gaussian_filter(np.asarray(Image.fromarray(m).resize(V.shape[1::-1], Image.BILINEAR)), 2.0)
        m = np.clip(m * 1.5, 0, 1)[..., None]
        return P + m * (V - P)
    body = {"base": B}
    for ps in plates:
        if ps == "base": continue
        V = np.asarray(Image.open(upscale(plates[ps], f"K6b-{ps}-{keys[ps]}")).convert("RGB")).astype(np.float32)
        area = K6_DIR / "body-paperup-area.png" if ps == "paperup" else K4_DIR / f"K4c-{ps}-area.png"
        body[ps] = put_back(V, B, np.asarray(Image.open(area)) > 0)
    code = hashlib.md5((Path(k6_compose.__file__).read_bytes() + (K6_DIR / "K6-rgba.png").read_bytes()
                        + b"".join((K6_DIR / f"{n}.png").read_bytes() for n in ("mouth2", "mouth3", "mouth4", "mouth5", "eyes1"))
                        )).hexdigest()[:8]
    res = {}
    for k in sorted(needed, key=str):
        ps, cell, eyes, ang = k
        if ps == "paperup":
            dst = HD / f"K6v-paperup-{keys['paperup']}.png"
            if not dst.exists(): Image.fromarray(np.clip(body["paperup"] + .5, 0, 255).astype(np.uint8)).save(dst)
            res[k] = str(dst); continue
        a = TILT if ps == "tilt" else (ang if ps == "tiltA" else 0.0)
        bp = "base" if ps in ("tilt", "tiltA") else ps
        dst = HD / f"K6v-{bp}-m{cell}{'-blink' if eyes else ''}-a{a:.3f}-{keys[bp]}-{code}.png"
        if not dst.exists():
            out = k6_compose.compose_variant(body[bp], cell, bool(eyes), float(a), 2)
            Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(dst)
        res[k] = str(dst)
    return res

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
    ("11R", F_REACT, REACTION_PLATE, ("lock", 1.00, None),                                  None,          None),  # hero's reaction (R3-b patches); paper dip and Papa's "Aur..." heard over it
    (12, F_PAPA5, "F-v1.png", ("lock", 1.00, None),                                         "05-naam",     None),  # opens with the paper already down, in the pause before "aapka"
    (13, 562, "J-v1.png",  ("lock", 1.00, None),                                            "06-kya-papa", None),
    (14, 629, "J2-v1.png", ("lock", 1.00, None),                                            None,          None),
    (15, 653, K4_PLATE,    K4_CAM,                                                          None,          None),  # draft 9: K4 paper up (snap 21.742)
    (16, 670, K4_PLATE,    K4_CAM,                                                          "08-share-follow", None),  # paper down (22.312), K4 pose timeline
    (17, 869, K4_PLATE,    K4_CAM,                                                          None,          None),  # final snap 28.968: paper up to the end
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
SLIDES_D8 = {16: (6, 375, 1128, 4),  # paper drops to his lap (quartic ease-out: the sheet's bottom covers K-v3's lap paper,
                                  #   plate y 1150-1400, from the first frame); lands on the lap paper (top 1150)
          17: (2, 1150, 375, 1)}  # paper snaps up from the lap; frame 784 the sheet half way (bottom 1422, lap paper hidden)
SLIDES = {}                      # draft 9: the K4 paper snaps are hard cuts on the sound
SHOT10_NOFLAP = True             # Mummy's "bhaisaab!" is off screen over the hero: no flap (shot 10 has no beat)
HD_SCALE = {}                    # all plates Real-ESRGAN x2 (shot 5 is now a 1.8x crop: about 1 HD px per output px)
# Mouth states each plate can carry (draft 5). H-v2 is drawn with a dropped jaw (shock): never closed or half open,
# only open (m2) and wide (m3). J-v1 is drawn sighing with the jaw partly down: no closed m0, rests on m1.
MOUTH_MAP = {"H-v2.png": {0: 2, 1: 2, 2: 3, 3: 3},
             "J-v1.png": {0: 1}}
# Blink: (shot, first frame, frames, eyes-closed patch dir). F-v1's eyes closed by Codex, mouth patches pasted on top.
# Draft 7: a list. F-v1 blinks in the pause after "Aur" (17.67-17.94; mouth closed 527-536). K-v3 has no closed-eye
# patch (only blink/F-v1 exists), so the long ending hold has no blink.
# Draft 8: shot 12 starts at 537 (17.900), so the blink at 530 (pause after "Aur") is off screen: dropped. After "naam"
# (ends 18.71, frame 561) the shot has 1 frame left (cut 562 = 18.733): no room for a blink.
BLINKS = []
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
    if SHOTS[i][0] == "11R":                         # draft 8: reaction states come from react_state()
        return CTX["react"][react_state(round(t * FPS) - SHOTS[i][1])[0]]
    if beat is None: return variants[0]
    st0, st = CTX["states"][beat]
    f = round((t - st0) * FPS)
    k = st[f] if 0 <= f < len(st) else 0
    k = MOUTH_MAP.get(SHOTS[i][2], {}).get(k, k)
    for bi, (num, b0, bn, _e) in enumerate(BLINKS):
        if SHOTS[i][0] == num and b0 <= round(t * FPS) < b0 + bn:
            return CTX["blink"][bi][k]
    return variants[k]

def react_state(j):
    """(variant a, variant b, weight of b) for reaction frame j."""
    st = "base"
    for f, s in REACTION_TIMELINE:
        if j >= f and (SECOND_BLINK or not s.startswith("duck+")): st = s
    if ">" in st:
        ab, w = st.split("@"); a, b = ab.split(">")
        return a, b, float(w)
    return st, st, 0.0

def shot_pixels(i, t, n):
    plate, cam, g = SHOTS[i][2], SHOTS[i][3], SHOTS[i][5]
    if SHOTS[i][2] == K4_PLATE:                      # draft 9: pose crossfade of Papa's area (room pixels identical)
        ka, kb, w = k4_key(n)
        cm = camera(i, t)
        px = render_plate(CTX["k4"][ka], plate, *cm)
        if kb is not None and w > 0:
            px = px + np.float32(w) * (render_plate(CTX["k4"][kb], plate, *cm) - px)
        return grade(px, g)
    if SHOTS[i][0] == "11R":                         # locked camera; crossfade = a + w (b - a): exactly a outside the patch
        a, b, w = react_state(n - SHOTS[i][1])
        cm = camera(i, t)
        px = render_plate(CTX["react"][a], plate, *cm)
        if w > 0:
            px = px + np.float32(w) * (render_plate(CTX["react"][b], plate, *cm) - px)
        return grade(px, g)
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

def react_variants():
    """HD (2x) files for every reaction state. Each patch state is the plate with the patch(es) added (exact: R3-b's
    pixels outside each mask), upscaled, then put back on the upscaled base outside the patch area (support + 3 px,
    soft), so the room is the very same pixels in every frame of the shot (Real-ESRGAN's context cannot shift it)."""
    base_img = Image.open(ART / REACTION_PLATE).convert("RGB")
    base = np.asarray(base_img).astype(np.int16)
    hb = hashlib.md5((ART / REACTION_PLATE).read_bytes()).hexdigest()[:8]
    base_hd = upscale(base_img, f"{Path(REACTION_PLATE).stem}-{hb}")
    out = {"base": str(base_hd)}
    names = sorted({x for _f, s in REACTION_TIMELINE for x in s.split("@")[0].replace(">", "+").split("+")} - {"base"})
    states = sorted({x for _f, s in REACTION_TIMELINE for x in s.split("@")[0].split(">")} - {"base"})
    patch = {}
    for nm in names:
        f = ART / REACTION_DIR / f"{Path(REACTION_PLATE).stem}-{nm}.png"
        im = Image.open(f).convert("RGB")
        if im.size != base_img.size:
            sys.exit(f"{f.name} is {im.size}, {REACTION_PLATE} is {base_img.size}: must match")
        patch[nm] = np.asarray(im).astype(np.int16) - base
    B = None
    for st in states:
        parts = st.split("+")
        d = sum(patch[p] for p in parts)
        sup = [(patch[p] != 0).any(2) for p in parts]
        assert all(not (sup[x] & sup[y]).any() for x in range(len(sup)) for y in range(x + 1, len(sup))), st
        im = Image.fromarray(np.clip(base + d, 0, 255).astype(np.uint8))
        h = hashlib.md5(im.tobytes()).hexdigest()[:8]
        steady = HD / f"{Path(REACTION_PLATE).stem}-{st}-{h}-steady.png"
        if not steady.exists():
            hd = upscale(im, f"{Path(REACTION_PLATE).stem}-{st}-{h}")
            if B is None: B = np.asarray(Image.open(base_hd).convert("RGB")).astype(np.float32)
            V = np.asarray(Image.open(hd).convert("RGB")).astype(np.float32)
            from scipy import ndimage
            m = ndimage.binary_dilation((d != 0).any(2), iterations=3).astype(np.float32)
            m = ndimage.gaussian_filter(np.asarray(Image.fromarray(m).resize(V.shape[1::-1], Image.BILINEAR)), 2.0)
            m = np.clip(m * 1.5, 0, 1)[..., None]
            Image.fromarray(np.clip(B + m * (V - B) + 0.5, 0, 255).astype(np.uint8)).save(steady)
        out[st] = str(steady)
    return out

def init(ctx):
    CTX.update(ctx)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out/draft-10.mp4")
    ap.add_argument("--frames", default=None, help="a:b frame range (preview, no audio)")
    ap.add_argument("--still", nargs="*", type=float, help="write PNG stills at these times to video/build/stills-v10")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    args = ap.parse_args()
    assert Path(args.out).resolve() not in {(PROJ / f"out/draft-{k}.mp4").resolve() for k in (6, 7, 8, 9)}, "drafts 6 to 9 are kept"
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
    ctx["react"] = react_variants()
    ctx["states"]["08-share-follow"] = mouth_states("08-share-follow")
    init(ctx)
    k4_f0 = next(sh[1] for sh in SHOTS if sh[2] == K4_PLATE)
    needed = set()
    for n in range(k4_f0, NF):
        ka, kb, _w = k4_key(n); needed.add(ka)
        if kb: needed.add(kb)
    ctx["k4"] = k6_variants(needed)
    print(f"k4: {len(ctx['k4'])} plate variants, poses {[(f, p) for f, p in K4_TIMELINE]}", file=sys.stderr)
    ri = next(k for k, sh in enumerate(SHOTS) if sh[0] == "11R")
    rlen = SHOTS[ri + 1][1] - SHOTS[ri][1]
    assert all(f < rlen for f, _ in REACTION_TIMELINE), "reaction timeline runs past the cut"
    for f, st in REACTION_TIMELINE:
        if SECOND_BLINK or not st.startswith("duck+"):
            print(f"reaction: frame {SHOTS[ri][1] + f} ({(SHOTS[ri][1] + f) / FPS:.3f} s, +{f / FPS:.3f}) {st}", file=sys.stderr)
    if args.still:
        init(ctx); (CACHE / "stills-v10").mkdir(parents=True, exist_ok=True)
        for t in args.still:
            n = min(NF - 1, round(t * FPS))
            Image.frombytes("RGB", (W, H), frame_at(n)).save(CACHE / "stills-v10" / f"t{t:06.2f}.png")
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
