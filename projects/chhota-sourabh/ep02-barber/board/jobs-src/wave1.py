import json, sys
sys.path.insert(0, 'projects/chhota-sourabh/ep02-barber/board/jobs-src')
from blocks import *
J = []
def job(id, refs, prompt, note):
    J.append({"id": id, "aspect": "9:16", "refs": refs, "prompt": prompt, "out": F + id + ".png", "note": note})

job("S1-01a", [MASTER, C1, C3, F + "S0-shop-A-empty.png"],
 STYLE + "CAMERA A: dead front, lens exactly at the boy's eye height, level, close. His face fills 46 % of the frame "
 "width, face centred at x 50 %, his eyes 36 % from the top of the frame, the cape's shoulders run off the bottom edge. "
 "Behind him, soft: the shop's north wall from the fourth attached image (pale sea-green wall, the wooden bench, the "
 "hairstyle chart of faceless heads, the calendar), the bright open shop front far at the picture-left edge. "
 + BOY + "HEAD: facing straight front, tipped down about 5 degrees. FACE (dread): both eyes rolled up toward a small "
 "falling tuft of cut hair, white showing under the irises; inner ends of the brows pulled up and together; mouth small "
 "and shut. THE TUFT: a small clump of five or six black cut clippings in mid-air about 5 cm above his nose, between his "
 "eyes and the fringe, falling. "
 + BARBER + "His LEFT hand lies flat on the top of the boy's head, fingers spread over the black hair, the steel kada and "
 "red thread showing at the top-right edge of the frame, the forearm going out of the top-right edge. His RIGHT hand "
 "holds long steel scissors just closed, blades level, above the boy's forehead at picture-right, cutting the tips of "
 "the front spikes; the hand comes in from the right edge. A slice of his checked shirt at the right edge. "
 + guards("dry", mouth=False) + NOTEXT,
 "S01 frame 0, F1: tuft in mid-air, eyes up; scissors just closed; left palm on the crown")

job("S1-02", [F + "S0-shop-D.png", P1],
 "Edit the first attached image. Keep the counter, the brush, the shop front, the tree, the scooter, the spray bottle, "
 "the tin, the napkin, the light, the camera and the drawing style exactly the same; the brush keeps the shape and size "
 "of the second image. Change only one thing: add ONE single short black cut hair, about a third of the dome's width "
 "long and gently curved, drifting in the air just to the right of the white bristle dome at the height of its middle, "
 "a little away from it so it clearly misses it. The bristle tips at the dome's right edge lean very slightly to the "
 "right as if in a soft breeze. " + NOTEXT,
 "S02 insert: the brush in daylight, one cut hair drifts past and misses it")

job("S1-03a", [F + "S0-shop-A.png", C1, C3, PROPS, MASTER],
 STYLE + "CAMERA B (wide): the shop from the first attached image (the same room, chair 1 with the wooden plank across "
 "its arms, the bench, the hairstyle chart, the calendar, the curtain, the bright open shop front at the far picture-left), "
 "seen from the counter in front of chair 1, lens at 0.95 m, level, framed tighter around the boy, the plank and the "
 "brush. FOREGROUND: the neck brush standing on the counter at bottom picture-left (x 6 to 30 %), its white dome between "
 "52 and 70 % from the top of the frame, its red base cut by the bottom edge; no counter edge or line across the frame. "
 + BRUSH + "THE BOY at x 52 %, his head 22 to 34 % from the top, his face about 20 % of the frame width, seated on the "
 "worn wooden plank laid across the maroon chair's chrome arms (as in the props sheet); the cape covers his knees and is "
 "cut by the bottom edge: no feet, no footrest. " + BOY +
 "POSE: he leans about 12 degrees forward and toward picture-left, head and shoulders, toward the brush, eyes on the "
 "brush. FACE (longing): eyes turned down to the picture-left toward the brush, upper lids high so the irises are fully "
 "visible; inner ends of the brows softly up; lips rolled in and pressed shut. "
 + BARBER + "He stands at the picture-right beside the chair, seen chest to waist, cut by the top and right edges (no "
 "face, no neck), comb in his pocket. His LEFT hand: four fingertips resting lightly on the top of the boy's head, "
 "gently easing him back upright (no thumb pressure, no grip), the kada and red thread on that wrist. His RIGHT hand "
 "holds long steel scissors OPEN, waiting in the air beside the picture-right side of the boy's head. A little cut hair "
 "on the plank. " + guards("dry") + NOTEXT,
 "S03 P2 + F4: he leans toward the brush; the barber's fingertips ease him back; scissors open by his ear")

