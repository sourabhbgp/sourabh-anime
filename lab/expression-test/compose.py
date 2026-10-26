# Expression test compositor: base frame + key face + mouth and blink patches -> frames -> MP4 with the voice.
# Usage (repo root): python3 lab/expression-test/compose.py <plan.json> <out.mp4>
# plan: {"fps": 30, "push": [1.0, 1.06], "segments": [{"start", "end", "wav", "wav_start", "key", "mouths": [4 paths, state 0..3],
#        "eyes": [half, closed], "blinks": [t, ...], "fade": 0.12}]}   paths relative to lab/expression-test/
# Mouth state per frame comes from scripts/lipflap.py on the segment's wav. Patches are pasted only where the variant
# differs from the key (after a small shift search), inside a soft ellipse, so hair and background never flicker.
import json, subprocess, sys, pathlib, tempfile
import numpy as np
from PIL import Image, ImageFilter
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]
BASE, BOX, W, H = HERE / "art/base/base-202.png", (110, 90, 622, 602), 1080, 1920
MOUTH, EYES = (292, 348, 64, 44), (290, 266, 135, 46)   # ellipse centre x, y, radius x, y in face-crop pixels

def arr(p): return np.asarray(Image.open(HERE / p).convert("RGB")).astype(np.float32)

def ellipse(cx, cy, rx, ry, n=512):
    y, x = np.mgrid[0:n, 0:n]; d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
    return np.clip((1.3 - d) / 0.6, 0, 1)

def aligned(var, key, region):
    """Shift var (+-6 px) to best match key outside the edited region."""
    best, out = None, var
    keep = 1 - np.clip(region * 3, 0, 1)
    for dy in range(-6, 7, 2):
        for dx in range(-6, 7, 2):
            v = np.roll(var, (dy, dx), (0, 1)); e = (np.abs(v - key).mean(2) * keep)[60:450, 60:450].mean()
            if best is None or e < best: best, out = e, v
    return out

def patch(var, key, ell):
    v = aligned(var, key, ell)
    diff = np.abs(v - key).mean(2)
    m = np.clip((diff - 10) / 25, 0, 1)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(5))) / 255.0
    m = (m * ell)[..., None]
    return v, m

def main():
    plan = json.loads(pathlib.Path(sys.argv[1]).read_text()); out = pathlib.Path(sys.argv[2]); fps = plan["fps"]
    base = np.asarray(Image.open(BASE).convert("RGB")).astype(np.float32)
    y, x = np.mgrid[0:512, 0:512]; f = 48                    # head square, feathered 48 px at the edges
    sq = np.clip(np.minimum(np.minimum(x, y), np.minimum(511 - x, 511 - y)) / f, 0, 1)[..., None] ** 2
    total = max(s["end"] for s in plan["segments"]); n = int(round(total * fps))
    tmp = pathlib.Path(tempfile.mkdtemp())
    segs = []
    for s in plan["segments"]:
        key = arr(s["key"]); me, ee = ellipse(*MOUTH), ellipse(*EYES)
        mouths = [patch(arr(p), key, me) if p != s["key"] else (key, np.zeros((512, 512, 1))) for p in s["mouths"]]
        eyes = [patch(arr(p), key, ee) for p in s.get("eyes", [])]
        st = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(HERE / s["wav"]), str(fps)],
                                       capture_output=True, text=True, check=True).stdout)["states"]
        segs.append((s, key, mouths, eyes, st))
    def face_at(seg, t):
        s, key, mouths, eyes, st = seg
        face = key.copy(); k = int((t - s.get("wav_start", s["start"])) * fps)
        ms = st[k] if 0 <= k < len(st) else 0
        v, m = mouths[ms]; face = face * (1 - m) + v * m
        seq = [0, 1, 1, 0] if len(eyes) > 1 else [0, 0, 0, 0]   # half, closed, closed, half; or closed only (4 frames, covers a blink-cut)
        for b in s.get("blinks", []):
            j = int((t - b) * fps)
            if 0 <= j < len(seq) and eyes:
                v, m = eyes[seq[j]]; face = face * (1 - m) + v * m
        return face
    for i in range(n):
        t = i / fps
        si = next((j for j, x in enumerate(segs) if x[0]["start"] <= t < x[0]["end"]), len(segs) - 1)
        face = face_at(segs[si], t)
        fade = segs[si][0].get("fade", 0.0)                  # dissolve from the previous key face
        if si and fade and t - segs[si][0]["start"] < fade:
            a = (t - segs[si][0]["start"]) / fade; a = a * a * (3 - 2 * a)
            face = face_at(segs[si - 1], t) * (1 - a) + face * a
        frame = base.copy(); x0, y0 = BOX[0], BOX[1]
        frame[y0:y0 + 512, x0:x0 + 512] = frame[y0:y0 + 512, x0:x0 + 512] * (1 - sq) + face * sq
        z = plan["push"][0] + (plan["push"][1] - plan["push"][0]) * (t / total)
        sc = max(W / 768, H / 1344) * z; im = Image.fromarray(frame.clip(0, 255).astype(np.uint8))
        im = im.resize((round(768 * sc), round(1344 * sc)), Image.LANCZOS)
        cx, cy = im.width / 2, im.height * 0.42
        l, tp = int(min(max(cx - W / 2, 0), im.width - W)), int(min(max(cy - H / 2, 0), im.height - H))
        im.crop((l, tp, l + W, tp + H)).save(tmp / f"{i:05d}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(tmp / "%05d.png"),
                    "-i", str(HERE / plan["audio"]), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)], check=True)
    print("wrote", out, n, "frames")

main()
