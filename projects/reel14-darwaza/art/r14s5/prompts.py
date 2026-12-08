import json
P = "projects/reel14-darwaza"
AGE55 = ("She is the woman of image 1 at about 55, a mature woman: face a little longer than a young woman's, cheeks soft but less round, "
 "jaw slightly soft; ONE fine horizontal forehead line; two or three fine crow's-feet lines at each outer eye corner; light smile lines "
 "from the sides of the nose to the mouth corners; a soft warm-brown tired shadow under each eye with one faint crease; no age spot; one "
 "soft crease on the neck; hands smooth. HAIR salt and pepper, about one third grey: mostly dark brown-black with fine grey strands "
 "through the whole head, strongest at the temples and the parting (never one white streak), pulled back with a few loose wisps at the "
 "temple, in one side braid as image 1. Widow: no sindoor, no bindi, no mangalsutra; small stud earrings. Maroon blouse, dusty rose "
 "cotton saree with a maroon border, one thin gold bangle on each wrist.")
STYLE = ("Same anime cel style as both images: clean ink outlines, flat cel colour, one or two shade tones, light warm skin, a light bright "
 "face. Grey hair is neutral grey and silver, never blue or teal. Under-eye shading is soft warm brown, never black arcs. Lines are "
 "thin warm-brown cel lines, not dark scratches. Realistic eye size, warm brown irises with small catchlights. Correct hands: five "
 "fingers each, every hand joined to its arm. No text, no labels.")
DRY = "Eyes dry, no tears, no wet streaks, no red under the eyes, no blush."
GRIP = ("PHONE: a small black keypad mobile (a plain bar phone, about as long as her fingers) held in her LEFT hand (picture right) "
 "pressed flat against her LEFT ear and cheek: its keypad and screen face her cheek and are HIDDEN, so we see only the phone's plain "
 "black BACK and its edge; her four fingers wrap the back of the phone, the thumb along its near edge; the top of the phone at the "
 "top of her ear, the bottom near the corner of her mouth. Her left forearm comes up from below, elbow down, wrist relaxed, the thin "
 "gold bangle on that wrist.")

s501 = ("Image 1 is our woman's approved character sheet at about 55 (the big face at the right is her face; take her face, hair, "
 "clothes from image 1 ONLY). Image 2 is our shot: its camera, framing, room, window, curtains, white plastic chair, the wooden side "
 "stool with the steel tumbler and the framed photo of the boy, her saree, braid, body and right arm. The flat grey area in image 2 is "
 "only a placeholder where her head, hair, left hand and phone go. Draw ONE new 9:16 frame of exactly this shot as a whole new "
 "drawing: same camera position, framing and scale as image 2: medium close-up from chest height, three-quarter front, her head in "
 "the upper left, the top of her hair about 12 percent from the top, her chin at about half the frame height, the side braid over her "
 "right shoulder (picture left) down the front of the saree, the window with the warm evening sky and the leafy curtain at the right, "
 "the stool with tumbler and photo at the right below the window. Evening: warm low sun through the window, warm peach walls, soft "
 "warm light on her face from picture right. " + AGE55 + " FACE: three-quarter toward picture right, head slightly lifted, eyes up "
 "toward picture right, waiting for her son to pick up: inner brows lifted softly, upper lids high with the top of the iris visible "
 "(alert, hopeful, not tired), lips closed and soft, one mouth corner just lifting (a small hope, not a smile). " + GRIP +
 " " + STYLE + " " + DRY)

