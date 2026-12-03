"""Writes the Scene 4 Codex job files (art/s4/jobs-copy-s4*.json). Run from anywhere.
Base frames (01a, 02a, 04a) copy the reference with our approved set-ups as framing refs; every other frame is an
in-place edit of its shot's a frame (then registered with art/s3/register_b.py)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
P = "projects/reel13-story-copy"
R = lambda t: f"{P}/ref/copy/c{t}.png"
F = lambda n: f"{P}/board/frames/{n}.png"

COPY = ("The FIRST image is the REFERENCE FRAME to copy: copy its camera angle, staging, body poses, hand positions, "
 "expressions, eye-lines and lighting mood as exactly as possible. Redraw it as a VERTICAL 9:16 frame in OUR anime style "
 "(clean ink outlines, flat cel colour with one or two shade tones, the same style as the attached frames and sheets) with OUR "
 "characters, props and place from the other attached images. Ignore any text, subtitle or watermark in the reference. ")
WORLD = ("Indian version, a POOR government school. DAY THREE, a dry sunny day: warm low GOLDEN sun pours through the rusty "
 "barred windows on the LEFT, the bar shadows fall in long diagonal gold-and-shadow stripes across the desks and the floor, a "
 "little dust in the light, green trees outside the window, NO rain anywhere, everything dry; exactly the light of the attached "
 "gold classroom sheet. The same classroom as always: peeling damp walls, old scratched wooden desks, cracked cement floor, "
 "ceiling fan, blackboard. Poor, matte, worn: nothing shiny, new or polished. ")
BOY = ("Our boy (the attached boy sheet): 11, messy spiky black hair that never covers his eyes, his RIGHT eye GOLD (on the "
 "picture LEFT when he faces us), his left eye brown, worn greyish off-white hand-me-down school shirt with a darned patch by the "
 "pocket, faded navy shorts, NO backpack and no backpack straps, a child's thin neck. Eyes dry, no tears, no wet shine. ")
BULLY = ("The bully (the attached bully sheet): a big chubby boy, gelled spiky black hair, crisp white school shirt, navy shorts, "
 "black watch on his left wrist; his bright red, yellow and blue three-tier plastic lunch box stacked on his own desk. ")
TIFFIN = ("Our boy's tiffin: the old dull dented steel dabba sitting on the faded red-and-white checked gamchha spread flat on "
 "his desk, matte, not shiny. ")
FOOD = ("Today the food is PERFECT for the first time: two folded parathas, warm GOLDEN with a few small light-brown spots, "
 "soft and NOT burnt (no black anywhere), and yellow aloo sabzi beside them; NO butter on top, no butter cube, at most a "
 "faint matte ghee sheen. ")
END = "No text, no watermark, no subtitles."
LOCK = ("Keep EVERYTHING else exactly the same, pixel for pixel: the camera and framing, the room, desks, window, sun stripes, "
 "light, both boys' head positions, sizes and hair, their clothes, the lunch boxes and the drawing style. ")
KEEP = "No text, no watermark."

def job(id_, refs, prompt, note):
    return {"id": id_, "prompt": prompt, "refs": refs, "aspect": "9:16", "out": F(id_), "note": note}

# ---- batch 1: the three base frames (independent) ----
b1 = [
 job("S4-01a", [R("97.5"), F("S1-02a"), F("S0-class-sun"), F("S0-boy"), F("S0-bully")],
  COPY + WORLD + BOY + BULLY + TIFFIN + "Shot: the SAME camera set-up as our approved frame (the SECOND image): a wide two-shot "
  "at two separate old wooden desks side by side, camera at desk height in front, both boys seen head to toe sitting on their "
  "benches, the barred windows on the left, blackboard and a few classmates far behind. Use the second image ONLY for the camera, "
  "the desks and the two boys' places and looks: its cold rainy light and its open burnt tiffin are WRONG today; today the light "
  "is the warm gold sun of the third image. LEFT desk (by the window): our boy sits upright, the tiffin CLOSED with its lid on, on "
  "the spread gamchha in front of him; both his hands rest flat on top of the closed lid; he looks DOWN at the tiffin, a quiet "
  "worried face, brows a little up at the inner ends, mouth closed, no smile. RIGHT desk: the bully leans on his folded forearms "
  "on his desk toward the boy, his head turned to the boy's closed tiffin, a mean sideways smirk with his mouth OPEN talking "
  "(teeth showing a little), brows pulled down, eyes on the tiffin, waiting to laugh; his three-tier box stacked on his desk on "
  "his right. Gold sun stripes fall across both desks, both tiffins and the boys' arms. " + END,
  "Day 3, gold sun, same classroom: his hands on the closed tiffin, the bully leans in smirking, talks (ref 1:37)"),
 job("S4-02a", [R("104.6"), F("S2-01a"), F("S0-class-top"), F("S0-tiffins")],
  "The FIRST image is the REFERENCE FRAME (the action to copy); the SECOND image is OUR approved frame of the same moment on an "
  "earlier day: copy the SECOND image's camera, framing, tiffin size and place, gamchha and his two hands EXACTLY (a close high "
  "angle, the tiffin filling most of the frame width, hands and tiffin only, no face, no people, nothing else). What is different "
  "today: (1) the light is the warm low GOLDEN sun of the third image (the same desk top in sun): long diagonal stripes of gold "
  "sun and bar shadow fall across the gamchha, the desk, the tiffin and his hands; (2) in the gap under the lid, which is just "
  "coming up from the near side, we glimpse GOLDEN paratha and yellow aloo, NOT black: " + FOOD + "His two child hands (worn "
  "greyish shirt cuffs) lift the lid from the near side, as in the second image. The old dull dented steel dabba on the faded "
  "red-and-white checked gamchha on the old scratched desk. Our anime style, poor and matte, nothing shiny. Vertical 9:16. " + END,
  "Day 3: same lid lift, top view, gold sun bars on the desk (ref 1:44.6)"),
 job("S4-04a", [R("112.0"), F("S1-03a"), F("S0-class-sun"), F("S0-boy"), F("S0-tiffins")],
  COPY + WORLD + BOY + "Shot: the SAME camera set-up as our approved frame (the SECOND image): close on our boy over the bully's "
  "shoulder: the bully's white-shirted shoulder, cheek and ear soft, out of focus and blurred in the RIGHT foreground (no face, "
  "only a soft shape); our boy at the window desk, chest-up, turned three-quarter toward the picture left and down. Use the second "
  "image ONLY for the camera and framing: its rainy light and its burnt food are WRONG today; the light is the warm gold sun of the "
  "third image, gold light on his hair and cheek from the window behind him, sun stripes on the desk. He eats by hand: his RIGHT "
  "hand holds a torn piece of golden paratha with a little yellow aloo on it, just lifted toward his mouth, below his chin; his "
  "eyes are DOWN on the food, lids lowered but the irises visible, the gold eye on the picture LEFT; a quiet, careful face, mouth "
  "closed, no smile. In front of him on the gamchha the open tiffin, its lid lying flat on the gamchha to the LEFT of the tiffin: "
  + FOOD + "Only our boy and the blurred shoulder in frame; the bully's three-tier box may show soft in the right foreground as in "
  "the second image. " + END,
  "Close over the bully's blurred shoulder: he eats a bite of paratha and aloo by hand, eyes down (ref 1:52)"),
]
json.dump({"board": f"{P}/board", "jobs": b1}, open(os.path.join(H, "jobs-copy-s4.json"), "w"), indent=1)

# ---- batch 2: edits of the a frames ----
b2 = [
 job("S4-01b", [F("S4-01a")],
  "EDIT this image. " + LOCK + "Change ONLY these: (1) our boy (left desk) now HESITATES: his hands slide to the near edge of "
  "the closed lid, the fingertips of both hands resting on the lid's front edge, not lifting it yet; his eyes still DOWN on the "
  "tiffin (irises visible under lowered lids), brows up at the inner ends, mouth pressed closed: worried; (2) the bully's mouth "
  "is now CLOSED in a smug side smirk (one corner up), his eyes slid sideways toward the boy's tiffin, waiting. Nothing else "
  "moves. Gold eye stays on the picture LEFT. Eyes dry. " + KEEP,
  "He hesitates, fingers on the lid edge, eyes down; bully side-eye smirk, waiting (ref 1:41)"),
 job("S4-02b", [F("S4-02a"), F("S1-01b")],
  "EDIT the FIRST image (our frame). Keep the camera, framing, the tiffin box's size and place, the gamchha, the desk, the gold "
  "sun stripes, the light and the drawing style exactly the same. Change ONLY the lid and his hands: the lid is now lifted UP and "
  "AWAY to the top of the frame, held by his hand at its edge, exactly where the lid and hand are in the SECOND image (use the "
  "second image ONLY for the lid and hand position: its food and light are wrong). The tiffin is now fully OPEN and we see all "
  "of the food: " + FOOD + "Golden and soft, no black, no char, no burnt spots. " + KEEP,
  "Lid up: golden parathas and aloo, not burnt (ref 1:45.8)"),
 job("S4-03a", [F("S4-01a")],
  "EDIT this image. " + LOCK + "Change ONLY these: (1) our boy's tiffin is now OPEN: its lid lies flat on the gamchha to the LEFT "
  "of the tiffin; inside: " + FOOD + "(2) our boy, head bent down, eyes down on the food (irises visible), picks a torn piece "
  "of golden paratha with his RIGHT hand, his left hand resting on the desk beside the tiffin; a quiet face, mouth closed, no "
  "smile; (3) the bully leans further IN toward the boy's open tiffin, his head lower and closer over the gap between the desks, "
  "staring at the golden food; his smirk is FADING: mouth closed, only a faint leftover smile, brows lifting in surprise. "
  "Gold eye stays on the picture LEFT. Eyes dry. " + KEEP,
  "Two-shot, tiffin open: boy picks a piece, head down; the bully leans in, smirk dropping (ref 1:47)"),
 job("S4-04b", [F("S4-04a")],
  "EDIT this image. " + LOCK + "Change ONLY his eyes, brows and mouth (the head, hand, food and everything else stay): he has "
  "tasted it and is puzzled: his eyes still lowered on the food in his hand (irises visible), brows a little drawn together in "
  "thought, one brow slightly higher; mouth closed with a very small soft smile, both corners lifted only a little, a surprised "
  "gentle face. No big smile, no teeth. Gold eye stays on the picture LEFT. Eyes dry, no tears. " + KEEP,
  "Tastes, puzzled, a very small smile; says his line (ref 1:55)"),
]
json.dump({"board": f"{P}/board", "jobs": b2}, open(os.path.join(H, "jobs-copy-s4-b.json"), "w"), indent=1)

# ---- batch 3: edits of the b-batch frames ----
b3 = [
 job("S4-01c", [F("S4-01b")],
  "EDIT this image. " + LOCK + "Change ONLY our boy's hands and the lid: with both hands at the lid's NEAR edge he starts to "
  "lift it: the near edge of the lid is tilted up a few centimetres, the far edge still resting on the box; only a dark gap under "
  "it, no food visible yet. His face, eyes on the tiffin, and the bully's side-eye smirk stay exactly as they are. " + KEEP,
  "He starts to lift the lid (ref 1:43.5)"),
 job("S4-03b", [F("S4-03a")],
  "EDIT this image. " + LOCK + "Our boy stays EXACTLY as he is. Change ONLY the bully: he sits back UP straight on his bench, "
  "away from the boy, and turns his face away toward the picture RIGHT and a little down, sulking: mouth closed, corners turned "
  "down, lower lip pushed out a little, brows level and heavy, eyes looking down at his own desk, nothing to say. Not angry, no "
  "frown lines, no fist. His arms rest on his own desk beside his three-tier box. " + KEEP,
  "The bully sits back, turns his face away, sulking, nothing to say (ref 1:50)"),
]
json.dump({"board": f"{P}/board", "jobs": b3}, open(os.path.join(H, "jobs-copy-s4-c.json"), "w"), indent=1)
print("ok")

# ---- S4-02b redo: the first edit attached S1-01b too and Codex redrew the whole frame (same as the S3 lesson);
# now an in-place edit of S4-02a only, the lid position in words ----
b3.append(job("S4-02b", [F("S4-02a")],
  "EDIT this image. Keep EVERYTHING exactly the same, pixel for pixel: the camera and framing, the steel box's size, shape and "
  "place, the gamchha, the desk, the gold sun stripes, the light and the drawing style. Change ONLY the lid, his hands and the "
  "food now uncovered: the lid is lifted UP and AWAY, tilted, held at the TOP edge of the frame by his right hand's fingers and "
  "thumb on its edge (only that one hand and his cuff visible at the top; his other hand gone out of frame); the box below is now "
  "fully OPEN and we see all the food inside, the SAME food as the gap shows now: the two folded parathas on the left, warm "
  "GOLDEN with a few small light-brown spots, soft and NOT burnt, and the yellow aloo sabzi on the right; no butter, no black, "
  "no char. " + KEEP,
  "Lid up: golden parathas and aloo, not burnt (ref 1:45.8)"))
json.dump({"board": f"{P}/board", "jobs": b3}, open(os.path.join(H, "jobs-copy-s4-c.json"), "w"), indent=1)
print("ok c")

# ---- food continuity fix (Sourabh 2026-12-02): 03a showed cut triangles; the perfect tiffin is the same in every frame:
# two folded golden parathas + aloo as in 02b. Edit 03a's food only; 03b is rebuilt as the new 03a + 03b's bully box. ----
FIX_FOOD = job("S4-03a", [F("S4-03a"), F("S4-02b")],
  "EDIT the FIRST image. Keep EVERYTHING exactly the same, pixel for pixel: the camera, the room, both boys, their faces, hands, "
  "clothes, the boy's fingers holding the small torn piece, the steel box itself, its lid on the left, the gamchha, the bully's box, "
  "the sun stripes, the light and the drawing style. Change ONLY the food inside the open steel dabba on the boy's desk: replace the "
  "cut paratha triangles with the SAME food as in the SECOND image (use it only for the food): TWO round parathas each folded in "
  "HALF into a half-moon, stacked one over the other on the LEFT of the box, curved edge toward the right, warm GOLDEN with a few "
  "small light-brown spots, soft, not burnt; the yellow aloo sabzi on the RIGHT, as now. No triangles, no butter, no black. "
  "Drawn small at this size, as the box is small in this frame. " + KEEP,
  "Two-shot, tiffin open: boy picks a piece, head down; the bully leans in, smirk dropping (ref 1:47)")
FIX_FOOD["out"] = f"{P}/art/s4/edits/S4-03a-food-raw.png"
json.dump({"board": f"{P}/board", "jobs": [FIX_FOOD]}, open(os.path.join(H, "jobs-copy-s4-food.json"), "w"), indent=1)
print("ok food")

# second food try: the first came out as three rounded pieces; pin the layout of 02b in words
FIX_FOOD2 = job("S4-03a", [f"{P}/art/s4/edits/S4-03a-food-raw.png", F("S4-02b")],
  "EDIT the FIRST image. Keep EVERYTHING exactly the same, pixel for pixel, except the food inside the open steel dabba on the "
  "boy's desk (his hand and the small torn piece he holds stay as they are). The food must be exactly like the SECOND image (use it "
  "only for the food): EXACTLY TWO parathas, each folded in half into a half-moon, lying flat and STACKED: the top half-moon covers "
  "most of the bottom one, the bottom one shows only as a thin second curved edge just below it; their straight folded edges along "
  "the LEFT wall of the box, their curved edges toward the right; together they fill the LEFT two-thirds of the box; warm GOLDEN with "
  "a few small light-brown spots. The yellow aloo sabzi fills the RIGHT third. No third piece, no triangles, no butter, no black. "
  + KEEP,
  "Two-shot, tiffin open: boy picks a piece, head down; the bully leans in, smirk dropping (ref 1:47)")
FIX_FOOD2["out"] = f"{P}/art/s4/edits/S4-03a-food2-raw.png"
json.dump({"board": f"{P}/board", "jobs": [FIX_FOOD2]}, open(os.path.join(H, "jobs-copy-s4-food2.json"), "w"), indent=1)
print("ok food2")
