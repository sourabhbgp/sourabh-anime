"""Full-size board redraw from the approved sequence sheets (ART-BRIEF-REDRAW.md).
Usage: python3 redraw.py 1|2|3  -> writes board/jobs-board-17-redraw-w<N>.json
Every frame: 9:16, its sheet cell as the composition guide, approved refs (at most 5 per call).
CAM A closes are edits of S1-01a (the loop frame); CAM B wides are edits of S1-03Wr1; CAM B2 of S1-04Wr2."""
import json, sys
B = "projects/chhota-sourabh/ep02-barber/board"
F = B + "/frames/"
C = B + "/jobs-src/cells/"
MASTER = "brand/characters/chhota-sourabh/master.png"
BOYREF = F + "S0-boy-barber.png"
BARB = B + "/jobs-src/REF-barberB+body+brush.png"   # barber B face sheet on top, body/hands sheet + brush sheet below
SHOP = B + "/jobs-src/REF-shop-A+C.png"
A0 = F + "S1-01a.png"

STYLE = ("Finished full colour illustration in the same anime style as the attached sheets: clean dark ink outlines, flat cel "
 "colour, one or two shade tones. Vertical 9:16. NO text anywhere: no panel number, no letters, no captions, no logo. ")

BOY = ("THE BOY: Chhota Sourabh exactly as on the attached boy sheets: about 4 years old, round soft cheeks, small nose and "
 "mouth, messy spiky black hair mid-haircut (top messy and spiky with one fringe strand between the eyes, sides above "
 "the ears shorter). His RIGHT eye is gold (#EAA81A), on the picture-LEFT when he faces us; his LEFT eye is brown "
 "(#663928). Off-white barber cape tied at the neck; BOTH HANDS STAY UNDER THE CAPE, never visible. Short black cut-hair "
 "clippings stuck on his face: separate short curved strokes, each a third to half an eye long, irregular, in loose "
 "uneven groups, a few sticking out past the outline of the cheek and nose, on the nose, both cheeks, forehead, upper "
 "lip and chin, none on the eyes; NEVER straight horizontal crease lines across the nose bridge; many clippings on the "
 "cape. HE DOES NOT SMILE: mouth small and quiet, corners level or a little down, never upturned. His head turns and "
 "tips toward what he looks at and BOTH his pupils point exactly at that thing: eyes OPEN with the whites and irises "
 "clearly visible (unless the text says shut). No sweat drops, blush lines, veins or sparkles. ")

DRY = "Eyes dry: no tears, no wet streaks or shine on the cheeks. "
BRIM = ("His eyes are FILLED with water: a thin glossy line of tears lying along the WHOLE length of each lower lid, from "
 "the inner corner to the outer corner, evenly, brimming right up to the edge, with big wet highlights in the irises; "
 "NOTHING falls or hangs: no drop, no bead at the corner, no streak, cheeks completely dry. ")

BARBER = ("THE BARBER exactly as on the attached barber sheet (grey handlebar face on top, body and hands below): about 50, "
 "tall and lean, warm brown skin, long hard face with deep frown lines, heavy-lidded narrow eyes, thick grey brows, a big "
 "curled GREY handlebar moustache, grey hair slicked straight back; pale blue small-check half-sleeve shirt, black comb in "
 "the breast pocket, small white napkin over his LEFT shoulder, dark trousers with a black belt. Steel kada and a thin red "
 "thread on his LEFT wrist only, nothing on the right wrist. Stern-looking but not cruel, absorbed in his work. HE NEVER "
 "LOOKS AT THE BOY'S FACE and never at the viewer. Normal arm length and hand size; he never rests a flat palm on the "
 "boy's head. No glasses. ")

BRUSH = ("THE BRUSH exactly as on the attached brush sheet: a barber's neck brush with a round soft pure white bristle dome "
 "(about as wide as a man's fist) on a glossy red handle with a round red base. It NEVER touches the boy, his hair or his cape. ")

