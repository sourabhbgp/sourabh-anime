"""S1-01f: the local model keeps dropping the pot's left handle. Targeted klein 4B edit of the best try (image 1) with
S1-01e (image 2, same pot, handle drawn) as the reference. Usage: fix_handle.py <in.png> <ref.png> <out.png> [seed]"""
import subprocess, sys
from PIL import Image
src, ref, out = sys.argv[1:4]  # ref "-" = text only (a reference image made the model copy its spoon too)
seed = sys.argv[4] if len(sys.argv) > 4 else "5"
raw = out.replace(".png", "-raw.png")
prompt = ("Keep image 1 exactly: same drawing, same camera, same framing, same hand, same spoon, same drops, same light. "
          "Change ONE thing: add the round steel loop handle on the LEFT side of the steel pot, a thick bent steel rod handle "
          "like on a steel cooking pot, sticking out from the pot's left rim. Only ONE spoon in the picture (the one falling at the front). Nothing else changes.")
r = subprocess.run(["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
                    "--low-ram", "--steps", "4", "--vae-tiling", "--vae-tile-size", "1024", "--image-paths", src, *([] if ref == "-" else [ref]),
                    "--prompt", prompt, "--width", "1920", "--height", "1088", "--seed", seed, "--output", raw], capture_output=True, text=True)
if r.returncode:
    sys.exit("FAILED " + r.stderr[-400:])
Image.open(raw).crop((0, 4, 1920, 1084)).save(out)
import os; os.remove(raw)
print("ok", out)
