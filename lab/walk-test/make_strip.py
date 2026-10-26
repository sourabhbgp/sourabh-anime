# Walk test step 2: the whole walk cycle in ONE image (4 poses side by side) so the drawings match each other.
# Usage (repo root): python3 lab/walk-test/make_strip.py
import subprocess, pathlib
HERE = pathlib.Path(__file__).parent
LORA = "brand/characters/lead/lora/v2/leadboy_v2_step2500.safetensors"
TAIL = ("He is a 19-year-old young adult man, adult proportions, seven heads tall, mature face, not a child. "
        "His right eye is honey gold and his left eye is dark brown. Anime cel shading, no stickers, no text, no numbers.")
P = ("leadboy, anime walk cycle animation sheet: the SAME boy drawn four times in a row, evenly spaced, all walking toward "
     "the left side of the picture in side view, head turned three-quarters toward the viewer, identical size and height. "
     "Pose 1 contact: front heel down, legs wide apart. Pose 2 down: front foot flat, knees bent, body lowest. "
     "Pose 3 passing: one leg straight under him, the other knee passing it, arms at his sides. "
     "Pose 4 up: pushing off the back toes, body highest. Same outfit in all four: navy oversized ringer t-shirt with "
     "mustard yellow collar and sleeve cuffs, black knee-length shorts, white flip-flops with navy straps. "
     "Plain flat light grey background, whole bodies visible")
for seed in (601, 602, 603):
    out = HERE / "art" / f"strip-{seed}.png"
    subprocess.run(["mflux-generate-z-image-turbo", "-m", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model", "z-image-turbo",
                    "--lora", LORA, "1.0", "--seed", str(seed), "--width", "1792", "--height", "1024",
                    "--prompt", f"{P}. {TAIL}", "--output", str(out)], check=True)
    print("done", out, flush=True)