s506 = ("Image 1 is our woman's approved character sheet at about 55 (the big face at the right is her face; take her face, hair, "
 "clothes from image 1 ONLY). Image 2 is our shot: its camera, framing, the hall, the shut wooden front door, the shoe rack with the "
 "plant, the flower picture, the key hooks, the switch plate, the grey trunk, the runner rug, the sun patches on the floor, the white "
 "plastic chair, the wooden stool with the steel tumbler and the framed photo of the boy, her body, saree, hands and the dark phone in "
 "her lap. The flat grey area in image 2 is only a placeholder where her head and hair go. Draw ONE new 9:16 frame of exactly this "
 "shot as a whole new drawing: same camera position, framing and scale as image 2 (medium seated shot from seated eye height across "
 "the hall), she sits in the chair at picture right, the top of her hair about 13 percent from the top, her chin at about a third of "
 "the frame height, the door small at picture left. Evening: warm low sun from behind the camera, warm orange patches on the floor "
 "and the wall. " + AGE55 + " Her side braid over her right shoulder down the front of the saree as image 2. POSE as image 2: sitting "
 "back in the chair, three-quarter profile facing picture left toward the shut front door, head level, eyes on the door, waiting; "
 "both hands in her lap loosely holding the small black keypad phone, its screen dark and off. FACE: quiet hurt, holding it in: inner "
 "brows lifted a little and together, eyes open on the door, a faint wet glisten on the eyes only (no tear drop, no streak, no red), "
 "lips closed, the mouth corners slightly down. " + STYLE + " No red under the eyes, no blush.")

jobs = []
for v in "AB":
    jobs.append({"id": f"S5-01-{v}", "refs": [f"{P}/board/frames/S0-mummy55b.png", f"{P}/art/r14s5/refs/S5-01-blank.png"],
                 "out": f"{P}/art/r14s5/raw/S5-01-{v}.png", "prompt": s501})
    jobs.append({"id": f"S5-06-{v}", "refs": [f"{P}/board/frames/S0-mummy55b.png", f"{P}/art/r14s5/refs/S5-06-blank.png"],
                 "out": f"{P}/art/r14s5/raw/S5-06-{v}.png", "prompt": s506})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-1.json", "w"), indent=1)

s501b = s501.replace("The flat grey area in image 2 is only a placeholder where her head, hair, left hand and phone go.",
 "The flat grey area in image 2 is only a placeholder where her head, hair, left hand and phone go; the lighter grey oval inside it "
 "marks EXACTLY where her face goes and how big it is: her face (hairline to chin) fills that oval, a LARGE face in this frame.").replace(
 "her head in the upper left, the top of her hair about 12 percent from the top, her chin at about half the frame height,",
 "her head in the upper left, the top of her hair about 12 percent from the top, her eyes at about 35 percent of the frame height, "
 "her chin at about 50 percent of the frame height, her face about a third of the frame width,").replace(
 "head slightly lifted, eyes up toward picture right, waiting for her son to pick up: inner brows lifted softly, upper lids high with "
 "the top of the iris visible (alert, hopeful, not tired), lips closed and soft, one mouth corner just lifting (a small hope, not a smile).",
 "head level (not tipped back), eyes looking a little up toward picture right, listening to the phone ring and waiting for her son to "
 "pick up: inner brows lifted softly and a little together (hopeful, a little anxious), upper lids high with the top of the iris "
 "visible (alert, not tired), lips closed, soft and relaxed, mouth corners level: NO smile.")
AGE62 = ("Change her to the woman of image 2 at about 62: face a little longer and thinner, cheeks less full, a slight softness at the "
 "jaw line (a hint of jowl), TWO fine horizontal forehead lines, deeper crow's feet, soft warm-brown under-eye bags with a crease, "
 "one small light-brown age spot at her temple as image 2, two soft creases on the neck; HAIR mostly grey and silver with a little "
 "dark left underneath, pulled back softly into a low bun at the nape as image 2 (no braid: where the braid lay over her shoulder, "
 "the saree pallu and blouse show as they lie), a few loose grey wisps at the temple; her hands a little thinner with the first faint "
 "veins, no bangles; the same saree a little more faded dusty pink as image 2.")
s506_62 = ("Edit image 1 in place. Image 2 is the same woman's approved character sheet at about 62. Keep the camera, the framing, "
 "the whole hall, the door, the rack, the trunk, the rug, the sun patches, the chair, the stool, the tumbler and the photo EXACTLY as "
 "image 1, pixel for pixel, and keep her pose, her head position, size and angle, her sitting body, her hands in her lap holding the "
 "small black keypad phone (screen dark), the saree's folds and the evening light on her EXACTLY as image 1. Same feeling: quiet "
 "hurt, eyes on the shut door at picture left, inner brows a little up and together, lips closed, mouth corners slightly down, a "
 "faint wet glisten on the eyes only. " + AGE62 + " Widow: no sindoor, no bindi, no mangalsutra; small stud earrings. " + STYLE +
 " No tear drops, no red under the eyes, no blush.")
