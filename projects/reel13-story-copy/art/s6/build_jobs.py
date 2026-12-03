"""Writes the Scene 6 Codex job files (art/s6/jobs-copy-s6*.json). Run from anywhere.
Batch 1 = base frames S6-01a, S6-02a. Batch 2 = S6-02b (deep wide from 02a) and the tear stages 01b, 01c, 01d as
in-place edits of 01a (edits land in art/s6/edits/ and are registered on 01a by apply_tears.py, eye box only)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
P = "projects/reel13-story-copy"
R = lambda t: f"{P}/ref/copy/c{t}.png"
F = lambda n: f"{P}/board/frames/{n}.png"
E = lambda n: f"{P}/art/s6/edits/{n}.png"

COPY = ("The FIRST image is the REFERENCE FRAME to copy: copy its camera angle, shot size, composition, staging, body poses, "
 "hand positions, expressions, eye-lines and lighting mood as exactly as possible. Redraw it as a VERTICAL 9:16 frame (extend "
 "the scene above and below; keep the subjects in the same arrangement and relative size), in OUR anime style (clean ink "
 "outlines, flat cel colour with one or two shade tones, the same style as the attached character sheets) with OUR characters, "
 "props and place from the other attached images. Ignore any text, subtitle or watermark in the reference. ")
WORLD = ("Indian version, a POOR government school classroom on a sunny afternoon (the attached sunny classroom sheet): warm "
 "low GOLD sunlight pours through the tall rusty barred window on the picture LEFT and lays long diagonal bar shadows across "
 "the desks and floor; peeling damp plaster walls with a faded green lower band, old scratched wooden desks with rusty iron "
 "legs, a rusty ceiling fan, a worn blackboard at the far wall. No rain. Matte, worn and dusty: nothing shiny, new or polished. ")
BOY = ("Our boy (the attached boy sheet): 11, thin, messy spiky black hair that never covers his eyes, his RIGHT eye GOLD (on the "
 "picture LEFT when he faces us), his left eye brown, worn off-white hand-me-down school shirt with a darned patch on the "
 "pocket, no backpack and no straps. ")
FOOD = ("His lunch: our old dull dented steel dabba, open, sitting on the faded red-and-white checked gamchha spread on the desk; "
 "inside, golden parathas folded in half with brown cooked spots (NOT burnt, NO butter, at most a faint ghee sheen) and yellow "
 "aloo sabzi with green coriander, like the attached tiffin picture; the dabba's lid lies flat on the gamchha to the LEFT of "
 "the dabba. He eats with his RIGHT hand only, by hand (no chopsticks, no spoon). ")
BULLY = ("The bully (the attached bully sheet): a big heavy boy, white school shirt, navy shorts, spiky black hair, a black digital "
 "watch on his LEFT wrist. ")
END = "No text, no watermark, no subtitles."

def job(id_, refs, prompt, note, out=None):
    return {"id": id_, "prompt": prompt, "refs": refs, "aspect": "9:16", "out": out or F(id_), "note": note}

batch1 = [
 job("S6-01a", [R("127.5"), F("S0-boy"), F("S0-class-sun"), E("tiffin-perfect"), F("S0-class")],
  COPY + WORLD + BOY + FOOD + "Shot: a CLOSE on our boy alone at his desk, the same size and angle as the reference: the camera at "
  "his eye level, slightly above the desk, looking straight at him; his head and shoulders big in the upper middle of the frame, "
  "the open dabba on the red checked gamchha across the bottom of the frame in front of him. He faces us, head bowed a little, "
  "his eyes looking DOWN at the food (both irises visible under lowered lids, NOT closed; the gold eye on the picture LEFT). His "
  "RIGHT hand (on the picture LEFT) is raised just below his chin holding a small torn piece of golden paratha with a little aloo "
  "in it, about to eat; his LEFT hand (on the picture RIGHT) rests on the right rim of the dabba, fingers curled over the edge. "
  "Face: quiet and soft, chewing, lips closed, brows level and a little soft, eyes DRY, no tears, no wet shine, no redness. No "
  "smile. In the RIGHT foreground, at the picture's right edge, big and soft out of focus: the shoulder and upper arm of the "
  "bully sitting beside him, in a white school shirt sleeve (only the shoulder and arm, no face). The barred window with gold sun "
  "on the picture LEFT behind him; behind on the right, soft and out of focus, two or three classmates (Indian kids in white "
  "school shirts, different faces from him) eating at the desks behind, and the blackboard. The boy takes about half the frame "
  "width; the room shows around him. " + END,
  "Close over the bully's shoulder, gold sun: he eats the golden parathas by hand, dry eyes, chewing (ref 2:06.5)"),
 job("S6-02a", [R("139.5"), F("S0-boy"), F("S0-bully"), F("S0-class-sun"), F("S1-02a")],
  COPY + WORLD + BOY + BULLY + "The LAST attached image is our earlier shot of the same two boys at the same two desks (use it ONLY "
  "for who sits where, the desks and the bully's lunch box; ignore its rain, its grey light and its burnt food). Shot: a two-shot at "
  "desk height, the same size as the reference: both boys from the waist up behind their desks, the desk tops across the bottom of "
  "the frame. Our boy on the picture LEFT at the window desk; the bully on the picture RIGHT at the next desk. "
  "THE BOY: sits upright facing us, both hands resting flat on the CLOSED lid of his dull dented steel dabba, which sits on the faded "
  "red-and-white checked gamchha on his desk; a calm, small, peaceful closed-mouth smile, brows soft and a little up, eyes open "
  "looking ahead and slightly down; his eyes are still a little red at the rims and wet along the lower lids (he has just cried), "
  "a faint dried tear line on one cheek; gold eye on the picture LEFT. "
  "THE BULLY: big, sits hunched, both forearms folded on his desk, sulking: brows pulled down, eyes lowered and turned AWAY to the "
  "picture right, mouth pressed in a small pout, no smile; in front of him his red, yellow and blue three-tier plastic lunch box is "
  "OPEN: its three tiers stand apart side by side on the desk with rice and vegetables inside, a lid lying beside them, a small "
  "spoon. Behind them, soft and out of focus: two classmates (Indian kids in white school shirts, different faces) at the desk "
  "behind, a notice board, the gold barred window on the picture LEFT throwing bar shadows, the blackboard at the back. " + END,
  "Wide two-shot in gold: boy calm small smile, eyes still a little red and wet; bully sulking, eyes away (ref 2:18.6)"),
]
json.dump({"board": f"{P}/board", "jobs": batch1}, open(os.path.join(H, "jobs-copy-s6.json"), "w"), indent=1)

LOCK = ("EDIT the FIRST image (our frame). Keep EVERYTHING exactly the same, pixel for pixel: the camera and framing, the head "
        "position, size and angle, hair, face shape, nose, mouth, ears, shirt, both hands and the food in his hand, the dabba, the "
        "gamchha, the bully's shoulder, the classmates, the room, the gold light and the drawing style. ")
GOLD = "The GOLD eye stays on the picture LEFT, the brown eye on the picture right, same size, shape and downward gaze. "
STYLE = " Same anime style: clean ink lines, flat cel colour, never realistic or 3D. No text, no watermark."
batch2 = [
 job("S6-01b", [F("S6-01a"), R("130.0")],
  LOCK + GOLD + "Change ONLY his eyes, brows and the skin just under the eyes, to match the SECOND image (the reference; copy only "
  "the feeling, not its 3D style): the inner ends of his brows lift a little and draw together (hurt); the rims of his eyes turn "
  "RED and a soft pink-red flush spreads just under both eyes; a thin glossy line of clear water wells along BOTH lower lid rims, "
  "with a small bright highlight on it, the eyes starting to fill. The tears do NOT fall: nothing on the cheeks. Still looking "
  "down at the food." + STYLE,
  "Same, speaking, rims red, eyes filling (ref 2:10)", out=E("S6-01b-edit")),
 job("S6-01c", [F("S6-01a"), R("133.0")],
  LOCK + "Change ONLY his eyes, brows and the skin just under the eyes, to match the SECOND image (the reference; copy only the "
  "feeling, not its 3D style): he SQUEEZES his eyes shut tight against the tears: both eyes closed, the lids pressed into curved "
  "creased lines, wet lashes clumped and glistening, a little water caught at the inner corners; brows pulled together and up in "
  "the middle, a small crease between them; red rims and a pink-red flush under both eyes. No tear on the cheeks yet." + STYLE,
  "Same, eyes squeezed shut, holding it in (ref 2:13)", out=E("S6-01c-edit")),
 job("S6-01d", [F("S6-01a"), R("137.5")],
  LOCK + GOLD + "Change ONLY his eyes, brows and cheeks, to match the SECOND image (the reference; copy only the tears, not its 3D "
  "style): brows up and together (crying); both eyes FULL of tears: a thick glossy pool of clear water on both lower lid rims, "
  "over the bottom of the irises, bright highlights; the rims red and a pink-red flush under both eyes; and ONE clear tear has "
  "spilled from his LEFT eye (the brown eye, on the picture RIGHT) and runs as a thin wet streak straight down his cheek with a "
  "small drop at its end. Still looking down at the food." + STYLE,
  "Same, tears running while he speaks and lifts the next bite (ref 2:17.5)", out=E("S6-01d-edit")),
 job("S6-02b", [R("142.5"), F("S6-02a"), F("S0-class-sun"), F("S0-class")],
  COPY + WORLD + "The SECOND image is our previous shot of the same two boys at the same two desks: keep THEM exactly as there "
  "(same clothes, poses, lunch boxes, faces, the boy's slightly red eyes), only far away and small. Shot: the camera has pulled "
  "straight back to a DEEP WIDE of the whole classroom, the same angle as the reference: the two boys sit side by side in the "
  "middle of the frame, small (together about a fifth of the frame height), the boy on the left at the window desk with both hands "
  "on his closed steel dabba on the red checked gamchha, the bully on the right hunched over his open red, yellow and blue boxes. "
  "Rows of old wooden desks in front of and around them (empty desks in the foreground), a few other classmates small and far "
  "eating at desks on the right, the tall barred windows down the LEFT wall pouring gold sun and bar shadows across the floor, "
  "the rusty ceiling fan, a wall fan, the long blackboard on the far wall, peeling plaster. Calm, still, golden. Leave the upper "
  "middle of the picture fairly quiet (plain wall) because text will be laid over it later, but draw NO text. " + END,
  "Dolly straight back to a deep wide of the room; end card text fades in over it later (ref 2:22.5)"),
]
json.dump({"board": f"{P}/board", "jobs": batch2}, open(os.path.join(H, "jobs-copy-s6-b.json"), "w"), indent=1)
print("ok", len(batch1), len(batch2))

# Fix 1: 01a eye-line (irises glanced sideways to the picture right, toward the bully) and 02a (the boy's eyes wet but not
# red; the bully side-glared at the boy instead of the reference's heavy-lidded look down). Bases kept in edits/*-v1.png.
fix1 = [
 job("S6-01a-fix1", [E("S6-01a-v1")],
  "EDIT this image. Keep EVERYTHING exactly the same, pixel for pixel: the camera and framing, his head position, size and angle, "
  "hair, brows, face shape, nose, mouth, ears, shirt, both hands and the food, the dabba, the gamchha, the bully's shoulder, the "
  "classmates, the room, the gold light and the drawing style. Change ONLY his eyes: he now looks straight DOWN at the food in "
  "the dabba below him: upper lids lowered a little more, both irises moved to the BOTTOM of the eye openings (still clearly "
  "visible, NOT closed), not looking sideways and not at the camera. The GOLD eye stays on the picture LEFT, the brown eye on "
  "the picture right. Eyes dry, no tears. No text, no watermark.",
  "01a eye-line fix: eyes down at the food", out=E("S6-01a-fix1")),
 job("S6-02a-fix1", [E("S6-02a-v1")],
  "EDIT this image. Keep EVERYTHING exactly the same, pixel for pixel: the camera and framing, both boys' heads, hair, face "
  "shapes, mouths, bodies, hands, clothes, the lunch boxes, the desks, the classmates, the room, the gold light and the drawing "
  "style. Change ONLY two things: (1) the small boy on the LEFT: the rims of his eyes are a little RED with a soft pink-red flush "
  "just under both eyes, and a thin glossy wet line along both lower lids (he has just cried); keep his small calm smile, his "
  "gaze, the gold eye on the picture LEFT and the faint tear trace on his cheek; (2) the big bully on the RIGHT: heavy, "
  "half-lowered upper lids, his eyes looking DOWN at the desk a little to the picture left, sulking; brows still pulled down, "
  "the same pout. No text, no watermark.",
  "02a fix: boy's eyes a little red and wet; bully heavy lids, looking down", out=E("S6-02a-fix1")),
]
json.dump({"board": f"{P}/board", "jobs": fix1}, open(os.path.join(H, "jobs-copy-s6-fix1.json"), "w"), indent=1)
print("ok fix1")

# Fix 2: continuity with S6-02a and S1-02a. The dark-blue ink splat belongs to the BULLY's desk only; 02b had the notice
# board left of the blackboard plus a wall fan that 02a does not show.
fix2 = [
 job("S6-02b-fix1", [E("S6-02b-v1")],
  "EDIT this image. Keep EVERYTHING else exactly the same, pixel for pixel: the camera, the two boys and their desks and lunch "
  "boxes, all the other kids, desks, windows, gold light and bar shadows, the ceiling fan, the tube light, the blackboard, the "
  "walls and the drawing style. Change ONLY three things: (1) remove the small wall fan on the back wall above the left end of "
  "the blackboard: plain peeling plaster wall there; (2) remove the cork notice board on the back wall to the LEFT of the "
  "blackboard: plain peeling plaster wall there; and add the same old cork notice board with a few pinned papers on the back "
  "wall just to the RIGHT of the blackboard, partly cut by the right edge of the picture; (3) remove the dark-blue ink splat on "
  "the top of the big empty desk in the foreground: plain worn wood there with the same bar shadows. No text, no watermark.",
  "02b fix: notice board right of the blackboard, no wall fan, no ink splat on the empty desk", out=E("S6-02b-fix1")),
 job("S6-01a-fix2", [E("S6-01a-v2")],
  "EDIT this image. Keep EVERYTHING else exactly the same, pixel for pixel: the boy, his face, hands and food, the dabba, the "
  "gamchha, the bully's shoulder, the room and the light. Change ONLY one thing: remove the dark-blue ink splat on the front "
  "of the desk top at the bottom right (below the gamchha): plain worn wood there with the same bar shadows and grain. No text, "
  "no watermark.",
  "01a fix: no ink splat on the boy's desk", out=E("S6-01a-fix2")),
]
json.dump({"board": f"{P}/board", "jobs": fix2}, open(os.path.join(H, "jobs-copy-s6-fix2.json"), "w"), indent=1)
print("ok fix2")
