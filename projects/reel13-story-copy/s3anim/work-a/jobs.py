#!/usr/bin/env python3
"""Agent A Codex jobs, Scene 3 shots 02 + 03 (Maa). python jobs.py wave1|wave2 -> jobs-<wave>.json"""
import json, sys
P = "projects/reel13-story-copy/"; WA = P + "s3anim/work-a/"; B = P + "board/frames/"
FULL = ("IN-PLACE EDIT of image 1, a frame from our anime film. Return the SAME picture: same framing and size, same "
        "camera, same line art, colours, dim warm light, matte texture, style and every object exactly where it is. "
        "Everything else stays pixel-identical. Do not crop, zoom, shift, recolour or restyle anything. No text. "
        "Change ONLY this: ")
FACE = ("IN-PLACE EDIT of image 1, a close crop of a woman's face from our anime film. Return the SAME picture: same "
        "framing, same head position, size and tilt, same hair (every strand), face shape, ears, nose, bindi, skin "
        "colour, line art, light and style. Everything else stays pixel-identical. Do not crop, zoom, shift or restyle "
        "anything. No text. Her eyes are blind: cloudy milky white, no dark pupils, they look at nothing. Eyes dry, no "
        "new tears. She is about 35 to 40, poor, tired, gentle. Change ONLY this: ")
MOUTH_TAIL = (" The mouth stays small and soft, about the same width as now, same lip colour and line style. No tongue. "
              "Her eyes, eyelids, eyebrows, nose, cheeks, chin outline and hair do not change.")
EYE_TAIL = " Her mouth, eyebrows, nose, cheeks and hair do not change."
J = []
def job(i, prompt, refs, out, aspect="9:16", full=True, tail=""):
    J.append({"id": i, "prompt": (FULL if full else FACE) + prompt + tail, "refs": refs, "out": WA + out, "aspect": aspect})

