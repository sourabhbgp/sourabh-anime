"""Film frames for the spoon slip and the hero reveal: klein 4B, full HD (tiled decode), each from its ChatGPT
reference panel (+ character refs). One job at a time; each frame updates STATUS.txt and lands on the live page."""
import os, subprocess, sys
from pathlib import Path
from PIL import Image

F = Path("/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final")
R, O = F / "art/refs", F / "art/film"
O.mkdir(parents=True, exist_ok=True)
HEAD = Path("/Users/sourabh/Desktop/sourabh-anime/brand/characters/lead/master-face-phase2.png")  # phase 2 master (klein-v3)
LORA = Path("/Users/sourabh/Desktop/sourabh-anime/lab/lead-phase2/klein-v3-out/klein-v3/leadboy_klein-v3/leadboy_klein-v3.safetensors")
FACE = {"S1-02h", "S1-02i", "S1-02j", "S1-03"}  # his face shows: klein-v3 LoRA + "leadboy." trigger, saved as NAME-v3.png
FIT = Path("/Users/sourabh/Desktop/sourabh-anime/lab/open-image/train/lead/data-v2/39.png")
KLEIN = ["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
         "--low-ram", "--steps", "4", "--vae-tiling", "--vae-tile-size", "1024"]
KEEP = ("Redraw image 1 as a clean, detailed, high quality anime film frame. Keep image 1 exactly: same camera angle, "
        "same framing, same composition, same light and colours. ")
HERO = ("The young man looks exactly like the young man of image 2 (face, messy straight black hair, honey gold right eye on the left of the picture, "
        "brown left eye) and wears the outfit of image 3: navy oversized t-shirt with mustard yellow collar and sleeve "
        "cuffs, black shorts, white flip-flops. ")
MUM = "The woman: Indian mother, mint-green cotton saree with a thin maroon border, green glass bangles. "
FROZEN = ("Time is frozen: everything except the young man is desaturated, greyish and slightly cool; he alone is in "
          "full natural colour, lit like everyone else, with at most a very thin subtle edge light on one side; NO glow, NO halo, NO light around his body. ")
OLD = Path("/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final/art/local/S1-01-hd.png")
STYLE = " Crisp clean line art, cel shading, warm evening light, no text, no tears."