CHECK = (" Before finishing check: the boy does not smile; his hands are not visible; the barber's eyes are not on the boy; "
 "kada and red thread on the barber's LEFT wrist; no extra or missing hand; every hand joined to an arm and a body; no text.")

SHOPTXT = ("THE SHOP as in the attached shop views: pale green walls with cream tiles on the lower half, wooden waiting bench, "
 "hairstyle chart and calendar on the back wall, wall fan, ceiling fan and tube light, the open shop front with warm "
 "morning daylight at the far picture-LEFT, grey floor, maroon barber chair with chrome arms and a wooden plank across "
 "the arms on which the boy sits. The mirror is behind the camera and never seen. ")

def job(id, prompt, refs, note):
    return {"id": id, "out": F + id + ".png", "refs": refs, "note": note, "prompt": STYLE + prompt + CHECK}

# CAM A closes: edits of S1-01a. Refs: S1-01a, the cell, boy sheet, master, barber sheet.
CAMA = ("Edit image 1. Keep EXACTLY the same camera, framing, size of the boy, shop background (bench, chart, calendar, wall "
 "fan, tube light, shop front), chair, cape folds, light and the same cut-hair clippings on his face as image 1 (same "
 "count, same places). Image 2 is only a rough guide for the head pose and the face; do not copy its framing or its "
 "number. ")

