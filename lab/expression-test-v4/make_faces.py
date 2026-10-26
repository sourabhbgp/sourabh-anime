# v4 step 3: head-crop edits per key (parents, mouths m0-m3, closed-eye blink e2, hair sway hl/hr), FLUX.2 klein 4B + lead LoRA.
# The 512 head box of a pose key is cut, upscaled to 1024, edited, scaled back. Strictly one mflux process at a time (blocking).
# Usage (repo root): python3 lab/expression-test-v4/make_faces.py <group> [only ...]
#   groups: parents | m0 | rest      (only = names like k1/m1 to run a subset)
import subprocess, sys, pathlib, time
from PIL import Image
HERE = pathlib.Path(__file__).parent; F = HERE / "art/face"
LORA = "lab/open-image/train/lead/klein-v1-out/klein-v1/leadboy_klein-v1/leadboy_klein-v1.safetensors"
BOX = (90, 50, 602, 562)                     # 512 head box, same for every pose key (768x1344 frames)
EYES = "His two eyes are DIFFERENT colours: picture-left eye GOLD, picture-right eye dark BROWN."
KEEP = ("leadboy, same anime young man, same drawing style and line weight, same messy jet-black hair, same warm brown skin, "
        "same navy t-shirt with mustard collar, same phone held to his left ear, same lighting and background. Keep everything else "
        "exactly identical.")
TAIL = "Eyes completely dry, no tears, no sweat drops. Normal flat teeth. Anime cel shading, no text, no signs, no lettering."
POSES = {"k1": "p1-tickets", "k3": "p2b-angry-lean", "k4": "p3b-hurt-s9", "k5": "p4b-stand-clean", "base": "base"}
MOUTH = {"m0": "lips closed, relaxed, no teeth", "m1": "mouth slightly open while talking, a small gap between the lips",
         "m2": "mouth open while talking, jaw dropped a little, tongue visible inside", "m3": "mouth wide open saying AAH"}
HAIR = {"hl": "the loose tips of his messy black hair are lifted and blown slightly toward the picture left by a gentle breeze",
        "hr": "the loose tips of his messy black hair are lifted and blown slightly toward the picture right by a gentle breeze"}
EXPR = {"k1": "big happy excited smile", "k2": "confused, brows pulled together", "k3": "hard angry glare, brows down",
        "kh": "drained, stunned empty stare", "k4": "quiet hurt face, looking down", "k5": "small brave half smile"}

def crop(pose, out):
    if not out.exists():
        Image.open(HERE / "art/pose" / f"{pose}.png").convert("RGB").crop(BOX).save(out)
    return out

def edit(src, out, seed, change):
    if out.exists(): print("skip", out.name, flush=True); return
    big = out.with_suffix(".in1024.png"); res = out.with_suffix(".edit1024.png")
    Image.open(src).convert("RGB").resize((1024, 1024), Image.LANCZOS).save(big)
    cmd = ["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
           "--lora", LORA, "1.0", "--low-ram", "--steps", "4", "--seed", str(seed), "--image-paths", str(big),
           "--width", "1024", "--height", "1024", "--prompt", (change if change.startswith("BLINK") else f"{EYES} {change}") + f" {KEEP} {TAIL}", "--output", str(res)]
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True); dt = time.time() - t
    if not res.exists(): print("FAILED", out.name, r.stderr[-400:], flush=True); return
    Image.open(res).convert("RGB").resize((512, 512), Image.LANCZOS).save(out); big.unlink(); res.unlink()
    with open(F / "log.txt", "a") as f: f.write(f"{out.relative_to(F)}\t{dt:.0f}s\t{change}\n")
    print(out.relative_to(F), f"{dt:.0f}s", flush=True)

def src_of(k):   # head crop each key's variants are edited from
    return {"k1": F / "k1/src.png", "k2": F / "k2/key.png", "k3": F / "k3/src.png", "kh": F / "kh/key.png",
            "k4": F / "k4/src.png", "k5": F / "k5/src.png"}[k]

def jobs(group):
    J = []
    if group == "parents":
        b = crop("base", F / "base-src.png")
        J += [("k2/key", b, 31, "Change ONLY his face: confused, the smile drops, mouth closed, brows pulled together, eyes glance to the side, puzzled. Same pose."),
              ("kh/key", b, 41, "Change ONLY his face: drained and stunned after a fight, the anger gone, empty tired stare at the floor, mouth closed in a flat line, brows slightly up, no smile. Same pose."),
              ("kh/key2", b, 5, "Change ONLY his face: the anger has drained out, he looks DOWN at the floor with lowered eyelids, mouth closed with lips pressed together in a flat line, tired and quiet, no smile, no teeth. Same pose.")]
        for k, p in (("k1", "p1-tickets"), ("k3", "p2b-angry-lean"), ("k4", "p3b-hurt-s9"), ("k5", "p4b-stand-clean")): crop(p, F / k / "src.png")
    talk = ["k1", "k2", "k3", "k4", "k5"]
    if group == "m0":
        J += [(f"{k}/m0", src_of(k), 12, f"Change ONLY his mouth: {MOUTH['m0']}. Same eyes and eyebrows, same {EXPR[k]}.") for k in talk]
    if group == "rest":
        for k in talk + ["kh"]:
            if k != "kh":
                J += [(f"{k}/{m}", F / k / "m0.png", 12, f"Change ONLY his mouth: {d}. Same eyes and eyebrows, same {EXPR[k]}.")
                      for m, d in MOUTH.items() if m != "m0"]
            J.append((f"{k}/e2", src_of(k), 33 if k in ("k5", "k3") else 12, f"BLINK: he is blinking, BOTH of his eyes are fully CLOSED at the same time. The picture-left eye is closed AND the picture-right eye is closed: two curved closed eyelid lines with lashes, no iris and no white visible in either eye. Not a wink. Change ONLY his eyes. Same eyebrows and mouth, same {EXPR[k]}."))
            if k in ("k1", "k4", "k5"):   # hair sway only on the long calm keys (k2 and the hold are too short)
                J += [(f"{k}/{h}", src_of(k), 21, f"Change ONLY his hair: {d}. Same face, same eyes, same mouth, same {EXPR[k]}, same head position.")
                      for h, d in HAIR.items()]
    return J

for d in ["k1", "k2", "k3", "kh", "k4", "k5"]: (F / d).mkdir(parents=True, exist_ok=True)
only = set(sys.argv[2:])
for name, src, seed, change in jobs(sys.argv[1]):
    if not only or name in only: edit(src, F / f"{name}.png", seed, change)
