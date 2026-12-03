#!/usr/bin/env python3
"""Agent B Scenes 4/6 Codex jobs (shots 44, 42, 62). python jobs.py crops | wave1"""
import json, sys
from PIL import Image
P = "projects/reel13-story-copy/"; WB = P + "s456anim/work-b/"; B = P + "board/frames/"
CROPS = {  # name: (plate, box)
    "f44a": ("S4-04a", (300, 560, 660, 920)), "f44b": ("S4-04b", (300, 560, 660, 920)),
    "h44a": ("S4-04a", (170, 590, 570, 990)),
    "boy62": ("S6-02a", (170, 640, 410, 880)), "bully62": ("S6-02a", (580, 680, 800, 900)),
}
FULL = ("IN-PLACE EDIT of image 1, a frame from our anime film. Return the SAME picture: same framing and size, same "
        "camera, same line art, colours, light, texture, style and every object exactly where it is. Everything else "
        "stays pixel-identical. Do not crop, zoom, shift, recolour or restyle anything. No text. Change ONLY this: ")
FACE = ("IN-PLACE EDIT of image 1, a close crop from our anime film. Return the SAME picture: same framing, "
        "same head position, size and tilt, same hair (every strand), face shape, ears, nose, skin colour, line art, "
        "light and style. Everything else stays pixel-identical. Do not crop, zoom, shift or restyle anything. No text. "
        "Change ONLY this: ")
J = []
def job(i, prompt, refs, out, aspect="1:1", full=False):
    J.append({"id": i, "prompt": (FULL if full else FACE) + prompt, "refs": refs, "out": WB + out, "aspect": aspect})

if sys.argv[1] == "crops":
    for n, (p, b) in CROPS.items():
        Image.open(B + p + ".png").convert("RGB").crop(b).resize((1024, 1024), Image.LANCZOS).save(WB + f"in/{n}.png")
    sys.exit()

DRY = (" His eyes stay dry: no tears, no wet shine. No red anywhere on the face: no blush, no red cheeks, no red "
       "under the eyes. His LEFT-of-picture eye stays golden yellow, the other eye brown.")
KEEP = " His hair, nose, ears, face outline, shirt and hand do not change."
a, b, h = WB + "in/f44a.png", WB + "in/f44b.png", WB + "in/h44a.png"
# ---- 44 face 04a (calm, eating, looking down at the piece) ----
job("44a-chew1", "he is CHEWING with his mouth closed: lips together, the mouth line a little shorter and pushed "
    "forward, the jaw and the cheek near the mouth slightly fuller as if food is inside. No smile. Eyes and eyebrows "
    "do not change." + DRY + KEEP, [a], "out44/a-chew1.png")
job("44a-chew2", "he is CHEWING with his mouth closed: the jaw a little LOWER than normal (the chin slightly longer), "
    "lips still together and soft, a small soft fold under the lower lip. No smile. Eyes and eyebrows do not change."
    + DRY + KEEP, [a], "out44/a-chew2.png")
job("44a-press", "he swallows: his lips are pressed together, the mouth line a little shorter and flatter, the chin "
    "pushed up slightly. No smile. Eyes and eyebrows do not change." + DRY + KEEP, [a], "out44/a-press.png")
job("44a-half", "his eyes are HALF closed in a blink (upper eyelids down past the middle of the irises, still "
    "looking down). Eyebrows and mouth do not change." + DRY + KEEP, [a], "out44/a-half.png")
job("44a-closed", "his eyes are CLOSED in a blink (soft curved closed lids with lashes, looking down). Eyebrows and "
    "mouth do not change. No tears, no red." + KEEP, [a], "out44/a-closed.png")
# ---- 44 face 04b (calm, puzzled, tiny closed smile) ----
KB = (" Calm and a little puzzled: small child mouth, the corners softly up as now, no teeth, no tongue. Eyes and "
      "eyebrows do not change." + DRY + KEEP)
job("44b-half", "his eyes are HALF closed in a blink (upper eyelids down past the middle of the irises, still "
    "looking down). Eyebrows and mouth do not change." + DRY + KEEP, [b], "out44/b-half.png")
job("44b-closed", "his eyes are CLOSED in a blink (soft curved closed lids with lashes, looking down). Eyebrows and "
    "mouth do not change. No tears, no red." + KEEP, [b], "out44/b-closed.png")
job("44b-slight", "his mouth is SLIGHTLY open while talking: a small dark gap between the lips." + KB, [b], "out44/b-slight.png")
job("44b-aa", "his mouth is OPEN as saying 'aa': the lower lip dropped, dark inside, small and child-sized (not "
    "wide)." + KB, [b], "out44/b-aa.png")
job("44b-ee", "his mouth is NARROW as saying 'ee': a thin wide dark gap, the jaw almost closed." + KB, [b], "out44/b-ee.png")
job("44b-smile2", "his closed small smile grows a touch: both mouth corners a little higher and the lips a little "
    "wider, still closed, still small and soft (a quiet happy surprise, not a grin). Eyes and eyebrows do not change."
    + DRY + KEEP, [b], "out44/b-smile2.png")