def w1():
    J = []
    J.append(job("S1-03r1", CAMA +
     "CHANGES: (1) The barber's flat palm leaves the top of the head: now only his two hands at work at the top edge of the "
     "frame: his LEFT hand's fingers (kada and red thread on that wrist) lift one spike of hair between two fingers at the "
     "top of the head, his RIGHT hand with the long steel scissors snips the spike tips at the top-right. No face of the "
     "barber, only hands and forearms entering from the top-right. (2) The boy's HEAD is tipped DOWN about 15 degrees and "
     "turned about 15 degrees to picture-LEFT, toward a brush that is off frame, low at picture-left. Both irises in the "
     "lower-LEFT corners of the eyes, aimed at it; upper lids follow the gaze down but the whole iris and both highlights "
     "show; eyes clearly OPEN. Inner ends of the brows lifted a little, not pinched. Lips pressed shut, mouth small and "
     "flat, corners a hair down. Longing, very still. " + BOY + DRY + BARBER,
     [A0, C + "hope-1.png", BOYREF, MASTER, BARB], "H1 longing: head down-left to the brush, edit of S1-01a; hands at work at the top, no palm"))
    J.append(job("S1-03Wr1",
     "A WIDE shot from the counter: camera at counter height, looking up about 8 degrees into the shop, the mirror behind "
     "the camera. Use image 1 as the composition guide (but FRAME TIGHTER: the boy bigger) and ignore its panel number. "
     "FOREGROUND: the brush BIG at the bottom picture-LEFT (x 6 to 28 % of the width, dome 58 to 72 % from the top), "
     "standing upright on its red base, its base cut by the bottom edge, slightly soft, catching the street daylight, the "
     "brightest warm thing in the room; no counter line across the frame. MIDDLE: the boy on the plank in the chair at x "
     "about 44 %, seen from the lap up, his head 34 to 48 % from the top, his FACE about 20 % of the frame width. His head "
     "is tipped DOWN and turned to picture-LEFT toward the brush; both eyes OPEN, whites and irises visible, both irises in "
     "the lower-left corners on the brush; brows softly lifted; lips pressed shut, mouth small and flat. RIGHT: the barber "
     "WHOLE at picture-right (x 60 to 96 %), a little behind the side of the chair, seen from the belt up, his head and "
     "face inside the frame (8 to 24 % from the top), three quarter toward picture-left, head bent over the boy's hair, "
     "eyes on his scissor tips; his LEFT fingers lift a lock of the boy's hair, his RIGHT hand cuts with long steel "
     "scissors above the boy's head. Behind: the bench, the hairstyle chart, the calendar, the bright shop front at the far "
     "picture-left. " + SHOPTXT + BOY + DRY + BARBER + BRUSH,
     [C + "hope-2.png", BOYREF, MASTER, BARB, SHOP], "CAM B master wide: H1 small, head down-left on the brush, barber whole cutting"))
    J.append(job("S1-04r1", CAMA +
     "CHANGES: (1) Remove both of the barber's hands and the scissors from the top of the head. (2) At the far RIGHT edge "
     "of the frame, high, the barber's RIGHT hand holds the brush upright by its red handle, carrying it up and out of the "
     "top-right corner (forearm and checked sleeve entering from the right edge); the white dome is at about the height of "
     "the boy's forehead, far from him, with a wide gap of plain background (at least a third of the frame width) between "
     "the dome and his face. (3) The boy: chin lifted about 15 degrees, face turned about 10 degrees to picture-right "
     "toward where the brush went; BOTH eyes squeezed shut with small creases at the outer corners; nose scrunched; brows "
     "raised; lips pressed together in a tight perfectly STRAIGHT flat line with NO upward curve at all; shoulders raised "
     "under the cape. Face offered, trusting, waiting to be dusted, like a small boy whose mother comes at him with a wet "
     "towel. " + BOY.replace("eyes OPEN with the whites and irises clearly visible (unless the text says shut)", "here his eyes are shut") + DRY + BRUSH,
     [A0, C + "betrayal-1.png", BOYREF, MASTER, BARB], "F7 face offered, mouth a straight flat line; the brush leaving at the top-right edge"))
    J.append(job("S1-06r1",
     "A CLOSE shot of the boy: camera at his eye height, level, about 20 degrees to his left (east) of front, so his turned "
     "face is nearly toward us. Use image 1 as the composition guide and ignore its panel number. His face about 44 % of "
     "the frame width, centred at x about 44 %, eyes 36 % from the top, the cape shoulders to the bottom edge, the chair "
     "back behind him, the shop behind (bench, hairstyle chart, calendar, bright shop front at the far left). His head is "
     "three quarter to picture-RIGHT; both irises in the right corners of the eyes, on the man beside him; eyes wide and "
     "round, whites and irises clearly visible; brows raised and pulled together at the inner ends; mouth a small soft "
     "oval, a little open; completely still: stunned. AT THE RIGHT EDGE ONLY a THIN, soft, out-of-focus slice of the "
     "barber (no more than 15 % of the frame width): his checked shoulder with the napkin and the side of his bowed head "
     "with the grey hair and the end of the grey moustache in profile, looking DOWN at his own arm, away from the boy. No "
     "hand and no brush near the boy. " + SHOPTXT + BOY + DRY + BARBER,
     [C + "betrayal-3.png", BOYREF, MASTER, BARB, SHOP], "F10 stunned (CAM E); thin soft barber slice at the right edge"))
    J.append(job("S1-08r1", CAMA +
     "CHANGES: (1) The barber's flat palm leaves the head: now only his two hands at work at the top-right edge: his LEFT "
     "fingers (kada and red thread on that wrist) lift one spike between two fingers, his RIGHT hand with the scissors at "
     "the top-right. No barber face. (2) The boy: head facing front, tipped down 5 degrees (as in image 1). Eyes looking "
     "DOWN at his chest, upper lids at about 60 % but irises and highlights clearly visible. Inner ends of the brows raised "
     "and pinched together in the middle. Lips pressed flat into one small straight line, the corners slightly down; chin "
     "smooth and round, not bunched, no pout, no wobble. Hurt, held in: he will not cry. " + BRIM + BOY,
     [A0, C + "betrayal-5.png", BOYREF, MASTER, BARB], "F13 holding it in: brimming eyes as a pool along the whole lower lid, nothing falling"))
    return J