jobs = []
for v in "CD":
    jobs.append({"id": f"S5-01-{v}", "refs": [f"{P}/board/frames/S0-mummy55b.png", f"{P}/art/r14s5/refs/S5-01-guide.png"],
                 "out": f"{P}/art/r14s5/raw/S5-01-{v}.png", "prompt": s501b})
for v in "AB":
    jobs.append({"id": f"S5-06-62{v}", "refs": [f"{P}/art/r14s5/raw/S5-06-A.png", f"{P}/board/frames/S0-mummy62.png"],
                 "out": f"{P}/art/r14s5/raw/S5-06-62{v}.png", "prompt": s506_62})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-2.json", "w"), indent=1)

KEEP = ("Edit image 1 in place. Keep EVERYTHING exactly as image 1, pixel for pixel: the camera, the room, the window, the light, "
 "her head position, size and angle, her hair and braid, her ears, nose and face outline, her body, the saree, her left hand and the "
 "black phone at her ear (we see only its back). ")
GUARD = (" Same anime cel style, same thin warm-brown lines. Eyes dry, no tears, no red under the eyes, no blush. No text.")
o01 = KEEP + ("Change ONLY her mouth and the line of her jaw under it: she is speaking softly, mid-word on 'Beta': lips parted in a "
 "small soft open shape, about as tall as a third of her nose, the edge of the top teeth just showing, the jaw dropped a little. Her "
 "eyes, brows and the hopeful face stay exactly as image 1." + GUARD)
b04 = KEEP + ("Change ONLY her eyes, brows and mouth: she is answering her son lightly to hide her hurt: a soft fond closed-mouth "
 "smile, both mouth corners turned up gently, the lower lids pushed up a little (a real small smile), the eyes open, iris fully "
 "visible, looking a little down toward picture right; the inner brows stay lifted a little (the hurt shows only in the brows)." + GUARD)
jobs = [{"id": "S5-01-open", "refs": [f"{P}/art/r14s5/raw/S5-01-C.png"], "out": f"{P}/art/r14s5/raw/S5-01-open.png", "prompt": o01}]
for v in "AB":
    jobs.append({"id": f"S5-04b-{v}", "refs": [f"{P}/art/r14s5/raw/S5-01-C.png"], "out": f"{P}/art/r14s5/raw/S5-04b-{v}.png", "prompt": b04})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-3.json", "w"), indent=1)

K4 = KEEP.replace("her left hand and the black phone at her ear (we see only its back). ",
 "her left hand and the black phone at her ear (we see only its back), her eyes and brows. ")
m_open = K4 + ("Change ONLY her mouth and the line of her jaw under it: she is talking lightly, mid-word on 'Haan': lips open in a "
 "relaxed soft shape about as tall as half her nose, the mouth corners still turned up a little (a light friendly voice), the edge of "
 "the top teeth showing, the jaw dropped a little." + GUARD)
m_half = K4 + ("Change ONLY her mouth: lips just parted between words, a small gap about as tall as a quarter of her nose, the mouth "
 "corners still turned up a little, a hint of the top teeth edge." + GUARD)
m_laugh = KEEP + ("Change ONLY her mouth, cheeks and lower eyelids: a little soft laugh, a breath of a laugh: mouth open in a small "
 "smile showing the top teeth, both corners up, cheeks lifted a little, the lower lids pushed up a little; her eyes stay OPEN with "
 "the iris and catchlights fully visible (NOT closed, NOT crescent), the inner brows still a little lifted (the hurt underneath)."
 + GUARD)
