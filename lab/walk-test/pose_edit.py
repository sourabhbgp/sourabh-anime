# Walk test fallback: klein edits of the contact pose (pose-501) into the other walk phases. Whole drawing swaps,
# nothing is warped. Usage (repo root): python3 lab/walk-test/pose_edit.py <out-name> <seed> "<pose>"
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent
name, seed, pose = sys.argv[1:4]
KEEP = ("His two eyes are DIFFERENT colours: the eye on the picture left is bright honey GOLD, the eye on the picture right "
        "is dark BROWN. Same boy, same face turned three-quarters to the viewer, same hair, same navy ringer tee with mustard "
        "collar and cuffs, same black shorts, same white flip-flops with navy straps, same size and same position of his "
        "head in the picture, same plain light grey background. Side view, walking toward the picture left. ")
subprocess.run(["mflux-generate-flux2-edit", "-m", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
                "--image-paths", str(HERE / "art/pose-501.png"), "--prompt", "Change ONLY his legs and arms: " + pose + " " + KEEP,
                "--width", "768", "--height", "1344", "--seed", seed, "--output", str(HERE / "art" / f"{name}.png")], check=True)
print("done", name, flush=True)
