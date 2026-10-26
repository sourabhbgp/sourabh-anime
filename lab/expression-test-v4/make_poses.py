# v4 step 2: empty platform plate and full-body pose keys, all FLUX.2 klein edits of the chosen base (art/pose/base.png).
# Usage (repo root): python3 lab/expression-test-v4/make_poses.py [name ...]
import subprocess, pathlib, sys, time
HERE = pathlib.Path(__file__).parent
LORA = "lab/open-image/train/lead/klein-v1-out/klein-v1/leadboy_klein-v1/leadboy_klein-v1.safetensors"
EYES = "His two eyes are DIFFERENT colours: picture-left eye GOLD, picture-right eye dark BROWN."
LOOK = ("leadboy, a 19-year-old young man with messy jet-black anime hair, navy oversized ringer t-shirt with mustard yellow "
        "collar and sleeve cuffs, black knee-length shorts")
KEEP = ("Same Indian railway platform at night as the image, same warm yellow lamps, same pillars, same blue train on the next "
        "track, same steel bench and black backpack, same camera angle and framing.")
TAIL = "Eyes completely dry, no tears. Normal flat teeth. Anime cel shading, no text, no signs, no lettering."
JOBS = {
 "plate": (False, f"{KEEP} The steel bench is empty: nobody is sitting on it, no person anywhere in the foreground, only the "
           "empty bench and the black backpack lying on it. Anime cel shading, no text, no signs, no lettering."),
 "p1-tickets": (True, f"{EYES} {LOOK}, sits on the steel bench with the phone at his left ear and lifts the two paper train "
                f"tickets up beside his face with his right hand, showing them off, big happy open smile. {KEEP} {TAIL}"),
 "p2b-angry": (True, f"{EYES} New pose: his whole upper body is bent far forward, both forearms resting on his knees, head pushed forward toward the camera. {LOOK}, leans forward on the steel bench with his right elbow on his knee, the tickets crushed in "
              f"his right fist, phone pressed to his left ear, hard angry glare, jaw tight, brows down. {KEEP} {TAIL}"),
 "p3b-hurt": (True, f"{EYES} New pose: he slumps back, shoulders dropped, head bowed low so his face looks down at his lap. {LOOK}, sits back against the steel bench, shoulders low, phone loosely at his left ear, looking "
             f"down at the two tickets held in his right hand on his lap, quiet hurt face, brows up in the middle, lips pressed. {KEEP} {TAIL}"),
 "p4b-stand": (True, f"{EYES} New pose: he is standing fully upright on the platform floor in front of the bench, seen from the knees up, his head near the top of the frame, the empty bench behind his legs. {LOOK}, stands up in front of the steel bench, the black backpack strap over his right shoulder, "
              f"phone at his left ear, small crooked half smile, looking slightly off camera. {KEEP} {TAIL}"),
}
SEED = "7"
if sys.argv[1:2] and sys.argv[1].startswith("seed="):
    SEED = sys.argv.pop(1)[5:]
names = sys.argv[1:] or list(JOBS)
for n in names:
    lora, prompt = JOBS[n]
    out = HERE / "art/pose" / f"{n}-s{SEED}.png" if SEED != "7" else f"{n}.png"
    cmd = ["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
           "--low-ram", "--steps", "4", "--seed", SEED, "--image-paths", str(HERE / "art/pose/base.png"),
           "--width", "768", "--height", "1344", "--prompt", prompt, "--output", str(out)]
    if lora:
        cmd[1:1] = ["--lora", LORA, "1.0"]
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
    print(n, "ok" if out.exists() else "FAILED " + r.stderr[-300:], f"{time.time()-t:.0f}s", flush=True)
