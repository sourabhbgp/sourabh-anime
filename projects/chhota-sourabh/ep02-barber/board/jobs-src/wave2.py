import json, sys
sys.path.insert(0, 'projects/chhota-sourabh/ep02-barber/board/jobs-src')
from blocks import *
J = []
def job(id, refs, prompt, note):
    J.append({"id": id, "aspect": "9:16", "refs": refs, "prompt": prompt, "out": F + id + ".png", "note": note})
KEEP_A = ("Edit the attached image. Keep the camera, the framing, the background, the barber's hands exactly as they are "
          "(his left palm flat on the boy's crown with the kada and red thread, his right hand with the steel scissors "
          "above the forehead at picture-right), the boy's head position, angle and size, his hair, the cape and every "
          "cut-hair clipping on his face and cape exactly the same, and the same drawing style. Change ONLY his eyes, "
          "brows and mouth and the small tuft, as follows. ")
A = F + "S1-01a.png"
job("S1-01a", [A, C1],
 "Edit the first attached image. Keep everything exactly the same: the camera, framing, background, the barber's hands "
 "and scissors, the boy's face, expression, eyes looking up, hair, cape and every clipping. Change only one thing: add "
 "the falling TUFT: a small loose clump of five or six short black cut-hair clippings, together about the size of his "
 "nose tip, in mid-air about a finger's width above the bridge of his nose, just below the fringe, between his eyes, "
 "clearly separate from the skin, the target of his upward look. Also let one fringe strand hang down between his eyes "
 "as in the second image. " + guards("dry", mouth=False) + NOTEXT,
 "S01 frame 0 v2: the falling tuft added in mid-air above his nose")
job("S1-01b", [A, C1], KEEP_A +
 "FACE (itch): both irises turned inward onto the tip of his own nose, cross-eyed; nose scrunched with two short creases "
 "at the bridge; upper lip pulled up a little on the picture-left side; the picture-right eye squinting more than the "
 "other; brows uneven. THE TUFT: a small clump of five or six black cut clippings now sits on the very tip of his nose. "
 + guards("dry", mouth=False) + NOTEXT,
 "S01 F2: the tuft on his nose tip, eyes crossed onto it, nose scrunched")
job("S1-01c", [A, C1], KEEP_A +
 "FACE (effort): lower lip pushed out past the upper lip, cheeks puffed round, blowing straight up; both eyes looking up "
 "at his own fringe; brows raised; the fringe strand between his eyes lifted up by his breath. THE TUFT: the small clump "
 "of five or six black clippings hops in the air just below his nose tip, falling toward his upper lip. "
 + guards("dry", mouth=False) + NOTEXT,
 "S01 F3: blowing up, fringe lifted; the tuft hops off the nose")
job("S1-01d", [A, C1], KEEP_A +
 "FACE (alarm): both lips rolled in and pressed tight so almost no lip shows, the mouth a short flat line; eyes wide open "
 "looking down at his own upper lip; brows raised; cheeks a little puffed. THE TUFT: the small clump of five or six black "
 "clippings now sits on his upper lip, just above the sealed mouth. " + guards("dry") + NOTEXT,
 "S01 F3b: the tuft on his upper lip, lips sealed, eyes down at it")
job("S1-01e", [A, C1], KEEP_A +
 "FACE (longing): lips still rolled in and pressed shut; head still facing front; both irises turned DOWN to the "
 "picture-LEFT corners of the eyes, looking at something low and off frame on the left; upper lids high so the irises "
 "are fully visible; inner ends of the brows softly up. THE TUFT: the small clump of five or six black clippings sits on "
 "his upper lip just above the sealed mouth. " + guards("dry") + NOTEXT,
 "S01 F4: lips sealed, eyes slide down-left (to the brush, off frame)")
job("S1-08a", [A, C1],
 "Edit the first attached image. Same shop, same boy, same light and drawing style, same head angle (facing front, tipped "
 "down about 5 degrees), same hair, cape and every cut-hair clipping on his face and cape. Change: the camera is a little "
 "closer: his face fills 52 % of the frame width, same centre. The barber's right hand and the scissors are gone, out of "
 "frame; his left palm stays flat on the boy's crown at the top edge. No tuft in the air and no clump on the lip. "
 "FACE (funny-hurt, holding it in): eyes looking down at his own chest, upper lids at about 60 % but the irises and their "
 "highlights clearly visible; inner ends of the brows moderately raised and pinched together in the middle; lips pressed "
 "flat into one straight line, a little rolled in, the corners only slightly down; chin smooth and round, not bunched, no "
 "pushed-up lower lip, no tremble; cheeks round. " + guards("glassy") + NOTEXT,
 "S08 F13: eyes down at his chest, lips pressed flat, brows up and pinched, thin glassy shine")
