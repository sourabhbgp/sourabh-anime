"""Film frames for the locked opening board (2026-10-28): klein 4B, full HD (tiled decode), each from its ChatGPT colour
reference panel in art/refs3/ (+ character refs). Face shots add the klein-v3 lead LoRA and "leadboy.". One heavy job at a
time; each frame updates STATUS.txt and lands on the live page. Usage: film_frames_v2.py [cut ...]  (SEED/TAG env vars)."""
import os, re, subprocess, sys, time
from pathlib import Path
from PIL import Image

ROOT = Path("/Users/sourabh/Desktop/sourabh-anime")
F = ROOT / "projects/youtube-01-intro/final"
R, O = F / "art/refs3", F / "art/film3"
O.mkdir(parents=True, exist_ok=True)
HEAD = ROOT / "brand/characters/lead/master-face-phase2.png"
FIT = ROOT / "lab/open-image/train/lead/data-v2/39.png"
SAD = R / "mummy-sad-face.png"
LORA = ROOT / "lab/lead-phase2/klein-v3-out/klein-v3/leadboy_klein-v3/leadboy_klein-v3.safetensors"
KLEIN = ["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
         "--low-ram", "--steps", "4"]  # 1344x768, then Real-ESRGAN x2 -> 1920x1080 (about 1 min a frame, not 3)
ESR = Path.home() / "tools/realesrgan"
KEEP = ("Redraw image 1 as a clean, detailed, high quality anime film frame. Keep image 1 exactly: same camera angle, "
        "same framing, same composition, same poses, same light and colours. ")
HERO = ("The young man looks exactly like the young man of image 2 (face, messy straight black hair, honey gold right eye on "
        "the left of the picture, brown left eye) and wears the outfit of image 3: navy oversized t-shirt with mustard yellow "
        "collar and sleeve cuffs, black shorts, white flip-flops with navy straps. ")
OUTFIT = ("The young man wears navy oversized t-shirt with mustard yellow collar and sleeve cuffs, black shorts, white "
          "flip-flops with navy straps, as in image 2. ")
MUM = ("The woman: Indian mother, mint-green cotton saree with a thin maroon border, green glass bangles; extremely sad: "
       "brows up and together, eyes looking down, mouth corners down; NO tears, dry cheeks. ")
FROZEN = ("Time is frozen: everything except the young man is desaturated, greyish and slightly cool; he alone is in full "
          "natural colour, lit like everything else; NO glow, NO halo, NO light around his body. ")
SPOON = "The plain steel serving spoon hangs frozen in mid-air at knee height beside her feet, frozen drops of kheer around it. "
STYLE = " Crisp clean line art, cel shading, no text, no tears."

