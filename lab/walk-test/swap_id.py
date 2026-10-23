# Walk test: keep the POSE of a pose-control frame (image 1), make the person our lead (image 2, pose-501) with klein.
# Usage (repo root): python3 lab/walk-test/swap_id.py <posed.png> <out-name> <seed>
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent
posed, name, seed = sys.argv[1:4]
P = ("Keep the exact body pose, leg positions, arm positions and size of the person in the first image. Replace who he is "
     "with the boy from the second image: his face, his short messy BLACK hair, his warm brown skin, his navy oversized "
     "ringer t-shirt with short sleeves and mustard yellow ribbed collar and cuffs (navy body, navy sleeves), black "
     "knee-length shorts, white flip-flops with navy straps. His two eyes are DIFFERENT colours: the eye on the picture "
     "left is bright honey GOLD, the eye on the picture right is dark BROWN. Flat anime cel shading like the second image, "
     "plain light grey background.")
subprocess.run(["mflux-generate-flux2-edit", "-m", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
                "--image-paths", posed, str(HERE / "art/pose-501.png"), "--prompt", P,
                "--width", "768", "--height", "1344", "--seed", seed, "--output", str(HERE / "art" / f"{name}.png")], check=True)
print("done", name, flush=True)
