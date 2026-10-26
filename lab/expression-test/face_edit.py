# Local face edits for the expression test (FLUX.2-klein on the Mac). The head box of the base is cut, upscaled to
# 1024, edited, and scaled back (mflux never overwrites: the input and output names must differ); only the face is pasted later (compose.py), so the platform never redraws.
# Usage (repo root): python3 lab/expression-test/face_edit.py <src-face.png> <out.png> <seed> "<change>"
#   python3 lab/expression-test/face_edit.py crop   (writes art/face/base-face.png from the chosen base)
import subprocess, sys, pathlib
from PIL import Image
HERE = pathlib.Path(__file__).parent
BASE, BOX = HERE / "art/base/base-202.png", (110, 90, 622, 602)   # 512 px head box in base pixels
KEEP = ("Same anime boy, same drawing style and line weight, same messy black hair, same warm brown skin, "
        "same phone held to his ear, same lighting and background. His right eye (on the picture left) stays honey "
        "gold and his left eye (on the picture right) stays dark brown. Normal flat teeth. "
        "Keep everything else exactly identical. ")
if sys.argv[1] == "crop":
    Image.open(BASE).convert("RGB").crop(BOX).save(HERE / "art/face/base-face.png"); sys.exit()
src, out, seed, change = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3], sys.argv[4]
big = out.with_suffix(".1024.png")
Image.open(src).convert("RGB").resize((1024, 1024), Image.LANCZOS).save(big)
subprocess.run(["mflux-generate-flux2-edit", "-m", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
                "--image-paths", str(big), "--prompt", change + " " + KEEP, "--width", "1024", "--height", "1024",
                "--seed", seed, "--output", str(out.with_suffix(".edit1024.png"))], check=True)
Image.open(out.with_suffix(".edit1024.png")).convert("RGB").resize((512, 512), Image.LANCZOS).save(out)
print("done", out, flush=True)
