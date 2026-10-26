# Walk test step 1: one full-body side-view walk pose (LoRA v2 on the Mac), flat background for a clean cutout.
# Usage (repo root): python3 lab/walk-test/make_pose.py
import subprocess, pathlib
HERE = pathlib.Path(__file__).parent
LORA = "brand/characters/lead/lora/v2/leadboy_v2_step2500.safetensors"
TAIL = ("He is a 19-year-old young adult man, adult proportions, seven heads tall, mature face, slim but grown-up build, "
        "not a child. His right eye is honey gold and his left eye is dark brown. Anime cel shading, no stickers, no text.")
P = ("leadboy, full body head to toe, strict side view profile, walking toward the right side of the picture, mid-stride "
     "contact pose: front heel touching the ground, back foot on its toes, arms swinging opposite to the legs, "
     "wearing a navy oversized ringer t-shirt with mustard yellow collar and sleeve cuffs and black knee-length shorts, "
     "white rubber flip-flops with navy straps, relaxed calm face, plain flat light grey background, no floor details, "
     "whole body visible with space above the head and below the feet")
for seed in (501, 502):
    out = HERE / "art" / f"pose-{seed}.png"
    subprocess.run(["mflux-generate-z-image-turbo", "-m", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model", "z-image-turbo",
                    "--lora", LORA, "1.0", "--seed", str(seed), "--width", "768", "--height", "1344",
                    "--prompt", f"{P}. {TAIL}", "--output", str(out)], check=True)
    print("done", out, flush=True)
