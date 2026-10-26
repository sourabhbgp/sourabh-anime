# Decode a chrome-devtools download (dl.json) into v2-new/<name>.png. Usage: python3 dl.py NAME
import json, base64, sys, os
H = os.path.dirname(os.path.abspath(__file__)); p = os.path.join(H, "dl.json")
d = json.load(open(p)); d = d.get("result", d)
if "err" in d: sys.exit("ERR " + d["err"])
out = os.path.join(H, "v2-new", sys.argv[1] + ".png")
open(out, "wb").write(base64.b64decode(d["data"])); os.remove(p)
print(out, d["w"], d["h"])