c04 = ("Edit image 1 in place. Keep EVERYTHING exactly as image 1, pixel for pixel: the camera, the room, the window, the light, her "
 "head position, size and angle, her hair, braid, ears, nose, face outline, mouth with its small soft smile, her body and the saree. "
 "Change ONLY her left hand, the phone, her left forearm and her eyes: she has just lowered the phone from her ear after the call: "
 "the small black keypad phone is now held in her LEFT hand (picture right) about a hand's length lower, in front of her left "
 "shoulder just below her chin, tilted so its screen and keypad face HER (we see the phone's black back and its edge), her fingers "
 "around the back of the phone and the thumb at its edge, her elbow down, the thin gold bangle on her wrist; her eyes look DOWN at "
 "the phone (upper lids lowered but the iris still visible), the inner brows a little lifted, the small smile still on her lips. "
 "Where the phone and hand were at her ear, show her cheek, jaw and the hair behind it as they are. Correct hand: five fingers, "
 "joined to the forearm." + GUARD)
B4 = f"{P}/art/r14s5/raw/S5-04b-A.png"
jobs = [{"id": "S5-04a-new", "refs": [B4], "out": f"{P}/art/r14s5/raw/S5-04a-new.png", "prompt": m_open},
        {"id": "S5-04-half", "refs": [B4], "out": f"{P}/art/r14s5/raw/S5-04-half.png", "prompt": m_half},
        {"id": "S5-04-laugh", "refs": [B4], "out": f"{P}/art/r14s5/raw/S5-04-laugh.png", "prompt": m_laugh}]
for v in "AB":
    jobs.append({"id": f"S5-04c-{v}", "refs": [B4], "out": f"{P}/art/r14s5/raw/S5-04c-{v}.png", "prompt": c04})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-4.json", "w"), indent=1)

s505 = ("Image 1 is our woman's approved character sheet at about 55 (take her hair, skin, hands, bangles and saree from image 1 "
 "ONLY). Image 2 is our shot: an insert looking down over her right shoulder at her lap: its camera, framing, the floor tiles with "
 "the window light, her lowered head at the top left, her saree over her knees, her two hands in her lap and the small black keypad "
 "phone in the upper hand with a red handset icon on its dark screen. The flat grey areas in image 2 are only placeholders. Draw ONE "
 "new 9:16 frame of exactly this shot as a whole new drawing, same camera, framing and scale as image 2: her head bent down at the "
 "top left (ear, cheek and lowered eyelid seen from above and behind), her hair salt and pepper as image 1, about one third grey "
 "(fine grey strands through dark hair, strongest at the temple); her side braid down over her right shoulder at the left edge, the "
 "braid ALSO salt and pepper with visible grey strands through it like image 1's braid (not all dark), tied at the end. Her hands as "
 "image 2: the upper hand palm up holding the small black keypad phone, the lower hand resting flat on the saree over her knee. "
 "Hands of a woman of 55: smooth but not plump, slender fingers, soft knuckle creases, short plain nails, no veins. ONE THIN gold "
 "bangle on EACH wrist (a slim single band, like image 1), both wrists visible with their bangle. The phone: small black bar phone "
 "with a keypad, its screen dark with only a small red handset icon, no text. Maroon blouse sleeve, dusty rose cotton saree with a "
 "maroon border. Evening warm light. " + STYLE)
jobs = [{"id": f"S5-05-{v}", "refs": [f"{P}/board/frames/S0-mummy55b.png", f"{P}/art/r14s5/refs/S5-05-blank.png"],
         "out": f"{P}/art/r14s5/raw/S5-05-{v}.png", "prompt": s505} for v in "AB"]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-5.json", "w"), indent=1)

braid05 = ("Edit image 1 in place. Keep EVERYTHING exactly as image 1, pixel for pixel: the camera, the floor, the light, her head, "
 "ear and hair at the top, the saree, the blouse, both hands, both thin gold bangles and the phone. Change ONLY the colour of the "
 "braid at the lower left: make it salt and pepper like the hair on her head, about one third grey: clear neutral grey and silver "
 "strands woven all through the dark brown-black braid, visible along its whole length (never blue, never one white streak); same "
 "braid shape, position, size and tie. Same anime cel style. No text.")
jobs = [{"id": f"S5-05-B-br{v}", "refs": [f"{P}/art/r14s5/raw/S5-05-B.png"], "out": f"{P}/art/r14s5/raw/S5-05-B-br{v}.png",
         "prompt": braid05} for v in "12"]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-6.json", "w"), indent=1)
