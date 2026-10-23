# Walk test: klein with two references, him (pose-501) + a grey mannequin, so he is redrawn in the mannequin's pose.
# Usage (repo root): python3 lab/walk-test/pose_ref.py <mannequin-name> <seed>
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent
m, seed = sys.argv[1:3]
P = ("Redraw the anime boy from the first image in EXACTLY the body pose of the grey mannequin in the second image: same "
     "leg angles, same knee bends, same arm swing, same foot positions. The darker grey limbs are his near side, the "
     "lighter grey limbs are his far side. Two legs and two arms only. He walks toward the picture left in side view with "
     "his face turned three-quarters to the viewer. His two eyes are DIFFERENT colours: the eye on the picture left is "
     "bright honey GOLD, the eye on the picture right is dark BROWN. Keep his face, hair, navy ringer tee with mustard collar "
     "and cuffs, black shorts and white flip-flops with navy straps exactly as in the first image. Plain light grey "
     "background. Do not draw the mannequin.")
subprocess.run(["mflux-generate-flux2-edit", "-m", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
                "--image-paths", str(HERE / "art/pose-501.png"), str(HERE / "art" / f"{m}.png"), "--prompt", P,
                "--width", "768", "--height", "1344", "--seed", seed, "--output", str(HERE / "art" / f"r-{m}-s{seed}.png")], check=True)
print("done", m, seed, flush=True)