JOBS = [
    ("S1-01c", [R / "ref-spoon1.png"], KEEP + MUM + "Her ONE right arm comes from her shoulder at the top-left edge, one hand with five fingers grips the steel spoon in the pot of kheer. No other arm or hand."),
    ("S1-01d", [R / "ref-spoon2.png"], KEEP + MUM + "Sliced almonds float on the creamy kheer in the pot. Her ONE right arm, her fingers loosening on the steel spoon, the spoon tilting, her hand low near the pot. No other arm or hand."),
    ("S1-01e", [R / "ref-spoon3.png"], KEEP + MUM + "Her ONE right arm, fingers just opened, the steel spoon tipping over the front rim of the pot, drops of kheer lifting off. No other arm or hand."),
    ("S1-01f", [R / "ref-spoon4.png"], KEEP + MUM + "The steel pot is exactly like the pot of the earlier shots: a round steel loop handle sticks out on the LEFT side of the pot (picture-left), clearly visible, and another on the right. Her ONE right arm, open hand low near the pot, the steel spoon falling just past the rim, drops of kheer flying. No other arm or hand."),
    ("S1-02", [R / "v2-tap.png", HEAD, FIT], KEEP + FROZEN + "Only his hand and index fingertip with a clean fingernail touching the lens, a thin circular ripple; his face is NOT visible at all (no eyes, no mouth, no hair), only the finger and hand fill the foreground."),
    ("S1-02b", [R / "v2-frozen.png"], KEEP + FROZEN + "The steel spoon hangs frozen in mid-air just past the pot rim, drops of kheer suspended, steam standing still. NO person, NO face, NO body anywhere in the frame: only the spoon, the pot and the empty kitchen."),
    ("S1-02c", [R / "v2-foot.png", FIT], KEEP + FROZEN + "One foot in a white flip-flop with navy straps steps onto the tiles, worm's-eye view, pale glow behind."),
    ("S1-02d", [R / "v2-doorway.png", HEAD, FIT], KEEP + FROZEN + "Low angle: the TOP EDGE OF THE PICTURE cuts across his chest, so his head and face are completely outside the frame (no shadowed or blurred face anywhere); we see his t-shirt from the chest down, his legs and feet in the doorway; navy t-shirt with mustard collar and cuffs, black shorts, white flip-flops, hands in his pockets, normal soft light from the hallway, no glow around him; the frozen spoon big and soft in the foreground."),
    ("S1-02e", [R / "v2-walk.png", FIT], KEEP + FROZEN + MUM + "He walks left to right framed from the chest down, hands in his pockets, his face out of frame. She is frozen, eyes down at the pot, hand open, the spoon hanging in mid-air."),
    ("S1-02f", [R / "v2-behind.png", HEAD], KEEP + FROZEN + MUM + "Over his shoulder onto her frozen hurt face, eyes down at the pot, no tears; his shoulder and hair soft in the foreground."),
    ("S1-02g", [R / "v2-eye.png", HEAD], KEEP + "Extreme close-up of his honey gold eye with a glint of light and her small frozen figure reflected in the iris."),
    ("S1-02h", [R / "v2-face.png", HEAD, FIT], KEEP + FROZEN + HERO + "The frozen woman in the background is the Indian mother in a mint-green cotton saree with a thin maroon border and green glass bangles, no watch. Low three-quarter close-up of his face, calm confident half smile, looking at the camera, the desaturated frozen kitchen behind."),
    ("S1-02i", [R / "v2-hall.png", HEAD, FIT], KEEP + FROZEN + HERO + "He walks down the hallway, glancing back over his shoulder: ONLY the eye on the left of the picture is honey gold, the other eye is plain brown. NO woman and NO other person anywhere in the frame. Cold blue monitor light from the half-open bedroom door."),
    ("S1-02j", [R / "v2-room.png", HEAD, FIT, OLD], KEEP + FROZEN + "The curly-haired boy of image 4 frozen mid-shout big in the foreground; the young man of image 2 small in the doorway, hands in his pockets, in full colour."),
    ("S1-03", [R / "v2-s103.png", HEAD, FIT, OLD], KEEP + FROZEN + "The curly-haired boy of image 4 frozen mid-shout at the desk; the young man of image 2 in full colour in the middle of the room, rubbing the back of his head, embarrassed smile; his eye on the left of the picture is honey gold, the other eye brown; black shorts; both flip-flops identical, white soles with navy straps."),
]
only = sys.argv[1:]
COLOUR = Path("/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final/art/uploads/p1-kitchen-wide.jpg")
for i, (name, imgs, prompt) in enumerate(JOBS, 1):
    if only and name not in only:
        continue
    face = name in FACE
    out = O / f"{name}{'-v3' if face else ''}{os.environ.get('TAG', '')}.png"
    if out.exists() and not only:
        continue
    (F / "STATUS.txt").write_text(f"Now: drawing film frame {i} of {len(JOBS)}: {name} (local model, full HD, about 2.5 min each).\n"
                                  "Each finished frame appears below. Say stop or fix at any point.\n")
    import re, time
    while True:  # memory guard: never start a 10 GB job when the Mac is low (Chrome hung at 14% free)
        free = int(re.search(r"(\d+)%", subprocess.run(["memory_pressure"], capture_output=True, text=True).stdout.splitlines()[-1]).group(1))
        if free >= 35:
            break
        (F / "STATUS.txt").write_text(f"Waiting: memory only {free}% free; next frame ({name}) starts when it is above 35%.\n")
        print("wait mem", free, flush=True)
        time.sleep(20)
    raw = O / f"{name}-raw.png"
    raw.unlink(missing_ok=True)
    extra = ["--lora-paths", str(LORA), "--lora-scales", "1.0"] if face else []
    r = subprocess.run(KLEIN + extra + ["--image-paths", *map(str, imgs), "--prompt", ("leadboy. " if face else "") + prompt + STYLE, "--width", "1920",
                                "--height", "1088", "--seed", os.environ.get("SEED", "5"), "--output", str(raw)], capture_output=True, text=True)
    if r.returncode:
        print("FAIL", name, r.stderr[-400:], flush=True)
        continue
    Image.open(raw).crop((0, 4, 1920, 1084)).save(out)
    raw.unlink()
    print("done", name, flush=True)
(F / "STATUS.txt").write_text("All 15 film frames drawn. Checking hands, arms and faces at full size next.\n")
print("ALL DONE", flush=True)
