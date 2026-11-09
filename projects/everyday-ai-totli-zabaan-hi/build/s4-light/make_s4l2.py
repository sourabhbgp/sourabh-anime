"""Reel eight Scene 4 light, S4L-v2 = S4L-v1 (make_s4l1.py, imported unchanged) with the creator's two notes (2026-11-09):
1. Shot 13 swallow: the first-round close swallow. SWALLOW-A (tablet at her lips, eyes shut) is the base; the hand comes down in two
   in-place edits (SWA-1 collarbone, SWA-2 on the blanket, hand region only), then the head goes back on the swallow sound:
   SWB-MID (3 frames) and SWALLOW-B (whole drawings, a cut on the head's move).
2. Shot 14 cry: a new close in the Scene 8 tear angle (CRY2-BASE, dry, helpless). One base, layers per region from in-place edits:
   eyes slowly fill (WET 12 f dissolve during the first stutters, WELL 12 f on "bai.. bai.."), the small tears roll during
   "Be...ta" (ROLL eyes 12 f, then each tear line revealed top to bottom over 1.3 s), lids half (10 f) and closed (10 f);
   mouths on hard switches from the same syllable map; one blink before (25.1) and one in the silence (905).
Audio: audio-s4-light/mix-S4-L2.wav (S4-L1 with a smaller, softer sob at 26.0).
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s4-light/make_s4l2.py [frames...]"""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s4l1 as m
P, PR, FPS, W, HH, N = m.P, m.PR, m.FPS, m.W, m.HH, m.N
fr, ease, cam, timeline, view, img = m.fr, m.ease, m.cam, m.timeline, m.view, m.img
AUD = f"{P}/audio-s4-light/mix-S4-L2.wav"

# ---------------- shot 13: the close swallow
m.S[13] = (fr(22.1), "13 close swallow", timeline([(fr(22.8), "SWW_1", 0), (fr(22.93), "SWW_2", 0), (fr(23.13), "SWW_SWB-MID", 0),
                                                    (fr(23.23), "SWW_SWALLOW-B", 0)], "SWALLOW-A"), cam(21.9, 24.7, 1.00, 1.05, (.45, .42), (.45, .38)))

# ---------------- shot 14: the new cry close
def A_(n): return cv2.imread(f"{PR}/masks/{n}.png", 0).astype(np.float32)[..., None] / 255
AE, AM, AT = A_("C2_eyes"), A_("C2_mouth"), A_("C2_tear")
BASE = img("CRY2-BASE")
EYE_EV = [(fr(27.4), "WET", 12), (fr(29.0), "WELL", 12), (fr(32.9), "ROLL", 12), (fr(35.0), "HALF", 4), (fr(35.45), "CLOSED", 4)]
BLINKS = [fr(25.1), 905]
TEAR0, TEAR1, Y0, Y1 = 33.3, 34.6, 630, 890            # the tear lines run down the cheeks between these times (front y)
eye_tl = timeline(EYE_EV, "BASE")
mouth_tl = timeline([(f, s, 0) for f, s in m.MOUTH], "REST")
def eyes_at(f):
    for b in BLINKS:
        if f in (b, b + 3): return [(1.0, "HALF")]
        if f in (b + 1, b + 2): return [(1.0, "CLOSED")]
    return eye_tl(f)
YY = np.arange(1672, dtype=np.float32)[:, None, None]   # source plate rows
def cry2_plate(f):
    t = f / FPS
    E = sum(w * (BASE if n == "BASE" else img(f"C2E_{n}")) for w, n in eyes_at(f))
    out = BASE * (1 - AE) + E * AE
    ms = mouth_tl(f)[0][1]
    if ms != "REST": out = out * (1 - AM) + img(f"C2M_{ms}") * AM
    if t >= TEAR0:
        yf = Y0 + (Y1 - Y0) * ease((t - TEAR0) / (TEAR1 - TEAR0))
        r = np.clip((yf - YY) / 30.0, 0, 1); a = AT * r
        out = out * (1 - a) + img("C2T_ROLL") * a
    return out
CRY_CAM = cam(24.3, 36.6, 1.00, 1.045, (.5, .42), (.5, .4))
m.S[14] = (fr(24.5), "14 the cry (new close)", lambda f: [(1.0, "CRY2")], CRY_CAM)

_render = m.render_shot
def render_shot(k, f):
    if k == 14:
        z, cx, cy = CRY_CAM(f / FPS); return view(cry2_plate(f), z, cx, cy)
    return _render(k, f)
m.render_shot = render_shot

def shot_table():
    d = m.shot_table()
    for r in d["shots"]:
        if r["shot"].startswith("14"):
            r["plates"] = [["eyes", [[round(f / FPS, 3), n, x] for f, n, x in EYE_EV]], ["blinks", [round(b / FPS, 3) for b in BLINKS]],
                           ["tears roll", [TEAR0, TEAR1]], ["mouths", "MOUTH map, CRY2 mouth edits"]]
    return d

if __name__ == "__main__":
    R = f"{P}/render/s4-light"; out = f"{R}/S4L-v2.mp4"
    json.dump(shot_table(), open(f"{R}/S4L-v2-shots.json", "w"), indent=1)
    only = [int(a) for a in sys.argv[1:]]
    if only:
        for f in only: cv2.imwrite(f"{R}/dbg_{f:04d}.png", np.clip(m.frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", AUD, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "320k", "-t", str(m.DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(m.frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 200 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
