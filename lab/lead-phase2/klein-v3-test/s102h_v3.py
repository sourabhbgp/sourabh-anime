# The intro's face shot S1-02h redrawn with klein-v3: the intro's own film_frames.py job (same ChatGPT reference panel,
# fit ref, prompt, seed 5, full HD tiled decode) + the klein-v3 LoRA, with the phase 2 master as the face reference.
# Compare with the intro's current frame art/film/S1-02h.png. One heavy job: run only when nothing else uses mflux.
# Usage: python3 lab/lead-phase2/klein-v3-test/s102h_v3.py [checkpoint name, default leadboy_klein-v3.safetensors]
import subprocess, sys, pathlib
from PIL import Image
HERE = pathlib.Path(__file__).parent
F = pathlib.Path("/Users/sourabh/Desktop/sourabh-anime-youtube/projects/youtube-01-intro/final")
REF = F / "art/refs/v2-face.png"
HEAD = HERE.parents[2] / "brand/characters/lead/master-face-phase2.png"
FIT = pathlib.Path("/Users/sourabh/Desktop/sourabh-anime/lab/open-image/train/lead/data-v2/39.png")
ck = sys.argv[1] if len(sys.argv) > 1 else "leadboy_klein-v3.safetensors"
LORA = HERE.parent / "klein-v3-out/klein-v3/leadboy_klein-v3" / ck
KEEP = ("Redraw image 1 as a clean, detailed, high quality anime film frame. Keep image 1 exactly: same camera angle, "
        "same framing, same composition, same light and colours. ")
HERO = ("The young man looks exactly like the young man of image 2 (face, messy straight black hair, honey gold right eye on the left of the picture, "
        "brown left eye) and wears the outfit of image 3: navy oversized t-shirt with mustard yellow collar and sleeve "
        "cuffs, black shorts, white flip-flops. ")
FROZEN = ("Time is frozen: everything except the young man is desaturated, greyish and slightly cool; he alone is in "
          "full natural colour, lit like everyone else, with at most a very thin subtle edge light on one side; NO glow, NO halo, NO light around his body. ")
STYLE = " Crisp clean line art, cel shading, warm evening light, no text, no tears."
prompt = "leadboy. " + KEEP + FROZEN + HERO + "Low three-quarter close-up of his face, calm confident half smile, looking at the camera, the desaturated frozen kitchen behind." + STYLE
out = HERE / "out" / f"S1-02h-{ck.replace('.safetensors','')}.png"
raw = out.with_name(out.stem + "-raw.png")
cmd = ["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
       "--low-ram", "--steps", "4", "--vae-tiling", "--vae-tile-size", "1024", "--lora-paths", str(LORA), "--lora-scales", "1.0",
       "--image-paths", str(REF), str(HEAD), str(FIT), "--prompt", prompt, "--width", "1920", "--height", "1088", "--seed", "5", "--output", str(raw)]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode:
    sys.exit("FAILED " + r.stderr[-400:])
Image.open(raw).crop((0, 4, 1920, 1084)).save(out); raw.unlink()
print("ok", out)