def w2():
    W1 = F + "S1-03Wr1.png"; E1 = F + "S1-06r1.png"; A8 = F + "S1-08r1.png"
    KEEPB = ("Edit image 1. Keep EXACTLY the same camera, framing, shop, chair, cape, brush, light, the barber's body and the "
     "cut-hair clippings on the boy's face. ")
    J = []
    J.append(job("S1-03Wr2", KEEPB +
     "CHANGE ONLY the boy's head and face: his head comes UP and turns to picture-RIGHT toward the barber's face, chin "
     "lifted about 10 degrees. Both eyes very wide and OPEN, whites and irises clearly visible, both irises in the "
     "upper-RIGHT corners, the pupils aimed exactly at the barber's face. Both brows raised high with the inner ends up. "
     "Lips pressed tight and small. Shoulders raised a touch. Hope with a little fear: 'will you?'. The barber does NOT look "
     "back: his eyes stay on his scissor tips. Image 2 is a guide for the head pose only. " + BOY + DRY,
     [W1, C + "hope-3.png", BOYREF, MASTER, BARB], "H3 'will you?': head up-right at the barber, who does not look back"))
    J.append(job("S1-04Wr1", KEEPB +
     "CHANGE ONLY the boy's head, face and shoulders: his head goes back DOWN and turned to picture-LEFT toward the brush, a "
     "little lower than in image 1; both eyes OPEN, whites and irises visible, both irises in the lower-left corners on "
     "the brush; upper lids a little lower; inner ends of the brows a little higher; mouth closed and flat; shoulders sunk "
     "a little lower. Hope again, smaller, quieter. Image 2 is a guide for the head pose only. " + BOY + DRY,
     [W1, C + "hope-5.png", BOYREF, MASTER, BARB], "H4 hope again, smaller: head back down on the brush, shoulders lower"))
    J.append(job("S1-04Wr2",
     "Same shop, same boy, same barber, same brush as image 1, but the camera has turned about 20 degrees to picture-RIGHT "
     "toward the barber (still at counter height, looking up a little). Image 2 is the composition guide (ignore its "
     "number). The barber has STEPPED FORWARD to the counter beside the chair and BENT at the waist: his body comes toward "
     "us and fills the RIGHT half of the frame, his head and face in the upper right, eyes looking DOWN at the counter and "
     "the brush. The steel scissors lie flat on the counter at the bottom right. His RIGHT hand, on a SHORT BENT arm "
     "directly below his shoulder, closes round the red handle of the brush, which stands at the bottom centre-left. His "
     "LEFT hand hangs at his side (kada and red thread on that wrist). The boy sits in the chair further back at "
     "centre-left, his face about 18 % of the frame width, fully visible (not hidden by the barber): his head has come UP "
     "and turned toward the hand on the brush; eyes wide OPEN, whites and irises visible, both pupils on the brush; brows "
     "high; lips sealed; cheeks a little full, breath held. It is for him. " + SHOPTXT + BOY + DRY + BARBER + BRUSH,
     [W1, C + "hope-6.png", BOYREF, MASTER, BARB], "CAM B2 master: the barber steps in, bends, takes the brush; H5 eyes wide on it"))
    J.append(job("S1-06r2",
     "Edit image 1. Keep EXACTLY the same camera, framing, shop, cape, chair and the cut-hair clippings on his face (every "
     "clipping where it was). CHANGES: the barber's slice at the right edge is gone (he has walked off toward the counter). "
     "The boy's head tips DOWN and turns to picture-LEFT, following something that went down and to picture-left out of "
     "the frame; eyes OPEN, whites and irises visible, both irises in the lower-left corners; inner ends of the brows rising "
     "and pinched; mouth closed, corners turned down; shoulders sinking. Loss. " + BOY + DRY,
     [E1, BOYREF, MASTER], "F12 loss: head and eyes follow the brush down-left; barber slice gone"))
    J.append(job("S1-08r2",
     "Edit image 1. Keep EXACTLY the same camera, framing, shop, cape, chair, the boy's brimming eyes, brows and mouth, and "
     "the cut-hair clippings on his face. CHANGES: (1) The barber BENDS IN at picture-right to check the side above the "
     "boy's ear: his head and face come into the upper RIGHT of the frame, a little soft, three quarter toward picture-left, "
     "eyes looking down at the hair by the boy's ear, about 20 cm from the boy, not seeing him; his RIGHT hand with the "
     "scissors near that ear (blades away from the skin), LEFT fingers lifting a lock on the top of the head. Use image 2 "
     "as the guide for the barber's face. (2) The boy's head turns about 10 degrees to picture-RIGHT and both irises slide "
     "to the far upper-RIGHT corners, onto the barber's face beside him; upper lids a little lowered but irises clearly "
     "visible; brows still raised and pinched in the middle, never lowered; same small flat closed mouth. Wounded, not "
     "sassy. " + BRIM + BOY + BARBER,
     [A8, C + "betrayal-6.png", BOYREF, MASTER, BARB], "F14 the hurt side look at the barber bending in beside him"))
    J.append(job("S1-08r3",
     "Edit image 1. Keep EXACTLY the same camera, framing, shop, cape, chair, the boy's head, brimming eyes, brows, mouth "
     "and the cut-hair clippings. CHANGE ONLY: the barber's hands and scissors are gone from the top of the frame (he has "
     "straightened up out of the picture); fill that area with the boy's hair and the shop background exactly as around "
     "it. " + BRIM,
     [A8, BOYREF], "F15: F13 again, the barber straightened out of frame before the loop"))
    return J

