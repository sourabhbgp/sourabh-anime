# "Ten minute" v4 base frames: FLUX.2 klein 4B + lead LoRA klein-v1 on the Mac (no references).
# Usage (repo root): python3 lab/expression-test-v4/make_base.py
import subprocess, pathlib, time
HERE = pathlib.Path(__file__).parent
LORA = "lab/open-image/train/lead/klein-v1-out/klein-v1/leadboy_klein-v1/leadboy_klein-v1.safetensors"
EYES = "His two eyes are DIFFERENT colours: picture-left eye GOLD, picture-right eye dark BROWN."
TAIL = ("He is a 19-year-old young adult man, adult proportions, mature face, slim but grown-up build, not a child. "
        "Eyes completely dry, no tears. Normal flat teeth. Anime cel shading, no stickers, no text, no signs, no lettering.")
OUT = "wearing a navy oversized ringer t-shirt with mustard yellow collar and sleeve cuffs and black knee-length shorts"
P = (f"leadboy. {EYES} Knee-up shot from the front, he sits on a steel bench on an Indian railway station platform at night, {OUT}, "
     "holding a phone to his left ear with his left hand, two paper train tickets in his right hand resting on his knee, "
     "a packed black backpack on the bench beside him, warm yellow platform lamps, a blue train standing on the next track, "
     "pillars behind, he takes up only the lower middle half of the frame, the platform visible around him, "
     "happy excited smile, mouth closed, looking slightly off camera")
for seed in (11, 22, 33, 44):
    out = HERE / "art/base" / f"base-{seed}.png"
    t = time.time()
    subprocess.run(["mflux-generate-flux2", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
                    "--low-ram", "--steps", "4", "--lora", LORA, "1.0", "--seed", str(seed), "--width", "768", "--height", "1344",
                    "--prompt", f"{P}. {TAIL}", "--output", str(out)], check=True, capture_output=True)
    print("done", out.name, f"{time.time()-t:.0f}s", flush=True)