# ---- 44 hand + bite (crop with the hand, the piece and the lower face), edits of 04a ----
HK = (" His RIGHT hand (at the left of the picture): a child's hand, five fingers, the same fingers and the same pinch "
      "as now (thumb and fingertips holding the piece of paratha with potato), the same short sleeve and forearm. His "
      "head, hair, eyes, eyebrows, nose and face outline do not move at all." + DRY)
job("44h1", "his hand has moved UP a little and toward his mouth: the piece of paratha is now half way between where "
    "it is and his lips (about 25 pixels higher and 20 pixels to the right in this crop); his mouth stays closed." + HK,
    [h], "out44/h1.png")
job("44h2", "his hand has moved up so the piece of paratha just TOUCHES his lips (its corner at the middle of his "
    "mouth); his lips are still closed." + HK, [h], "out44/h2.png")
job("44h3", "his hand has moved up so the piece of paratha is AT his mouth and his lips are OPEN around its corner "
    "(taking a bite: a small dark opening, the corner of the piece going between his lips, no teeth showing)." + HK,
    [h], "out44/h3.png")
job("44h4", "his hand has moved up so the piece of paratha is AT his mouth and his lips are CLOSED on its corner "
    "(biting: the corner of the piece hidden between his closed lips)." + HK, [h], "out44/h4.png")
job("44h5", "he has just taken a bite: his hand is slightly lower than the piece at his lips, a little up and right "
    "of where it is now, and the piece of paratha is SMALLER, one corner bitten off (a small curved bite edge). His "
    "lips are closed, chewing." + HK, [h], "out44/h5.png")
job("44h6", "the piece of paratha in his fingers is SMALLER, one corner bitten off (a small curved bite edge where "
    "the top right corner was); his hand stays exactly where it is now. His lips are closed." + HK, [h], "out44/h6.png")
# ---- 62 blinks ----
bo, bu = WB + "in/boy62.png", WB + "in/bully62.png"
WET = (" His eyes stay WET as now (the shine and the thin tear lines on his cheeks stay), but no red anywhere: no red "
       "rims, no blush, no red under the eyes. The picture-left eye stays golden yellow, the other brown. His small "
       "smile does not change.")
job("62boy-half", "his eyes are HALF closed in a blink (upper eyelids down to the middle of the irises)." + WET + KEEP,
    [bo], "out62/boy-half.png")
job("62boy-closed", "his eyes are CLOSED in a blink (soft curved closed lids with wet lashes)." + WET + KEEP,
    [bo], "out62/boy-closed.png")
KU = " His sulky frown, his eyebrows and his pressed mouth do not change. His hair, ears, face outline and shirt do not change."
job("62bully-half", "his eyes are HALF closed in a slow sulky blink (upper eyelids lower, only a thin sliver of the "
    "irises showing)." + KU, [bu], "out62/bully-half.png")
job("62bully-closed", "his eyes are CLOSED in a blink (thick curved closed lids with lashes)." + KU, [bu], "out62/bully-closed.png")
# ---- 42 lid in-betweens (full frame edits of 02b, 02a as the start pose) ----
L = (" Top view. The tin box with the folded paratha and the potato sabzi, the red checked cloth and the desk stay "
     "EXACTLY as in image 1 (nothing on them moves). The lid is the same lid (same size, shape, dents and rust) as in "
     "both images. Child hands, five fingers each, the same torn grey sleeves as image 2. Matte, nothing shiny.")
job("42i1", "the lid is ONE THIRD of the way from its place in image 2 (resting a crack open on the box, both his "
    "hands on its two sides) to its place in image 1 (lifted off, held up at the top): it is lifted a little above the "
    "box and tilting up at its far (top) edge, still over the top of the box and hiding the back part of the food; "
    "BOTH his hands hold its two short sides (the picture-left hand on the left side, the picture-right hand on the "
    "right side), coming from the top corners as in image 2." + L,
    [B + "S4-02b.png", B + "S4-02a.png"], "out42/i1.png", "9:16", True)
job("42i2", "the lid is TWO THIRDS of the way from its place in image 2 (resting on the box) to its place in image 1 "
    "(held up at the top): lifted up and moved toward the top of the picture, the whole box and food now visible "
    "below it, tilted a little; his picture-left hand holds its upper left corner as in image 1, his picture-right "
    "hand has let go and is moving away up to the top right corner (only the hand and sleeve at the top right edge)."
    + L, [B + "S4-02b.png", B + "S4-02a.png"], "out42/i2.png", "9:16", True)
job("42i0", "the lid is lifted slightly more open than in image 2: its near (bottom) edge still resting on the front "
    "of the box, its far (top) edge raised so the gap shows more of the paratha and sabzi; BOTH his hands on its two "
    "short sides exactly as in image 2." + L, [B + "S4-02b.png", B + "S4-02a.png"], "out42/i0.png", "9:16", True)
json.dump({"jobs": J}, open(WB + f"jobs-{sys.argv[1]}.json", "w"), indent=1)
print(len(J), "jobs")
