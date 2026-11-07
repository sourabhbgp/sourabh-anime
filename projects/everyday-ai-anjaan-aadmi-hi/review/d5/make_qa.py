"""Draft 5 QA sheets from the rendered frames (/tmp/d5f/fNNNN.jpg, ffmpeg-extracted from out/draft-5.mp4).
Contact sheets at 2 fps; per talking shot a 5 fps strip cropped on the speaker's face (box.json mouth through the camera)."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "video"); import build_v3 as B
OUT = Path("review/d5/qa"); FR = Path("/tmp/d5f"); FPS = B.FPS
def frame(n): return Image.open(FR / f"f{n:04d}.jpg").convert("RGB")
def shot_of(n): return B.SHOTS[B.shot_index(n)][0]
# contact sheets, 2 fps, 12 per sheet
ns = list(range(0, B.NF, 15)); tw, th = 270, 480
for s in range(0, len(ns), 12):
    sheet = Image.new("RGB", (tw * 4, (th + 22) * 3), (40, 40, 40)); d = ImageDraw.Draw(sheet)
    for j, n in enumerate(ns[s:s + 12]):
        x, y = (j % 4) * tw, (j // 4) * (th + 22)
        sheet.paste(frame(n).resize((tw, th), Image.LANCZOS), (x, y + 22))
        d.text((x + 4, y + 5), f"{n / FPS:5.2f}s f{n} shot {shot_of(n)}", fill=(255, 255, 0))
    sheet.save(OUT / f"contact-{s // 12 + 1}.jpg", quality=90)
# speaker strips, 5 fps
WHO = {3: "Mummy", 7: "hero", 8: "Mummy", 9: "Mummy", 11: "Mummy", 12: "Papa", 13: "hero", 16: "Papa"}
report = []
for i, (num, f0, plate, cam, beat, g) in enumerate(B.SHOTS):
    if num not in WHO: continue
    f1 = B.SHOTS[i + 1][1] if i + 1 < len(B.SHOTS) else B.NF
    box = json.loads((B.ART / "mouths" / Path(plate).stem / "box.json").read_text())
    mx, my = box["box"][0] + box["mouth"][0], box["box"][1] + box["mouth"][1]
    picks = list(range(f0, f1, 6))
    if f1 - 1 not in picks: picks.append(f1 - 1)
    if num == 12: picks = sorted(set(picks) | set(range(455, 464)))          # the blink, every frame
    if num == 8: picks = list(range(f0, f1))                                   # "Arre!": every frame
    st0, sts = B.mouth_states(beat); mm = B.MOUTH_MAP.get(plate, {})
    def state(n):
        f = round((n / FPS - st0) * FPS); k = sts[f] if 0 <= f < len(sts) else 0
        return mm.get(k, k)
    diffs = []
    C = 340; cols = 6; rows = (len(picks) + cols - 1) // cols
    sheet = Image.new("RGB", (C * cols, (C + 22) * rows), (40, 40, 40)); d = ImageDraw.Draw(sheet)
    for j, n in enumerate(picks):
        k, left, top = B.camera(i, n / FPS)
        ox, oy = (mx - left) * k, (my - top) * k
        cx, cy = ox, oy - C * 0.3                       # mouth in the lower part of the crop, eyes above
        x0 = int(min(max(cx - C / 2, 0), B.W - C)); y0 = int(min(max(cy - C / 2, 0), B.H - C))
        assert x0 + 20 < ox < x0 + C - 20 and y0 + 20 < oy < y0 + C - 20, (num, n, ox, oy, x0, y0)
        crop = frame(n).crop((x0, y0, x0 + C, y0 + C))
        r = 22; mb = frame(n).crop((int(ox) - r, int(oy) - r, int(ox) + r, int(oy) + r))
        diffs.append((n, state(n), mb))
        x, y = (j % cols) * C, (j // cols) * (C + 22)
        sheet.paste(crop, (x, y + 22))
        blink = " blink" if B.BLINK and num == B.BLINK[0] and B.BLINK[1] <= n < B.BLINK[1] + B.BLINK[2] else ""
        d.text((x + 4, y + 5), f"{n / FPS:5.2f}s f{n} m{state(n)}{blink}", fill=(255, 255, 0))
    sheet.save(OUT / f"strip-shot{num:02d}-{Path(plate).stem}.jpg", quality=92)
    import numpy as np
    by = {}
    for n, k, mb in diffs: by.setdefault(k, np.asarray(mb).astype(float))
    ks = sorted(by); ch = [f"m{a}-m{b}:{np.abs(by[a] - by[b]).mean():.1f}" for a, b in zip(ks, ks[1:])]
    report.append(f"shot {num} {plate} {WHO[num]}: frames {f0}-{f1 - 1}, {len(picks)} crops, mouth at plate {mx:.0f},{my:.0f}; "
                  f"states shown {ks}; mouth-box change between states {' '.join(ch) or '-'}")
print("\n".join(report))
