# Walk test compositor: walk-cycle drawings held in place, the street slides past, the camera tilts feet -> face.
# Usage (repo root): python3 lab/walk-test/walk_compose.py <plan.json> <out.mp4>
# plan: {"fps": 30, "dur": 6.0, "frames": [cycle drawings, in order], "hold": 3 (video frames per drawing),
#        "cycle_px": ground travel per full cycle in drawing pixels, "bg": path, "bg_floor": road y in bg after scaling,
#        "cam": [[t, cy, h], ...] (window centre y and height in world px, eased between keys)}
# World = the 768x1344 drawing space. Paths are relative to lab/walk-test/.
import json, subprocess, sys, pathlib, tempfile
import numpy as np
from PIL import Image, ImageFilter
HERE = pathlib.Path(__file__).parent
W, H, OW, OH = 768, 1344, 1080, 1920

def cutout(p):
    """Remove the background: every light, colourless pixel connected to the picture edge (flat grey plus the floor
    shadow the model draws). His dark outlines stop the fill, so the white chappal soles stay."""
    from scipy import ndimage
    a = np.asarray(Image.open(HERE / p).convert("RGB")).astype(np.float32)
    mx, mn = a.max(2), a.min(2)
    light = (mx > 150) & ((mx - mn) < 22)
    lab, _ = ndimage.label(light)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); edge = edge[edge > 0]
    bgm = np.isin(lab, edge)
    m = (~bgm).astype(np.float32)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))) / 255.0
    sc, lift = 0.85, 70                       # smaller than the canvas and standing higher, so road shows under him
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((round(W * sc), round(H * sc)), Image.LANCZOS)
    mm = Image.fromarray((m * 255).astype(np.uint8)).resize(im.size, Image.LANCZOS)
    A = Image.new("RGB", (W, H)); M = Image.new("L", (W, H))
    ox, oy = (W - im.width) // 2, H - im.height - lift
    A.paste(im, (ox, oy)); M.paste(mm, (ox, oy))
    return np.asarray(A).astype(np.float32), (np.asarray(M) / 255.0)[..., None]

def ease(x): return x * x * (3 - 2 * x)

def main():
    plan = json.loads(pathlib.Path(sys.argv[1]).read_text()); out = sys.argv[2]; fps = plan["fps"]
    cyc = [cutout(p) for p in plan["frames"]]
    # line every drawing up on his torso (the pose frames drift sideways), then measure how far the planted front
    # foot moves per drawing: that is the speed the street must slide so the foot stays glued to the road
    rows, feet = slice(450, 750), slice(1150, 1275)
    cx = [float((m[rows, :, 0].sum(0) * np.arange(W)).sum() / m[rows, :, 0].sum()) for _, m in cyc]
    cyc = [(np.roll(a, round(W / 2 - c), 1), np.roll(m, round(W / 2 - c), 1)) for (a, m), c in zip(cyc, cx)]
    front = [int(np.argmax(m[feet, :, 0].max(0) > 0.5)) for _, m in cyc]
    steps = [b - a for a, b in zip(front, front[1:]) if b > a]
    if not plan.get("cycle_px"):
        plan["cycle_px"] = float(np.mean(steps)) * len(cyc) if steps else 300.0
    print("front foot x per drawing:", front, "-> ground px per cycle", round(plan["cycle_px"]))
    bg = Image.open(HERE / plan["bg"]).convert("RGB"); s = H / bg.height
    bg = np.asarray(bg.resize((round(bg.width * s), H), Image.LANCZOS)).astype(np.float32)
    bgw = bg.shape[1]; n = int(plan["dur"] * fps); per = len(cyc) * plan["hold"]
    speed = plan["cycle_px"] / per                                 # ground px per video frame
    feet_y = plan.get("feet_y", 1300)  # shadow line
    yy, xx = np.mgrid[0:H, 0:W]
    shadow = np.exp(-(((xx - W / 2) / 170) ** 2 + ((yy - feet_y) / 16) ** 2))[..., None] * 0.35
    tmp = pathlib.Path(tempfile.mkdtemp())
    for i in range(n):
        t = i / fps
        off = (plan.get("bg_start", 0) + i * speed) % (bgw - W)     # he walks left, so the street moves right
        x0 = int(bgw - W - off)
        world = bg[:, x0:x0 + W].copy()
        world = world * (1 - shadow)
        a, m = cyc[(i // plan["hold"]) % len(cyc)]
        world = world * (1 - m) + a * m
        keys = plan["cam"]; k = max(j for j in range(len(keys)) if keys[j][0] <= t) if t >= keys[0][0] else 0
        if k < len(keys) - 1:
            u = ease(min(1, (t - keys[k][0]) / (keys[k + 1][0] - keys[k][0])))
            cy = keys[k][1] + (keys[k + 1][1] - keys[k][1]) * u; h = keys[k][2] + (keys[k + 1][2] - keys[k][2]) * u
        else:
            cy, h = keys[-1][1], keys[-1][2]
        w = h * OW / OH; top = min(max(cy - h / 2, 0), H - h); left = (W - w) / 2
        im = Image.fromarray(world.clip(0, 255).astype(np.uint8)).crop((round(left), round(top), round(left + w), round(top + h)))
        im.resize((OW, OH), Image.LANCZOS).save(tmp / f"{i:05d}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(tmp / "%05d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", out], check=True)
    print("wrote", out, n, "frames")

main()
