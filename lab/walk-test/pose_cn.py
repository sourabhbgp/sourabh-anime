# Walk test: LoRA v2 + Z-Image Fun ControlNet (pose) on the Mac. The pose comes from a Muybridge 1887 walk frame
# (kept local, never published); the drawing is him in his outfit on flat grey.
# Usage (repo root): python3 lab/walk-test/pose_cn.py <frame.png> <out-name> <seed> [strength] [steps]
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent
frame, name, seed = sys.argv[1:4]
strength = sys.argv[4] if len(sys.argv) > 4 else "0.9"; steps = sys.argv[5] if len(sys.argv) > 5 else "16"
# models/zimg8-cn = symlinks: the cached 8-bit Z-Image base + controlnet/ holding the Fun Union 2.1 weights (local only)
LORA = "brand/characters/lead/lora/v2/leadboy_v2_step2500.safetensors"
P = ("leadboy, full body head to toe, side view, walking toward the left side of the picture, face turned three-quarters "
     "toward the viewer, wearing a navy oversized ringer t-shirt with mustard yellow collar and sleeve cuffs and black "
     "knee-length shorts, white rubber flip-flops with navy straps, relaxed calm face, plain flat light grey background. "
     "He is a 19-year-old young adult man, adult proportions, seven heads tall, mature face, not a child. His right eye is "
     "honey gold and his left eye is dark brown. Anime cel shading, no stickers, no text.")
subprocess.run(["mflux-generate-z-image-controlnet", "-m", str(HERE / "models/zimg8-cn"), "--base-model", "z-image-controlnet",
                "--lora", LORA, "1.0", "--no-bake-lora", "-q", "8", "--control", f"pose:{frame}:{strength}", "--steps", steps, "--seed", seed,
                "--width", "768", "--height", "1344", "--prompt", P, "--output", str(HERE / "art" / f"{name}.png")], check=True)
print("done", name, flush=True)
