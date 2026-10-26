# Base frame candidates for the expression test: lead LoRA v2 (step 2500) on the Mac.
# Usage (repo root): python3 lab/expression-test/make_base.py
import subprocess, pathlib
HERE = pathlib.Path(__file__).parent
LORA = "brand/characters/lead/lora/v2/leadboy_v2_step2500.safetensors"
TAIL = ("He is a 19-year-old young adult man, adult proportions, mature face, slim but grown-up build, not a child. "
        "His right eye is honey gold and his left eye is dark brown. Normal flat teeth. Anime cel shading, no stickers, no text.")
OUT = "wearing a navy oversized ringer t-shirt with mustard yellow collar and sleeve cuffs and black knee-length shorts"
P = (f"leadboy, knee-up shot from the front, sitting on a steel bench on an Indian railway station platform at night, {OUT}, "
     "holding a phone to his left ear with his left hand, two paper train tickets in his right hand resting on his knee, "
     "a packed backpack on the bench beside him, warm yellow platform lights, a blue train on the next track, "
     "pillars and a station sign far behind, he takes up only the lower middle half of the frame, "
     "happy excited smile, mouth closed, looking slightly off camera")
for seed in (101, 202, 303, 404):
    out = HERE / "art/base" / f"base-{seed}.png"
    subprocess.run(["mflux-generate-z-image-turbo", "-m", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model", "z-image-turbo",
                    "--lora", LORA, "1.0", "--seed", str(seed), "--width", "768", "--height", "1344",
                    "--prompt", f"{P}. {TAIL}", "--output", str(out)], check=True)
    print("done", out, flush=True)
