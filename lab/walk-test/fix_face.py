# Walk test: last pass on a walk frame, fixing eye colours and skin tone with klein (whole drawing, pose untouched).
# Usage (repo root): python3 lab/walk-test/fix_face.py <in.png> <out-name> <seed>
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent
src, name, seed = sys.argv[1:4]
P = ("His two eyes are DIFFERENT colours: the eye on the picture left is bright honey GOLD (#EAA81A), the eye on the "
     "picture right is dark BROWN (#663928). Change ONLY his eye colours and make his skin a lighter warm brown (#D69467) "
     "everywhere: face, arms, legs. Keep the pose, the outfit, the hair, the face shape and the background exactly the same.")
subprocess.run(["mflux-generate-flux2-edit", "-m", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
                "--image-paths", src, "--prompt", P, "--width", "768", "--height", "1344", "--seed", seed,
                "--output", str(HERE / "art" / f"{name}.png")], check=True)
print("done", name, flush=True)
