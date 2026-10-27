# klein-v3 (phase 2 face LoRA) vs klein-v1 on the Mac: the klein-v2 test's prompts and seed, one mflux process at a time.
# klein-v1 images are reused from the v2 test (same prompt, seed, size), so only v3 checkpoints are rendered here.
# Usage (repo root): python3 lab/lead-phase2/klein-v3-test/test_klein_v3.py [v3-1500 v3-2000 v3-2500]
import subprocess, pathlib, sys, time, os
HERE = pathlib.Path(__file__).parent
OLD = pathlib.Path(os.path.expanduser("~/Desktop/sourabh-anime/lab/open-image/train/lead"))
KLEIN = "mflux-community/flux2-klein-4b-mflux-q8"
V3 = HERE.parent / "klein-v3-out/klein-v3/leadboy_klein-v3"
LORAS = {
    "v3-1500": V3 / "leadboy_klein-v3_000001500.safetensors",
    "v3-2000": V3 / "leadboy_klein-v3_000002000.safetensors",
    "v3-2500": V3 / "leadboy_klein-v3.safetensors",
}
FIT_REF = OLD / "data-v2/39.png"
EYES = "His two eyes are DIFFERENT colours: picture-left eye GOLD, picture-right eye dark BROWN."
TAIL = ("He is a 19-year-old young adult man, adult proportions, mature face, not a child. Eyes completely dry, no tears. "
        "Normal flat teeth. Anime cel shading, expressive anime acting, no stickers, no text, no marks on his hands.")
TEE = "wearing a navy oversized ringer t-shirt with mustard yellow crew collar and sleeve cuffs"
SHOTS = {
    "chai": (False, f"leadboy, {TEE}, waist up, sitting at a small Indian kitchen table in the morning, holding a steel cup of "
             "chai near his lips with both hands, relaxed sleepy content smile, steam rising, warm window light"),
    "sad": (False, f"leadboy, {TEE}, waist up, sitting alone on a bed in a dim bedroom at night, shoulders dropped, quiet "
            "heartbroken face, brows up in the middle, lips pressed, looking down at a phone in his hand"),
    "laugh": (False, f"leadboy, {TEE}, waist up, in a sunny Indian living room, laughing loudly, head thrown back a little, "
              "eyes squeezed, mouth wide open, one hand on his stomach"),
    "angry": (False, f"leadboy, {TEE}, waist up, standing in a narrow Indian lane in the afternoon, hard angry glare at the "
              "camera, jaw tight, brows pulled down, fists clenched"),
    "fullbody": (True, "leadboy, the same young man and the same outfit as the reference image: navy oversized ringer t-shirt "
                 "with mustard yellow collar and cuffs, black knee-length shorts, white flip-flops. Full body, head to feet, "
                 "standing on an Indian railway station platform in the evening, hands in his pockets, easy confident "
                 "half smile, looking at the camera, the platform and a train visible around him"),
}
SEED = "42"
(HERE / "out").mkdir(exist_ok=True)
for ln in sys.argv[1:] or list(LORAS):
    lora = LORAS[ln]
    if not lora.exists():
        print("MISSING", lora, flush=True); continue
    for sn, (edit, p) in SHOTS.items():
        out = HERE / "out" / f"{sn}-{ln}.png"
        if out.exists():
            continue
        h = "1344" if sn == "fullbody" else "1024"
        cmd = ["mflux-generate-flux2-edit" if edit else "mflux-generate-flux2", "--model", KLEIN, "--base-model", "flux2-klein-4b",
               "--low-ram", "--steps", "4", "--lora-paths", str(lora), "--lora-scales", "1.0", "--seed", SEED, "--width", "768",
               "--height", h, "--prompt", f"{p}. {EYES} {TAIL}", "--output", str(out)]
        if edit:
            cmd[-2:-2] = ["--image-paths", str(FIT_REF)]
        t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
        print(sn, ln, "ok" if out.exists() else "FAILED " + r.stderr[-300:], f"{time.time()-t:.0f}s", flush=True)
