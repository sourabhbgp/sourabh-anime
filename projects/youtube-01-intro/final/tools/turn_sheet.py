"""Turn-sheet test (2026-10-28): can klein draw 6 close consecutive head-turn frames in ONE image (3x2 grid)?
Images: S1-02n (end), S1-02m (start), master face. LoRA on. Usage: turn_sheet.py <out.png> <seed> [W H]"""
import re, subprocess, sys, time
from pathlib import Path
ROOT = Path("/Users/sourabh/Desktop/sourabh-anime"); F = ROOT / "projects/youtube-01-intro/final"
out, seed = Path(sys.argv[1]), sys.argv[2]
W, H = (sys.argv[3], sys.argv[4]) if len(sys.argv) > 4 else ("1920", "1088")
LORA = ROOT / "lab/lead-phase2/klein-v3-out/klein-v3/leadboy_klein-v3/leadboy_klein-v3.safetensors"
imgs = [F / "art/graded3/S1-02n.png", F / "art/graded3/S1-02m.png", ROOT / "brand/characters/lead/master-face-phase2.png"]
prompt = ("leadboy. ONE image: a 3x2 grid of 6 equal panels, 3 panels in the top row and 3 in the bottom row, thin white "
          "gutters, read left to right, top row first. Every panel is the same shot of the same young man in the same grey "
          "bedroom as image 1, same camera, same framing, same size, same light; his shoulders and navy t-shirt with mustard "
          "collar identical in every panel. Only his head turns, a small even step per panel: panel 1 facing away, the back "
          "of his head, exactly like image 2 (0 degrees); panel 2 turned 30 degrees, ear and cheek edge; panel 3 60 degrees, "
          "lost profile; panel 4 90 degrees, side profile; panel 5 120 degrees, three-quarter, eyes to the side; panel 6 150 "
          "degrees, looking back over his right shoulder straight at the camera with a small shy smile, exactly like image 1. "
          "His face is the young man of image 3: messy jet-black hair, honey gold right eye on the left of the picture, brown "
          "left eye. Everything except him is light neutral grey, he alone is in colour. Crisp clean anime line art, cel "
          "shading, no text, no numbers.")
while subprocess.run(["pgrep", "-f", "mflux-generate"], capture_output=True).stdout.strip():
    time.sleep(15)
while int(re.search(r"(\d+)%", subprocess.run(["memory_pressure"], capture_output=True, text=True).stdout.splitlines()[-1]).group(1)) < 35:
    time.sleep(20)
r = subprocess.run(["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model",
                    "flux2-klein-4b", "--low-ram", "--steps", "4", "--lora-paths", str(LORA), "--lora-scales", "1.0",
                    "--image-paths", *map(str, imgs), "--prompt", prompt, "--vae-tiling", "--vae-tile-size", "1024",
                    "--width", W, "--height", H, "--seed", seed, "--output", str(out)], capture_output=True, text=True)
print(out if not r.returncode else "FAILED " + r.stderr[-300:], flush=True)