job("S1-06b", [F + "S1-06a.png", C1],
 "Edit the first attached image. Keep the camera, the framing, the background, the barber's left fingertips on the crown, "
 "the boy's hair, the cape and every cut-hair clipping on his face and cheek exactly the same, sharp, and the same "
 "drawing style. Change: the brush and the barber's right hand are gone, out of the frame at the bottom-left. His head "
 "tipped about 8 degrees to the picture-left (no lean toward anything). FACE (loss): both eyes open, both irises looking "
 "down and to the picture-LEFT after something that left; inner ends of the brows rising and pinched; mouth shut, the "
 "corners turning down; chin smooth. His cheek still carries every clipping, exactly where it was. "
 + guards("dry") + NOTEXT,
 "S06 F12: the brush gone down-left, his eyes follow it; cheek hair unchanged")
job("S1-04a", [F + "S0-shop-B.png", C1, C3, P1, MASTER],
 STYLE + "CAMERA C (low, from the brush's place on the counter): lens at 1.0 m, below the boy's eyes, looking UP at him "
 "about 10 degrees (we see a little under his chin), three-quarter from his right front (about 35 degrees), so the right "
 "side of his face is nearer and his GOLD eye is the nearer eye. His face fills 34 % of the frame width at x 46 %, his "
 "eyes 34 % from the top. Behind him, looking up: the deep east end of the shop from the first attached image (pale "
 "sea-green wall, the empty second barber chair, the striped curtain, the towels, the ceiling fan and the tube light). "
 + BOY + "HEAD: upright. FACE (surprised hope): BOTH irises turned DOWN and to the picture-LEFT, onto the brush in the "
 "lower-left of the frame; eyes wide open, upper lids high, big round highlights; both brows lifted high and arched; "
 "mouth shut in a tiny smile with both corners up, lips together; cheeks lifted. "
 + BARBER + "He stands at the picture-right beside the boy, only his shirt from the chest down at the right edge. His "
 "LEFT hand: fingertips resting on the top of the boy's head at the top of the frame, kada and red thread on that wrist. "
 "His RIGHT hand rises into the lower-left of the frame, lower than the boy's chin, holding the neck brush by its red "
 "handle (fingers wrapped round the handle, thumb on top), bristles up; his right forearm comes across the bottom of the "
 "frame from the picture-right. " + BRUSH + "Even this close to the lens the white dome is NO wider than the hand "
 "holding it. " + guards("dry", mouth=False) + NOTEXT,
 "S04 F6 v2: eyes on the brush down-left, brows high; brush dome no wider than the hand")
job("S1-05a", [F + "S0-shop-C.png", C1, C3, P1, MASTER],
 STYLE + "CAMERA D (barber side): the camera stands EAST of the barber chair on the boy's LEFT side, lens at the boy's eye "
 "height, level, looking north-west: behind him the bench wall and the bright open shop front with the tree and the "
 "scooter from the first attached image, soft. THE BOY at the picture-left, further away and higher: his face 26 % of the "
 "frame width at x 30 %, eyes 32 % from the top. He is seen from his LEFT front: his nose points to the picture-LEFT, his "
 "LEFT ear, jaw and neck are toward us at the picture-right side of his head, and his BROWN eye (his left eye) is the "
 "nearer, bigger eye, exactly as in the fourth panel of the barber-look sheet (gold eye far, on the picture-left, near "
 "the nose line). " + BOY + "HEAD: chin lifted about 15 degrees. FACE (doubt): his near BROWN eye open halfway, its iris "
 "slid down toward the barber's forearm at the lower right; his far gold eye still squeezed shut; the smile gone flat, "
 "lips closed. NEAR AND LOW, much closer to the camera than the boy and lower than his chin: the barber's LEFT forearm "
 "held level across the lower-right of the frame, palm down, from x 38 to 84 % and y 48 to 70 %: his ELBOW at the "
 "picture-right edge with the checked half sleeve above it, his hand pointing to the picture-left toward the boy but "
 "stopping well short of him; steel kada and red thread on that wrist. Short black cut clippings are stuck over the back "
 "of the hand, the wrist and the front half of the forearm (loose cut hair, as in the barber sheet's arm panels). His "
 "RIGHT hand above the arm holds the neck brush by its red handle, bristles DOWN, in the middle of the FIRST stroke: the "
 "bristles press on the forearm halfway between elbow and wrist, moving toward the wrist; from the elbow to the brush the "
 "skin is now CLEAN; a few clippings it lifted fall straight DOWN off the arm, in front of everything, toward the bottom "
 "edge, nowhere near the boy. " + BRUSH + BARBER + guards("dry") + NOTEXT,
 "S05 F8 v2: first stroke on his OWN forearm; the boy's brown eye (nearer) opens halfway")
json.dump({"board": B, "jobs": J}, open(B + "/jobs-board-4-wave2.json", "w"), indent=1)
print(len(J))