MOUTHS = {
    "closed": "her lips are CLOSED, together, a small gentle closed mouth",
    "slight": "her lips are only SLIGHTLY parted, a thin dark gap between them, no teeth",
    "aa": "her mouth is open as saying 'aa': the lower lip and jaw dropped a little, dark inside, a thin line of upper "
          "teeth at most",
    "ee": "her mouth is wide and NARROW as saying 'ee': lips stretched a little sideways, a thin dark gap, jaw almost "
          "closed",
    "o": "her mouth is a small round 'o', lips rounded and pushed slightly forward, dark inside, small",
}
w = sys.argv[1]
if w == "wave1":
    # ---- 02: start pose of the turn ----
    job("02-start", "the woman in the pink sari (right) has NOT yet turned to the boy: her head is turned a little more "
        "toward the stove on the picture left and tilted DOWN, chin lowered, face looking down at the bundle in her "
        "hands (her blind cloudy eyes downcast), a quiet soft face, mouth closed. Her two arms are lower and closer to "
        "her body: she holds the same red checked cloth bundle (same size, knot on top) at her waist, close against "
        "her belly, both hands under it, her bangles and wrists as now. Her body, sari, shoulders, braid and size do not "
        "change. The boy in the foreground (left, back of his head) and the whole kitchen do not change.",
        [B + "S3-02a.png"], "out/02-start.png")
    # ---- 02: mouths + blink on the locked 02a head ----
    for s, d in MOUTHS.items():
        dd = d if s != "closed" else "her lips are CLOSED in a warm, gentle, small closed smile, corners just a little up"
        job("02-m-" + s, dd + ". She speaks gently and kindly, a soft warm face.", [WA + "in/f02a.png"],
            f"out/02-m-{s}.png", "1:1", False, MOUTH_TAIL)
    job("02-e-half", "her eyes are HALF closed in a slow blink: both upper eyelids halfway down over the cloudy white "
        "eyes, lashes lowered.", [WA + "in/f02a.png"], "out/02-e-half.png", "1:1", False, EYE_TAIL)
    job("02-e-closed", "her eyes are CLOSED in a blink: both eyelids fully shut, soft curved closed lid lines with the "
        "lashes down.", [WA + "in/f02a.png"], "out/02-e-closed.png", "1:1", False, EYE_TAIL)
    # ---- 03a / 03b: mouths + eyes on the locked heads ----
    for n in ("03a", "03b"):
        for s, d in MOUTHS.items():
            if (n, s) in (("03a", "o"), ("03b", "slight")):
                continue                               # the plate's own mouth is this shape
            dd = d if s != "closed" else ("her lips are CLOSED and gently pressed together, sad, corners slightly down, "
                                          "a small sad closed mouth")
            job(f"{n}-m-{s}", dd + ". She is sad and ashamed, speaking softly.", [WA + f"in/f{n}.png"],
                f"out/{n}-m-{s}.png", "1:1", False, MOUTH_TAIL)
    job("03a-e-half", "her eyes are HALF closed, closing slowly in shame: both upper eyelids halfway down over the cloudy "
        "white eyes, lashes lowered, looking down. Same sad raised inner eyebrows.", [WA + "in/f03a.png"],
        "out/03a-e-half.png", "1:1", False, EYE_TAIL)
    job("03a-e-closed", "her eyes are CLOSED: both eyelids fully shut, soft curved closed lid lines, lashes down, a sad "
        "face. Same sad raised inner eyebrows.", [WA + "in/f03a.png"], "out/03a-e-closed.png", "1:1", False, EYE_TAIL)
    job("03b-e-closed", "her eyes are CLOSED: both eyelids fully shut, soft curved closed lid lines, lashes down, a sad "
        "face. Same sad raised inner eyebrows.", [WA + "in/f03b.png"], "out/03b-e-closed.png", "1:1", False, EYE_TAIL)
    job("03b-e-low", "her eyes are almost closed: both upper eyelids lowered further, only a thin sliver of the cloudy "
        "white eyes shows under the lids, lashes down.", [WA + "in/f03b.png"], "out/03b-e-low.png", "1:1", False, EYE_TAIL)
    # ---- 03: fingers twist the pallu ----
    job("03-hands-tight", "her two hands at her chest grip the pink sari pallu TIGHTER and twist it a little: the fingers "
        "curl in harder, knuckles a bit more bent, the cloth between her fists twisted into a tighter fold. Same hands, "
        "same size and place, five fingers each, the glass bangles and the dark burn mark on the wrist on the picture "
        "left stay. Her face, hair, braid, blouse and the room do not change.", [B + "S3-03a.png"], "out/03-hands-tight.png")
    job("03-hands-mid", "her two hands at her chest grip the pink sari pallu a LITTLE tighter: the fingers curl in "
        "slightly more, the cloth fold between her fists pulled a bit tighter. Same hands, same size and place, five "
        "fingers each, the glass bangles and the dark burn mark on the wrist on the picture left stay. Her face, hair, "
        "braid, blouse and the room do not change.", [B + "S3-03a.png"], "out/03-hands-mid.png")
elif w == "wave2":
    # in-betweens of the 02 turn: one sheet of the move from start to the plate, then in-place edits per drawing
    job("02-guide", "Image 1 is the START pose and image 2 is the END pose of the same shot (same camera). Draw a sheet "
        "of 4 frames in a 2x2 grid (left to right, top to bottom), each frame the WHOLE shot exactly as image 1 and 2 "
        "frame it: frame 1 = image 1, frame 2 = one third of the way, frame 3 = two thirds of the way, frame 4 = image "
        "2. Only her head (lifting and turning toward the boy) and her arms with the bundle (rising and coming forward) "
        "move; her body, sari, the boy and the room are the same in all 4. No text, no numbers, thin white gaps between "
        "frames.", [WA + "out/02-start.png", B + "S3-02a.png"], "out/02-guide.png", "9:16", True)
json.dump({"jobs": J}, open(f"jobs-{w}.json", "w"), indent=1)
print(len(J), "jobs")