def w3():
    B2 = F + "S1-04Wr2.png"
    J = []
    J.append(job("S1-05r1",
     "Edit image 1. Keep EXACTLY the same camera, framing, shop, chair, the boy's size and place and the cut-hair clippings "
     "on his face. Image 2 is the guide for the barber's action (ignore its number). CHANGES: (1) The barber stands UPRIGHT "
     "at the counter at picture-right, seen from the belt up, whole head and face in frame, three quarter toward "
     "picture-left, head bowed over his OWN LEFT forearm, which he holds level across his own belly (kada and red thread on "
     "that wrist, palm down); his RIGHT hand strokes the white brush along that forearm, a clean stripe of skin behind the "
     "brush and cut hair falling straight DOWN off his arm to the floor. His eyes on his own arm. Nothing of him is near the "
     "boy: a clear band of shop between his elbow and the cape. (2) The brush's place on the counter is EMPTY; only the "
     "scissors lie on the counter at the bottom. (3) The boy: chin down, head turned toward the barber's forearm; both eyes "
     "open wide and round, whites and irises visible, both pupils on the brush on the forearm; brows lifted and pulled "
     "together at the inner ends; mouth fallen open in a small soft oval. Disbelief. " + BOY + DRY + BARBER + BRUSH,
     [B2, C + "betrayal-2.png", BOYREF, MASTER, BARB], "F9 'that is HIS arm': the barber dusts his own forearm at the counter"))
    J.append(job("S1-07r1",
     "Edit image 1. Keep EXACTLY the same camera, framing, shop, chair, the barber's bent body and the cut-hair clippings "
     "on the boy's face. Image 2 is a guide (ignore its number). CHANGES: (1) The barber's RIGHT hand is SETTING the brush "
     "back down on its place on the counter, fingers just opening off the red handle; now a few black cut hairs are caught "
     "in the white bristle tips; the scissors lie beside it, ready to be picked up. His eyes on the counter. (2) The boy: "
     "head tipped DOWN toward the brush's place; eyes OPEN, whites and irises visible, both pupils on the brush; inner ends "
     "of the brows pinched and raised; mouth closed with the corners down; shoulders sunk. Loss: it is going back. "
     + BOY + DRY + BARBER + BRUSH,
     [B2, C + "betrayal-4.png", BOYREF, MASTER, BARB], "F12 small: the brush set back with hairs in its tips; his shoulders sink"))
    return J