# (cut, images, prompt, face shot?)
JOBS = [
    ("S1-02d", [R / "S1-02d.png", FIT], KEEP + FROZEN + OUTFIT + SPOON + "His head and face are outside the top edge.", False),
    ("S1-02l", [R / "S1-02l.png", FIT], KEEP + FROZEN + OUTFIT + MUM + SPOON + "He is seen from behind, his head outside the top edge.", False),
    ("S1-02e", [R / "S1-02e.png", FIT], KEEP + FROZEN + OUTFIT + MUM + SPOON + "His face is outside the frame.", False),
    ("S1-02f", [R / "S1-02f.png", SAD], KEEP + FROZEN + "The woman's face looks exactly like image 2: extremely sad, NO tears, "
               "no wet glint, dry cheeks. His shoulder and the back of his hair soft in the foreground, no face.", False),
    ("S1-02g", [R / "S1-02g.png", SAD], KEEP + "Extreme close-up of his honey gold eye. The reflection inside the iris stays "
               "EXACTLY as in image 1: the small greyish figure of the Indian mother of image 2 (hair in a low bun, bindi, "
               "a saree; the whole reflection is fully GREY black-and-white, no colour at all) seen side-on at the stove, head bowed, "
               "right hand open above the steel pot, extremely sad face like image 2, no tears. The reflection fills the "
               "middle of the iris; the iris stays gold around it.", False),
    ("S1-02i", [R / "S1-02i.png", FIT], KEEP + FROZEN + OUTFIT + "He walks away from us, seen from behind, no face.", False),
    ("S1-02ib", [R / "S1-02ib.png", FIT], KEEP + FROZEN + OUTFIT + "Seen from behind, his head outside the top edge.", False),
    ("S1-02j", [R / "S1-02j.png", HEAD, FIT], KEEP + FROZEN + HERO + "Tight close-up of his face in the doorway, calm small smile.", True),
    ("S1-02jb", [R / "S1-02jb.png", HEAD, FIT], KEEP + FROZEN + HERO + "The curly-haired boy with headphones frozen mid-shout wears a PLAIN dark t-shirt with NO coloured collar and NO coloured cuffs, "
                "greyish; the young man small in the doorway, hands in his pockets.", True),
    ("S1-03", [R / "S1-03.png", HEAD, FIT], KEEP + FROZEN + HERO + "He stands relaxed, his right hand behind his head with five clearly drawn fingers spread in his hair, "
              "glancing down, small embarrassed smile; the curly-haired boy frozen mid-shout at the desk, greyish.", True),
    ("S1-03b-wide", [R / "S1-03b.png", HEAD, FIT], KEEP + FROZEN + HERO + "He looks into the camera with a shy smile, right hand half "
               "raised in a small wave, five fingers; the curly-haired boy frozen mid-shout at the desk, greyish.", True),
    ("S1-03b", [R / "S1-03c.png", HEAD, FIT], KEEP + FROZEN + HERO + "Medium shot, he waves with a shy smile, five fingers, "
               "looking into the camera, his right eye honey gold on the left of the picture, left eye brown; the curly-haired boy frozen at the desk on the right, greyish.", True),
]

only = sys.argv[1:] or [j[0] for j in JOBS if j[0] != 'S1-03b-wide']
seed, tag = os.environ.get("SEED", "5"), os.environ.get("TAG", "")
FULL = os.environ.get("FULL") == "1"  # wide shots with a small face: draw at 1920 (his face loses detail when upscaled)
todo = [j for j in JOBS if not only or j[0] in only]
for i, (name, imgs, prompt, face) in enumerate(todo, 1):
    out = O / f"{name}{tag}.png"
    if out.exists():
        continue
    (F / "STATUS.txt").write_text(f"Now: film frame {i} of {len(todo)}: {name} (local model, full HD, about 1 min each).\n"
                                  "Each finished frame appears on this page. Say stop or fix at any point.\n")
    while True:  # memory guard: never start a 10 GB job when the Mac is low
        free = int(re.search(r"(\d+)%", subprocess.run(["memory_pressure"], capture_output=True, text=True).stdout.splitlines()[-1]).group(1))
        if free >= 35:
            break
        print("wait mem", free, flush=True)
        time.sleep(20)
    raw = O / f"{name}{tag}-raw.png"
    raw.unlink(missing_ok=True)
    extra = ["--lora-paths", str(LORA), "--lora-scales", "1.0"] if face else []
    r = subprocess.run(KLEIN + extra + ["--image-paths", *map(str, imgs), "--prompt", ("leadboy. " if face else "") + prompt + STYLE,
                                        *(["--vae-tiling", "--vae-tile-size", "1024", "--width", "1920", "--height", "1088"] if FULL else ["--width", "1344", "--height", "768"]), "--seed", seed, "--output", str(raw)],
                       capture_output=True, text=True)
    if r.returncode:
        print("FAIL", name, r.stderr[-400:], flush=True)
        continue
    if FULL:
        Image.open(raw).crop((0, 4, 1920, 1084)).save(out); raw.unlink(); print("done", name, flush=True); continue
    up = O / f"{name}{tag}-x2.png"
    subprocess.run([str(ESR / "realesrgan-ncnn-vulkan"), "-i", str(raw), "-o", str(up), "-m", str(ESR / "models"),
                    "-n", "realesr-animevideov3", "-s", "2"], check=True, capture_output=True)
    Image.open(up).convert("RGB").resize((1920, 1080), Image.LANCZOS).save(out)
    raw.unlink(); up.unlink()
    print("done", name, flush=True)
(F / "STATUS.txt").write_text("All film frames drawn. Checking every frame at full size next.\n")
print("ALL DONE", flush=True)
