# Put one expression-test image on the main character lab page (Step 10 group "EXPR").
# Usage (repo root): python3 lab/expression-test/live.py <image.png|clip.mp4> <ID> <pass|fail|partial|pending> "note" [GROUP]
# GROUP: EXPR (default, Step 10) or WALK (Step 11).
# An MP4 is copied next to a poster jpg (its frame at 1 s) and shown as a video.
# Then republish the page with the new jpg, data.js and concepts.js.
import json, shutil, subprocess, sys, pathlib
from PIL import Image
L = pathlib.Path(__file__).resolve().parents[1] / "open-image/live"
src, id_, st, note = sys.argv[1:5]; G = sys.argv[5] if len(sys.argv) > 5 else "EXPR"
id_ = f"{G}-{id_}"
video = src.endswith(".mp4")
if video:
    shutil.copy(src, L / f"{id_}.mp4"); poster = L / f"_{id_}.png"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", src, "-frames:v", "1", str(poster)], check=True)
    src = str(poster)
im = Image.open(src).convert("RGB"); s = 1000 / max(im.size)
if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
im.save(L / f"{id_}.jpg", quality=82)
cj = L / "concepts.js"; c = json.loads(cj.read_text().split("=", 1)[1].rstrip().rstrip(";"))
GROUPS = {"WALK": {"name": "Step 11: walk test, no video model (live)",
                   "pitch": "Classic anime walk: a loop of full-body walk drawings held in place, the street slides past in layers, "
                            "the camera tilts from his chappals up to his face. LoRA v2 on the Mac. Every try shown.",
                   "mark": "Parked (not drawn).", "hair": "", "story": "Can he walk?", "rank": "step 11"}}
if G in GROUPS and G not in c:
    c = {G: GROUPS[G], **c}; cj.write_text("window.CONCEPTS=" + json.dumps(c) + ";")
if "EXPR" not in c:
    c = {"EXPR": {"name": "Step 10: expression test, local model only (live)",
                  "pitch": "30 s phone call 'Ten minute', six emotions (excited, confused, irritated, angry, hurt, resolve). "
                           "Base = LoRA v2 on the Mac; faces, mouths and blinks = FLUX.2-klein edits of the head only. Every try shown, failures too.",
                  "mark": "Parked (not drawn).", "hair": "", "story": "Can the local model act?", "rank": "step 10"}, **c}
    cj.write_text("window.CONCEPTS=" + json.dumps(c) + ";")
dp = L / "data.json"; d = json.loads(dp.read_text()) if dp.exists() else []
d = [x for x in d if x["id"] != id_] + [{"id": id_, "group": G, "status": st, "note": note, **({"video": True} if video else {})}]
dp.write_text(json.dumps(d, indent=1)); (L / "data.js").write_text("window.LIVE=" + json.dumps(d) + ";")
if video: pathlib.Path(src).unlink()
print(f"{id_}.jpg")