def w2b():
    """Second tries after the full-size check of wave 2."""
    W1 = F + "S1-03Wr1.png"; A8 = F + "S1-08r1.png"; S8b = F + "S1-08r2.png"
    J = []
    J.append(job("S1-04Wr2",
     "Same shop, same boy, same chair, same barber, same brush as image 1, but the camera has turned about 20 degrees to "
     "picture-RIGHT toward the barber (still at counter height, looking up a little). Image 2 is a rough guide only (ignore "
     "its number; do NOT copy its long reaching arm). The barber has WALKED to the counter and stands right behind the "
     "brush, BENT forward at the waist, his torso over the counter in the centre-right of the frame, head and face in the "
     "upper centre-right, eyes looking straight DOWN at the brush. The brush stands at the bottom centre of the frame (x "
     "40 to 55 %), DIRECTLY BELOW his right shoulder: his RIGHT arm hangs down from that shoulder, elbow a little bent, "
     "forearm almost vertical, a SHORT normal arm, and his RIGHT hand closes round the red handle from above. The arm does "
     "NOT reach sideways or across the frame. The steel scissors lie flat on the counter just to the right of the brush. "
     "His LEFT hand hangs at his side or rests on the counter edge (kada and red thread on that wrist). The boy sits in the "
     "chair further back at picture-LEFT (x 15 to 38 %), his face about 18 % of the frame width, fully visible, not hidden "
     "by the barber: his head has come up a little and turned toward the brush in the barber's hand, down and to "
     "picture-right; eyes wide OPEN, whites and irises visible, both pupils aimed DOWN-RIGHT at the brush; brows high; lips "
     "sealed; cheeks a little full, breath held. It is for him. " + SHOPTXT + BOY + DRY + BARBER + BRUSH,
     [W1, C + "hope-6.png", BOYREF, MASTER, BARB], "CAM B2 master try 2: barber bent over the brush, short arm below the shoulder; boy's eyes on the brush"))
    J.append(job("S1-08r2",
     "Edit image 1. Keep EVERYTHING exactly the same (camera, shop, boy, his brimming eyes, his side look, the barber's "
     "face and body) except the barber's two hands. FIX THE HANDS: the barber's LEFT hand is the one with the steel kada and "
     "the red thread; it holds NO scissors: its fingers gently lift a small lock of hair just above the boy's ear. His "
     "RIGHT hand (no kada, no thread, bare wrist) holds the steel scissors near the top of the boy's head, blades pointing "
     "up and away from the skin, about to snip a spike. Each hand joined to its own arm and shoulder. " + BRIM,
     [S8b, BARB], "F14 try 2: scissors moved to the barber's RIGHT hand, kada hand lifts a lock"))
    J.append(job("S1-08r3",
     "Edit image 1. Keep EVERYTHING exactly the same (camera, shop background, the boy's head, his brimming eyes, brows, "
     "mouth, the cut-hair clippings, the barber's checked shirt torso standing at the right edge) and change ONLY this: "
     "the barber's two hands, forearms and the scissors are gone from above the boy's head (his arms are down at his "
     "sides, out of the frame); fill that area with the boy's hair and the same wall behind exactly as around it. Do NOT "
     "add any new furniture. " + BRIM,
     [A8, BOYREF], "F15 try 2: hands gone, barber torso kept at the right edge as in S1-01a"))
    return J

if __name__ == "__main__":
    n = sys.argv[1]
    jobs = {"1": w1, "2": w2, "2b": w2b, "3": w3}[n]()
    if len(sys.argv) > 2:
        keep = set(sys.argv[2].split(","))
        jobs = [j for j in jobs if j["id"] in keep]
    out = f"{B}/jobs-board-17-redraw-w{n}.json"
    json.dump({"defaults": {"aspect": "9:16", "board": B}, "jobs": jobs}, open("../../../../../" + out if False else out, "w"), indent=1)
    print(out, len(jobs))
