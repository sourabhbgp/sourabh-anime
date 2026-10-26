"""Add or update one image on the live review page: python3 live_add.py ID STATUS "note" [concept]
STATUS: pass | fail | partial | pending. Writes live/<ID>.jpg, live/data.json and live/data.js."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(HERE, "live")
id_, st, note = sys.argv[1], sys.argv[2], sys.argv[3]
group = sys.argv[4] if len(sys.argv) > 4 else id_.split("-")[1]
src = os.path.join(HERE, "out", id_ + ".png")
im = Image.open(src).convert("RGB"); s = 1000 / max(im.size)
if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
im.save(os.path.join(L, id_ + ".jpg"), quality=82)
dp = os.path.join(L, "data.json"); d = json.load(open(dp)) if os.path.exists(dp) else []
d = [x for x in d if x["id"] != id_] + [{"id": id_, "group": group, "status": st, "note": note}]
json.dump(d, open(dp, "w"), indent=1)
open(os.path.join(L, "data.js"), "w").write("window.LIVE=" + json.dumps(d) + ";")
print(id_ + ".jpg")
