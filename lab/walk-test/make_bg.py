# Walk test: wide street background (no people) for the sliding layer. Usage (repo root): python3 lab/walk-test/make_bg.py
import subprocess, pathlib
HERE = pathlib.Path(__file__).parent
P = ("anime background art, strict side view of a quiet Indian residential lane in the early evening, camera at waist "
     "height looking straight across the road, the flat grey road surface fills the bottom fifth of the picture and runs "
     "straight from left to right, behind it a low boundary wall with gates, potted plants, two-storey houses with "
     "balconies, an electric pole with wires, warm sky. No people, no vehicles, no text. Cel-shaded anime background, "
     "soft painted detail")
for seed in (701, 702):
    subprocess.run(["mflux-generate-z-image-turbo", "-m", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model", "z-image-turbo",
                    "--seed", str(seed), "--width", "2048", "--height", "896", "--prompt", P,
                    "--output", str(HERE / "art" / f"bg-{seed}.png")], check=True)
    print("done", seed, flush=True)
