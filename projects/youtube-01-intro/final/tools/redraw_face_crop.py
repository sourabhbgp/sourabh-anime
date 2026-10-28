"""Redraw the hero in one area of a frame at high resolution with the klein-v3 lead LoRA, then put it back feathered
(a wide shot's small face comes out off-model; the crop gives the model 4x the pixels for his face).
Usage: redraw_face_crop.py <in.png> <out.png> x0 y0 size [seed]"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
ROOT = Path("/Users/sourabh/Desktop/sourabh-anime")
src, out, x0, y0, size = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
seed = sys.argv[6] if len(sys.argv) > 6 else "5"
im = Image.open(src).convert("RGB")
crop = im.crop((x0, y0, x0 + size, y0 + size))
tmp = Path(out).with_name(Path(out).stem + "-crop.png"); crop.resize((1024, 1024), Image.LANCZOS).save(tmp)
raw = tmp.with_name(tmp.stem + "-raw.png")
prompt = ("leadboy. Keep image 1 exactly: same framing, same pose, same doorway, same light and colours; only redraw the young "
          "man's face clean and detailed so it looks exactly like the young man of image 2: messy straight black hair, honey "
          "gold right eye on the left of the picture, brown left eye, calm small smile, no glasses. Same navy t-shirt with "
          "mustard collar. Crisp clean line art, cel shading.")
r = subprocess.run(["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
                    "--low-ram", "--steps", "4", "--lora-paths", str(ROOT / "lab/lead-phase2/klein-v3-out/klein-v3/leadboy_klein-v3/leadboy_klein-v3.safetensors"),
                    "--lora-scales", "1.0", "--image-paths", str(tmp), str(ROOT / "brand/characters/lead/master-face-phase2.png"),
                    "--prompt", prompt, "--width", "1024", "--height", "1024", "--seed", seed, "--output", str(raw)], capture_output=True, text=True)
if r.returncode:
    sys.exit("FAILED " + r.stderr[-300:])
new = Image.open(raw).convert("RGB").resize((size, size), Image.LANCZOS)
m = Image.new("L", (size, size), 0); f = size // 8
ImageDraw.Draw(m).rectangle((f, f, size - f, size - f), fill=255); m = m.filter(ImageFilter.GaussianBlur(f / 2))
im.paste(new, (x0, y0), m); im.save(out); raw.unlink(); tmp.unlink()
print("ok", out)
