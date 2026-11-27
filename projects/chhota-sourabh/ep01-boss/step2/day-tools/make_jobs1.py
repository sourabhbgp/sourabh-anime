#!/usr/bin/env python3
"""Batch 1 of the day agent's Codex edits: writes crops + step2/day-work/jobs1.json."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import comp

EP = Path(__file__).resolve().parents[2]
W = EP / "step2/day-work"
REL = "projects/chhota-sourabh/ep01-boss/"
F = lambda n: REL + f"board/frames/S1-{n}.png"
PLATE09 = REL + "board/plates/S1-09-plate.png"

KEEP = ("IN-PLACE EDIT of image 1, a frame from our anime cartoon. Return the SAME picture: same framing and size, same "
        "camera, same line art, colours, light, style and every object exactly where it is. Change ONLY this: {c} "
        "Everything else stays identical. Do not crop, zoom, shift, recolour or restyle anything. No text.")

CROPS = {  # name: (frame, box)
    "01-eyes": ("01", (150, 780, 650, 1280)),
    "03-head": ("03", (230, 380, 750, 900)),
    "04-face": ("04", (300, 320, 660, 680)),
    "06-mum": ("06", (130, 520, 530, 920)),
    "08-boy": ("08", (590, 560, 890, 860)),
    "08-mum": ("08", (150, 480, 450, 780)),
    "11-boy": ("11", (560, 560, 880, 880)),
}
BOY = "the little boy (about 5, chibi anime, spiky black hair)"
MOUTH = {
    "closed": "his mouth is CLOSED: lips together, a small {m} closed mouth in the same place and size.",
    "slight": "his mouth is only slightly open: a small gap between the lips, as on 'm' going into a vowel.",
    "o": "his lips make a small round 'o' shape (as saying 'o'), same mouth position.",
    "ee": "his mouth is open in a wide flat 'ee' shape, upper teeth showing, same mouth position.",
}
jobs = []
def job(i, prompt, refs, aspect, shot):
    (W / shot).mkdir(parents=True, exist_ok=True)
    jobs.append({"id": i, "prompt": KEEP.format(c=prompt), "refs": refs, "aspect": aspect,
                 "out": REL + f"step2/day-work/{shot}/{i}.png"})

for name, (fr, box) in CROPS.items():
    shot = name[:2]
    (W / shot).mkdir(parents=True, exist_ok=True)
    comp.crop(str(EP / f"board/frames/S1-{fr}.png"), box, str(W / shot / f"in-{name}.png"))
cr = lambda name: REL + f"step2/day-work/{name[:2]}/in-{name}.png"

# 01
job("01-hand-lift", "Papa's hand on the boy's head lifts about 3 cm up off the hair (a pat starting): palm still facing down, "
    "fingers relaxed and slightly curled, the hair under it springs up a little; the wrist and watch follow the hand, the "
    "shirt sleeve stays. The boy's face does not change.", [F("01")], "9:16", "01")
job("01-hand-mid", "Papa's hand on the boy's head lifts only about 1 cm off the hair (palm down, fingers relaxed), "
    "wrist and watch follow; the boy's face does not change.", [F("01")], "9:16", "01")
job("01-eyes-closed", "the boy BLINKS: both eyes fully closed, each drawn as a soft curved lash line in the same place; "
    "brows, smile and everything else unchanged.", [cr("01-eyes")], "1:1", "01")
job("01-eyes-half", "the boy's eyes are HALF closed mid-blink: upper lids down to the middle of the irises, irises still "
    "looking up; brows, smile and everything else unchanged.", [cr("01-eyes")], "1:1", "01")
# 02
job("02-swing-fwd", f"only the lower legs and bare feet of {BOY} on the chair: both lower legs swing FORWARD toward the camera "
    "from the knees, feet a little higher and closer, soles starting to show; knees, thighs and shorts unchanged; the "
    "chair and floor unchanged.", [F("02")], "9:16", "02")
job("02-swing-back", f"only the lower legs and bare feet of {BOY} on the chair: both lower legs swing BACK under the seat "
    "from the knees, feet pulled back toward the chair and a little higher; knees, thighs and shorts unchanged; the chair "
    "and floor unchanged.", [F("02")], "9:16", "02")
# 03 (crop of the head, sunglasses stay on)
for k, v in MOUTH.items():
    job(f"03-{k}", "on the boy's face only: " + v.format(m="proud, smug") + " Sunglasses, head, hair and arms unchanged.",
        [cr("03-head")], "1:1", "03")
job("03-chin-aa", "the boy lifts his CHIN a little: his whole head tilts back slightly (about 5 degrees), proud, the "
    "same face with the same sunglasses and the same wide-open laughing mouth; hair moves with the head; shoulders, "
    "arms and chair unchanged.", [cr("03-head")], "1:1", "03")
job("03-chin-closed", "the boy lifts his CHIN a little: his whole head tilts back slightly (about 5 degrees), proud, the "
    "same sunglasses, mouth CLOSED in a smug proud smile; hair moves with the head; shoulders, arms and chair unchanged.",
    [cr("03-head")], "1:1", "03")
job("03-chin-slight", "the boy lifts his CHIN a little: his whole head tilts back slightly (about 5 degrees), proud, the "
    "same sunglasses, mouth only slightly open; hair moves with the head; shoulders, arms and chair unchanged.",
    [cr("03-head")], "1:1", "03")
job("03-feet-up", "only the boy's two bare feet in the foreground: a happy little kick: both heels lift about 2 cm off the "
    "cushion and the toes curl up and spread; soles still face the camera, same size; legs, cushion and chair unchanged.",
    [F("03")], "9:16", "03")
# 04
job("04-brow", "on the woman's face only: ONE eyebrow (the one on picture-right) arches clearly UP in a 'really?' look, the "
    "other brow lifts a little; eyes still look at the camera; the small closed smile unchanged.", [cr("04-face")], "1:1", "04")
job("04-brow-down", "on the woman's face only: ONE eyebrow (the one on picture-right) arches clearly UP in a 'really?' look, "
    "the other brow lifts a little; her eyes now look DOWN at the phone in her hands (irises low, upper lids lowered a "
    "little); the small closed smile unchanged.", [cr("04-face")], "1:1", "04")
job("04-closed", "on the woman's face only: she BLINKS, both eyes fully closed as soft curved lash lines; brows and the "
    "small closed smile unchanged.", [cr("04-face")], "1:1", "04")
job("04-half", "on the woman's face only: her eyes are HALF closed mid-blink (upper lids down to the middle of the irises); "
    "brows and the small closed smile unchanged.", [cr("04-face")], "1:1", "04")
# 06
job("06-eyes-up", "on the woman's face only: her eyes look UP from the phone toward picture-right (to the boy near the "
    "camera), irises in the upper right of the eyes; head, smile and hands unchanged.", [cr("06-mum")], "1:1", "06")
job("06-thumb", "only her thumb on the phone: her thumb is on the screen higher up, mid-swipe (scrolling up), slightly bent; "
    "the phone, both hands' other fingers, face and clothes unchanged.", [cr("06-mum")], "1:1", "06")
job("06-head-tilt", f"only the head of {BOY} seen from behind on the right: a small curious head TILT, the top of his head "
    "leans about 6 degrees toward picture-left; his hair and the sunglasses on his head move with the head; his t-shirt, "
    "collar and shoulders unchanged; the woman and room unchanged.", [F("06")], "9:16", "06")
# 08 boy mouths (crop) + arm (full) + Mummy (crop)
for k, v in MOUTH.items():
    job(f"08-{k}", "on the boy's face only: " + v.format(m="stern, pouty") + " Eyes, frown, head and hair unchanged.",
        [cr("08-boy")], "1:1", "08")
job("08-arm-hip", "only the boy's raised arm (his right arm, picture-left, the one with the raised index finger): the arm is "
    "DOWN, the hand a fist resting on his hip, the same as his other arm; no raised finger. Everything else unchanged.",
    [F("08")], "9:16", "08")
job("08-arm-mid", "only the boy's raised arm (his right arm, picture-left): the arm is HALF way up, elbow bent at his side, "
    "the fist at chest height with the index finger starting to point up. Everything else unchanged.", [F("08")], "9:16", "08")
job("08-wag", "only the boy's raised hand (his right hand, picture-left, index finger up): the hand and finger tilt about "
    "20 degrees toward picture-left in a scolding wag, same arm, same height. Everything else unchanged.",
    [F("08")], "9:16", "08")
job("08-mum-smile", "on the woman's face only: her amused smile WIDENS: a bigger closed-mouth smile, cheeks lift a little, "
    "eyes stay open and look at the boy; brows unchanged.", [cr("08-mum")], "1:1", "08")
job("08-mum-closed", "on the woman's face only: she BLINKS, both eyes fully closed as soft curved lash lines; brows and "
    "smile unchanged.", [cr("08-mum")], "1:1", "08")
# 09 hand action on the empty plate (image 2 = the arm and hand look)
HAND = ("Draw the woman's right forearm and hand coming in from the top right edge, the same arm, sleeve, gold bangle, "
        "skin and hand as image 2, five fingers, thumb on the near side. ")
job("09-a", "the PHONE is no longer on the table: " + HAND + "Her hand holds the black phone face-down by its edges about "
    "12 cm ABOVE the table, over the spot where it lies in image 1, phone level, a soft shadow below it.",
    [PLATE09, F("09m")], "9:16", "09")
job("09-b", "the PHONE is no longer on the table: " + HAND + "Her hand holds the black phone face-down by its edges about "
    "3 cm ABOVE the table, over the spot where it lies in image 1, about to set it down, its shadow close under it.",
    [PLATE09, F("09m")], "9:16", "09")
job("09-c", HAND + "Her hand rests flat on top of the phone lying on the table, exactly as image 2 (the phone stays where "
    "it is in image 1).", [PLATE09, F("09m")], "9:16", "09")
job("09-d", HAND + "Her hand has just let go of the phone: it is lifted about 4 cm above the phone, fingers relaxed and "
    "curling slightly, palm down; the phone stays on the table where it is in image 1.", [PLATE09, F("09m")], "9:16", "09")
job("09-e", HAND + "Her hand travels across the table toward the steel plate of biscuits: it is in the air half way "
    "between the phone and the plate, about 6 cm above the table, fingers loosely open; the phone stays on the table.",
    [PLATE09, F("09n")], "9:16", "09")
job("09-f", HAND + "Her hand reaches over the steel plate of biscuits exactly as image 2, fingers open above the biscuits.",
    [PLATE09, F("09n")], "9:16", "09")
job("09-g", HAND + "Her hand reaches over the steel plate of biscuits as image 2 but lower: the tip of her index finger "
    "TOUCHES the rim of the steel plate, other fingers open just above the biscuits.", [PLATE09, F("09n")], "9:16", "09")
# 11
for k, v in MOUTH.items():
    job(f"11-{k}", "on the boy's face only: " + v.format(m="stern") + " Eyes, frown, head and hair unchanged.",
        [cr("11-boy")], "1:1", "11")
job("11-palm-back", "only the boy's outstretched arm (his right arm reaching toward picture-left with the open 'stop' palm): "
    "the arm is pulled BACK, elbow bent close to his side, the open palm held up near his own shoulder, ready to push out; "
    "his other hand stays on his hip; the woman and room unchanged.", [F("11")], "9:16", "11")
job("11-fingers-back", "only the woman's right hand resting on her knee near the boy: her fingers curl back and her hand "
    "pulls in a little toward her body (caught, retreating), five fingers; the boy, his palm and the room unchanged.",
    [F("11")], "9:16", "11")
# 12
job("12-closed", "on the woman's face only: she BLINKS, both eyes fully closed as soft curved lash lines; the held-in "
    "smile, brows and cheeks unchanged.", [F("12")], "9:16", "12")
job("12-press", "on the woman's face only: the held-in laugh grows: lips pressed tighter together with the corners pulled "
    "in, cheeks puffed a little more; eyes still OPEN and smiling with the irises clearly visible; brows unchanged.",
    [F("12")], "9:16", "12")
job("12-snort", "a held-in SNORT of laughter: cheeks puffed full, lips pressed hard shut, eyes squeezed into a smile but "
    "still open with the irises visible, and her shoulders and dupatta lift about 1 cm. Head stays in the same place.",
    [F("12")], "9:16", "12")
# 05 guide
job("05-guide", "Make instead a 4x4 SPRITE SHEET (16 equal cells, read left to right, top to bottom) of this exact locked "
    "camera: the boy in image 1 scoots forward and slides off the front edge of the big chair, drops to the floor, lands "
    "with knees bent, then stands up proud with his hands on his hips as in image 2. Same room in every cell, only the boy "
    "moves. No text, no borders between cells.", [F("05a"), F("05")], "9:16", "05")
json.dump({"jobs": jobs}, open(W / "jobs1.json", "w"), indent=1)
print(len(jobs), "jobs")
