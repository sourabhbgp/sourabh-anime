"""S1-02f redraw with correct depth (Sourabh 2026-10-28: "theater screen"): over his shoulder onto Mummy at the stove,
his head big and near, hers smaller and 1 to 1.5 m away. Image 1 = layout (S1-02l kitchen: her at the stove, tall pot),
image 2 = her approved sad face (current S1-02f crop), image 3 = his outfit. Usage: f_plate.py <out.png> [seed]"""
import re, subprocess, sys, time
from pathlib import Path
from PIL import Image
ROOT = Path("/Users/sourabh/Desktop/sourabh-anime"); F = ROOT / "projects/youtube-01-intro/final"
out, seed = Path(sys.argv[1]), (sys.argv[2] if len(sys.argv) > 2 else "5")
imgs = [F / "art/graded3/S1-02l.png", F / "art/refs3/mummy-face-f.png", ROOT / "lab/open-image/train/lead/data-v2/39.png"]
prompt = ("Anime film frame, over-the-shoulder shot in the same kitchen as image 1, at head height. FOREGROUND, nearest the "
  "camera: the back of a young man's head and his shoulder, BIG, soft and out of focus, cut by the left edge and the bottom "
  "edge of the picture, seen from directly behind: messy jet-black hair, no face, no ear front, a mustard yellow crew-neck "
  "collar and a navy t-shirt as in image 3, in full natural colour. MID-GROUND, about a metre and a half beyond him, in sharp "
  "focus: the Indian mother of image 2 standing at the black gas stove, seen three-quarter from the side, her head clearly "
  "SMALLER than his head (about half its size on screen), head bowed, the exact face of image 2: extremely sad, brows up and "
  "together, eyes looking down, mouth corners down, NO tears, dry cheeks; hair in a low bun, bindi, a saree blouse with "
  "short sleeves and the saree pallu over her shoulder; her right hand open just above the tall steel stock pot with loop "
  "handles on the stove. The kitchen around her: tiled wall, counter, shelf. Everything except the young man is light "
  "neutral grey, black and white; he alone is in colour. No glow, no halo. Crisp clean line art, cel shading, no text.")
while subprocess.run(["pgrep", "-f", "mflux-generate"], capture_output=True).stdout.strip(): time.sleep(15)
while int(re.search(r"(\d+)%", subprocess.run(["memory_pressure"], capture_output=True, text=True).stdout.splitlines()[-1]).group(1)) < 35: time.sleep(20)
raw = out.with_name(out.stem + "-raw.png")
r = subprocess.run(["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
    "--low-ram", "--steps", "4", "--image-paths", *map(str, imgs), "--prompt", prompt, "--vae-tiling", "--vae-tile-size", "1024",
    "--width", "1920", "--height", "1088", "--seed", seed, "--output", str(raw)], capture_output=True, text=True)
if r.returncode: sys.exit("FAILED " + r.stderr[-400:])
Image.open(raw).convert("RGB").crop((0, 4, 1920, 1084)).save(out); raw.unlink(); print(out)
