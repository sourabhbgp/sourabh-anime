"""S1-02n end plate (the look back, 2026-10-28): klein 4B + klein-v3 lead LoRA, full 1920 render from the board sketch,
master face, outfit 39. Usage: reveal_plate.py <out.png> [seed]"""
import re, subprocess, sys, time
from pathlib import Path
from PIL import Image
ROOT = Path("/Users/sourabh/Desktop/sourabh-anime"); F = ROOT / "projects/youtube-01-intro/final"
out, seed = Path(sys.argv[1]), (sys.argv[2] if len(sys.argv) > 2 else "5")
LORA = ROOT / "lab/lead-phase2/klein-v3-out/klein-v3/leadboy_klein-v3/leadboy_klein-v3.safetensors"
imgs = [F / "art/refs3/S1-02n-board.png", ROOT / "brand/characters/lead/master-face-phase2.png", ROOT / "lab/open-image/train/lead/data-v2/39.png"]
prompt = ("leadboy. Redraw image 1 as a clean, detailed, high quality anime film frame in colour. Keep image 1 exactly: same "
  "camera, same framing, same composition, same room, same poses. The young man in the left foreground, seen from behind at "
  "shoulder height, has turned his head back over his shoulder to look straight into the camera: three-quarter face, eyes on "
  "the camera, a small shy closed smile, head level, calm and honest, not smug. He looks exactly like the young man of image 2 "
  "(face, messy straight jet-black hair, honey gold right eye on the left of the picture, brown left eye) and wears the navy "
  "oversized t-shirt with mustard yellow crew collar and mustard sleeve cuffs of image 3. Beyond him in his bedroom the "
  "curly-haired teenage boy sits frozen at the desk in a black high-back office chair, head turned over his shoulder, mouth "
  "wide open shouting, black headphones, plain grey t-shirt, grey track pants with white side stripes. Time is frozen: "
  "everything except the young man is desaturated light grey; he alone is in full natural colour, lit like everything else; "
  "NO glow, NO halo. Crisp clean line art, cel shading, no text.")
while subprocess.run(["pgrep", "-f", "mflux-generate"], capture_output=True).stdout.strip(): time.sleep(15)
while int(re.search(r"(\d+)%", subprocess.run(["memory_pressure"], capture_output=True, text=True).stdout.splitlines()[-1]).group(1)) < 35: time.sleep(20)
raw = out.with_name(out.stem + "-raw.png")
r = subprocess.run(["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
    "--low-ram", "--steps", "4", "--lora-paths", str(LORA), "--lora-scales", "1.0", "--image-paths", *map(str, imgs),
    "--prompt", prompt, "--vae-tiling", "--vae-tile-size", "1024", "--width", "1920", "--height", "1088", "--seed", seed,
    "--output", str(raw)], capture_output=True, text=True)
if r.returncode: sys.exit("FAILED " + r.stderr[-400:])
Image.open(raw).convert("RGB").crop((0, 4, 1920, 1084)).save(out); raw.unlink(); print(out)
