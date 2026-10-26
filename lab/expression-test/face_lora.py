# Face redraw with the lead LoRA v2 (Z-Image img2img on the 1024 head crop). Identity comes from the LoRA, layout from
# the crop. Usage (repo root): python3 lab/expression-test/face_lora.py <src-face.png> <out.png> <seed> <strength> "<expression>"
import subprocess, sys, pathlib
from PIL import Image
src, out, seed, strength, expr = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
LORA = "brand/characters/lead/lora/v2/leadboy_v2_step2500.safetensors"
P = ("leadboy, close-up of his head and shoulders at a railway station at night, holding a phone to his ear, navy tee with "
     f"mustard yellow collar, {expr}. He is a 19-year-old young adult man, mature face, not a child. His right eye is honey "
     "gold and his left eye is dark brown. Normal flat teeth. Anime cel shading, no stickers, no text.")
big = out.with_suffix(".src1024.png")
Image.open(src).convert("RGB").resize((1024, 1024), Image.LANCZOS).save(big)
subprocess.run(["mflux-generate-z-image-turbo", "-m", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model", "z-image-turbo",
                "--lora", LORA, "1.0", "--image-path", str(big), "--image-strength", strength, "--seed", seed,
                "--width", "1024", "--height", "1024", "--prompt", P, "--output", str(out.with_suffix(".1024.png"))], check=True)
Image.open(out.with_suffix(".1024.png")).convert("RGB").resize((512, 512), Image.LANCZOS).save(out)
big.unlink(); print("done", out, flush=True)
