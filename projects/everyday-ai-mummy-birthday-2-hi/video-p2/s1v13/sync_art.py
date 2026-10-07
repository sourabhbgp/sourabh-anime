# S1 v13 art sync: copies every NEW panel media/art/<name>-hd.png -> video/assets/img/p2/<name>.png and the sit-talk mouth
# set media/art/mouths/p2s1v13-sit-talk/mouth0..3.png -> video/assets/img/mouths/p2s1v13-sit-talk/, plus the two part 1 hook C
# rig files (hk-spoon, hk-open-hand) into video/assets/img/p1/. A panel whose art file is MISSING gets a labelled
# 1440 x 2560 placeholder under the final name (mouths: labelled squares), listed in video-p2/s1v13/placeholders.json.
# --placeholders forces placeholders for every new panel (test only). Copies are made on every run, so a redrawn panel
# needs no edit anywhere: re-run sync_render.sh.
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s1v13/sync_art.py [--placeholders]
import json, shutil, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P1 = ROOT.parent / "everyday-ai-mummy-birthday-hi"
ART = ROOT / "media/art"; IMG = ROOT / "video/assets/img"
FORCE_PH = "--placeholders" in sys.argv
NEW = {   # panel -> what it must show (placeholder label)
    "p2s1v13-room-wide": ["WIDE: whole room, moonlight band", "her small on the bed, face in the light"],
    "p2s1v13-window": ["the open window, moon, nobody", "light on bedside table + pillow"],
    "p2s1v13-bed-foot": ["LOW from the foot of the bed", "her small at the far end, eyes open"],
    "p2s1v13-bed-side": ["MEDIUM-WIDE lying, facing us", "very sad, eyes OPEN, door right"],
    "p2s1v13-bed-half": ["E1: bed-side, eyes HALF", "face-only edit"],
    "p2s1v13-bed-closed": ["E2: bed-side, eyes CLOSED", "face-only edit"],
    "p2s1v13-bed-wet": ["E3: eyes open, wet shine", "hands pull the blanket up"],
    "p2s1v13-bed-startle": ["E4: eyes snap wide to the RIGHT", "brows up, lips parted"],
    "p2s1v13-bed-startle-wet": ["B2: E4 face on the wet panel", "hands keep clutching the blanket"],
    "p2s1v13-door-dark": ["her POV: the shut door in the dark", "nobody, no light under it"],
    "p2s1v13-sit-talk": ["sat up, turned to the door (right)", "worried, TALKING, face upper third"],
}
MOUTH = "p2s1v13-sit-talk"
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
def font(n):
    try: return ImageFont.truetype(FONT, n)
    except OSError: return ImageFont.load_default()

def placeholder(name, what, out):
    W, H = 1440, 2560
    im = Image.new("RGB", (W, H), (24, 30, 58)); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.line([(x, 0), (x, H)], fill=(38, 46, 80), width=2)
    for y in range(0, H, 120): d.line([(0, y), (W, y)], fill=(38, 46, 80), width=2)
    d.rectangle([40, 40, W - 40, H - 40], outline=(255, 120, 120), width=10)
    d.text((W / 2, 300), "PLACEHOLDER", font=font(110), fill=(255, 120, 120), anchor="mm")
    d.text((W / 2, 440), name, font=font(80), fill=(240, 240, 255), anchor="mm")
    y = 2150
    for ln in what: d.text((W / 2, y), ln, font=font(50), fill=(200, 210, 240), anchor="mm"); y += 70
    im.save(out)

ph = []
(IMG / "p2").mkdir(parents=True, exist_ok=True)
for name, what in NEW.items():
    src, dst = ART / f"{name}-hd.png", IMG / "p2" / f"{name}.png"
    if src.exists() and not FORCE_PH:
        shutil.copy2(src, dst); print("art  ", name)
    else:
        placeholder(name, what, dst); ph.append(name); print("PLACEHOLDER", name)
md = IMG / "mouths" / MOUTH; md.mkdir(parents=True, exist_ok=True)
for k in range(4):
    src = ART / "mouths" / MOUTH / f"mouth{k}.png"
    if src.exists() and MOUTH not in ph:
        shutil.copy2(src, md / f"mouth{k}.png")
    else:   # labelled square so the flap timing shows on the placeholder
        im = Image.new("RGBA", (400, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle([60, 180, 340, 300], fill=(255, 200, 80, 230)); d.text((200, 240), f"mouth{k}", font=font(56), fill=(0, 0, 0, 255), anchor="mm")
        im.save(md / f"mouth{k}.png"); ph.append(f"{MOUTH}/mouth{k}") if f"{MOUTH}/mouth{k}" not in ph else None
# the rise-mid SLOT (draft4): copied when the art exists; no placeholder (make_s1v13.py fakes the rise with startle-wet + a lift)
if (ART / "p2s1v13-rise-mid-hd.png").exists(): shutil.copy2(ART / "p2s1v13-rise-mid-hd.png", IMG / "p2" / "p2s1v13-rise-mid.png"); print("art   p2s1v13-rise-mid")
else: print("slot  p2s1v13-rise-mid: no art yet (faked)")
for f in ("hk-spoon.png", "hk-open-hand.png"):   # part 1 hook C rig (additive copies)
    if not (IMG / "p1" / f).exists(): shutil.copy2(P1 / "video/assets/img/v9c" / f, IMG / "p1" / f); print("p1   ", f)
json.dump(ph, open(HERE / "placeholders.json", "w"), indent=1)
print("placeholders:", ph or "none")