job("S1-04a", [F + "S0-shop-B.png", C1, C3, P1, MASTER],
 STYLE + "CAMERA C (low, from the brush's place on the counter): lens at 1.0 m, below the boy's eyes, looking UP about 10 "
 "degrees, three-quarter from his right front (about 35 degrees), so the right side of his face is nearer and his GOLD "
 "eye is the nearer eye. His face fills 34 % of the frame width at x 46 %, his eyes 34 % from the top. Behind him, "
 "looking up: the deep east end of the shop from the first attached image (pale sea-green wall, the empty second "
 "barber chair, the striped curtain, the towels, the ceiling fan and tube light). " + BOY +
 "HEAD: upright. FACE (hope): eyes wide open with big highlights, turned down to the picture-left following the brush; "
 "both brows lifted high; mouth shut in a tiny smile with both corners up, lips together; cheeks lifted. "
 + BARBER + "He stands at the picture-right beside the boy, only his shirt from the chest down at the right edge. His "
 "LEFT hand: fingertips resting on the top of the boy's head at the top of the frame, kada and red thread on that wrist. "
 "His RIGHT hand comes up from the bottom-left corner into the foreground, big and close to the lens, holding the neck "
 "brush by its red handle (fingers wrapped round the handle, thumb on top), bristles up, the white dome soft and big, "
 "lower-left of the boy's face; his right forearm reaches across the bottom of the frame from the picture-right. "
 + BRUSH + guards("dry", mouth=False) + NOTEXT,
 "S04 F6: the hand brings the brush up from bottom-left; his eyes wide on it; left hand still on his crown")

job("S1-05a", [F + "S0-shop-C.png", C1, C3, P1, MASTER],
 STYLE + "CAMERA D (barber side): the camera stands on the counter EAST of the chair, lens at the boy's eye height, level, "
 "looking north-west: the shop from the first attached image (the bench wall, the bright open shop front with the tree "
 "and the scooter, soft behind him on the picture-left). Stacked in depth: NEAR AND LOW, the barber's LEFT forearm held "
 "level across the frame, palm down, from x 38 to 84 % and y 48 to 70 %: his ELBOW at the picture-right, his hand "
 "pointing to the picture-left toward the boy; the checked half sleeve above the elbow at the right edge, so sleeve, "
 "arm and hand read as one arm; the steel kada and red thread on that wrist. Short black cut clippings are stuck all "
 "over the back of the hand and the forearm (loose cut hair, as in the barber sheet's arm panels). His RIGHT hand, above "
 "the arm, holds the neck brush by its red handle and is in the middle of the FIRST stroke: the bristles press on the "
 "forearm halfway between elbow and wrist, moving toward the wrist; behind the brush, from the elbow to the brush, the "
 "skin is clean; the clippings it lifted fall straight DOWN off the arm, away from the boy, toward the bottom of the "
 "frame. " + BRUSH + "FURTHER AND HIGHER at the picture-left: THE BOY, his face 26 % of the frame width at x 30 %, his "
 "eyes 32 % from the top, three-quarter turned toward the barber (toward the picture-right), so his nose points to the "
 "picture-right and his BROWN eye (his left eye) is the nearer eye, as in the barber-look sheet's three-quarter views. "
 + BOY + "HEAD: chin lifted about 15 degrees. FACE (doubt): his brown eye (nearer us) open halfway, the iris slid down "
 "toward the barber's arm at the picture-right; his gold eye (further) still squeezed shut; the smile gone flat, lips "
 "closed. " + BARBER + guards("dry") + NOTEXT,
 "S05 F8: first stroke on the barber's own forearm, hair falling down off it; the boy's brown eye opens halfway")

job("S1-06a", [F + "S0-shop-C.png", C1, C3, P1, MASTER],
 STYLE + "CAMERA E (close, barber side): lens at his eye height, level, 40 degrees to his left front. His face fills 50 % "
 "of the frame width at x 44 %, eyes 36 % from the top; his nose points to the picture-left, his left ear, jaw and neck "
 "are toward us at the picture-right; his BROWN eye (his left eye) is the nearer eye, as in the barber-look sheet's "
 "three-quarter view with the brown eye nearer. Behind him, soft: the bench wall and the bright shop front from the "
 "first attached image. " + BOY + "HEAD: chin a little lifted, tipped about 8 degrees to the picture-left by the "
 "barber's fingertips, so his neck opens; his cheek leans a tiny bit back toward the brush. "
 + BARBER + "His LEFT hand: four fingertips on the top of the boy's head at the top edge (no wrist in frame). His RIGHT "
 "hand comes in from the picture-right holding the neck brush by its red handle; the white bristles brush the side of "
 "the boy's neck just under his left ear, touching only the ear, the neck and the cape's shoulder. A CLEAR GAP about a "
 "finger wide stays between the bristles and his cheek: empty background shows between the brush and the cheek. Hair "
 "brushed off the neck falls down behind the cape's shoulder, away from his face. " + BRUSH +
 "FACE (wanting): his near (brown) eye half closed in hope, the far (gold) eye open; brows relaxed up; mouth shut with "
 "both corners up a little. His cheek keeps all its cut-hair clippings, sharp. " + guards("dry") + NOTEXT,
 "S06 F11: the brush sweeps his neck and ear, a finger from his cheek; he leans his cheek toward it")

json.dump({"board": B, "jobs": J}, open(B + "/jobs-board-3-wave1.json", "w"), indent=1)
print(len(J))
