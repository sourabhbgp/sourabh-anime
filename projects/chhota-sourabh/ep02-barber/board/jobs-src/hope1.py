import json, sys
sys.path.insert(0, 'projects/chhota-sourabh/ep02-barber/board/jobs-src')
from blocks import *
only = sys.argv[1].split(",") if len(sys.argv) > 1 else None
OUTF = sys.argv[2] if len(sys.argv) > 2 else B + "/jobs-board-13-hope1.json"
J = []
def job(id, refs, prompt, note, aspect="9:16"):
    if only and id not in only: return
    J.append({"id": id, "aspect": aspect, "refs": refs, "prompt": prompt, "out": F + id + ".png", "note": note})
BCROP = B + "/jobs-src/C4-B-crop.png"
BARB_B = F + "S0-barber-B.png"
C4B = ("THE BARBER'S FACE (option B, 'the grey handlebar', exactly as the first attached image): a Bengaluru neighbourhood "
       "barber of about 45 to 50, a long hard face with a strong jaw and high cheekbones, deep frown lines between the brows "
       "and across the forehead, heavy-lidded narrow eyes that look down, thick grey brows, a big curled GREY handlebar "
       "moustache whose ends curl up past his cheeks, grey hair slicked straight back, warm brown skin. He looks stern and "
       "gruff, scary to a small child, but he is NOT cruel or evil: no sneer, no evil grin, no glare, no glowing eyes; he is "
       "only absorbed in his work. No glasses, no black moustache. Pale blue small-check half-sleeve shirt, black comb in "
       "the breast pocket, a small white napkin over his LEFT shoulder, a steel kada and a thin red thread on his LEFT wrist "
       "only, nothing on the right wrist. ")
LIPTUFT = ("A small loose tuft of cut hair sits on his upper lip: five or six short black cut strands lying tilted and "
           "crossed on the picture-left half of the upper lip, clearly loose cut hair, NOT a moustache, not a neat bar. ")
H1 = ("FACE (quiet hope, eyes fixed): both eyes wide and steady, BOTH irises down and toward picture-left, aimed at the white "
      "brush dome in the bottom-left corner of the frame (the line from each pupil ends on the dome); upper lids high so the "
      "top of each iris and both highlights show; brows softly raised, inner ends up a little, NOT pinched together, not sad; "
      "lips rolled in and pressed shut, mouth corners level, no smile yet; cheeks round and relaxed. ")
NOSEFIX = ("Edit the first attached image. Keep EVERYTHING exactly the same: camera, framing, background, light, the barber's "
           "hands, scissors, the boy's hair, eyes, brows, mouth, expression, ears, cape, every clipping on the cheeks, chin, "
           "forehead and cape, and the drawing style. Change ONLY the nose bridge between and just below the eyes: remove the "
           "horizontal curved crease lines that run across the nose bridge (they read as wrinkles or a frown) and leave "
           "smooth clean skin there, then place exactly FOUR separate short black cut-hair clippings on the nose bridge, "
           "each a third to half an eye long, each a single thin curved strand at a different slant (diagonal or near "
           "vertical, never horizontal, never parallel), one of them sticking out a little past the side outline of the nose, "
           "like the clippings in the second attached image. Nothing else changes. ")
# ---- ref sheet
job("S0-barber-B", [BCROP, C3, MASTER],
 "A character reference sheet, 16:9 landscape, plain light grey background, three views of the SAME man side by side, "
 "head and upper chest each, same size. " + C4B +
 "View 1 (left): straight front view, face level, eyes looking down a little, stern resting face. View 2 (middle): "
 "three-quarter view turned to picture-left, looking down. View 3 (right): the low-angle working pose, seen from below "
 "the way a small seated child sees him: head tilted down toward picture-left, heavy-lidded eyes looking down at the "
 "tips of the long steel scissors in his RIGHT hand at the bottom-left of that view, blades just snipping, total "
 "concentration, both irises visible under the lids, mouth a hard flat line under the moustache, absorbed, not angry. "
 "Keep the face, moustache, hair and age identical in all three views and identical to the first attached image. "
 "Same illustrated anime style as the attached boy master (clean dark ink outlines, flat cel colour, one or two shade "
 "tones), realistic adult eye size. " + NOTEXT,
 "C4 = option B (Sourabh's pick): front, three-quarter, and the S03G low-angle working pose", aspect="16:9")
# ---- S1-03h1: CAM C, edit of S1-04a
job("S1-03h1", [F + "S1-04a.png", MASTER, C1, P1],
 "Edit the first attached image. Keep the camera, the framing, the shop background (east wall, second chair, curtain, "
 "towels, fan, tube light), the light, the chair, the boy's size, place and head pose, his hair, the cape and every "
 "cut-hair clipping on his face and cape exactly the same, the barber's LEFT hand resting on his crown and the barber's "
 "shirt at the right edge, and the same drawing style. Change only this: "
 "1) REMOVE the barber's right hand, his right forearm across the cape and the brush he holds. Where they were, draw the "
 "off-white cape continuing down with its folds and a few clippings, as on the rest of the cape. "
 "2) THE BRUSH back in its place: only the top of the white bristle dome of the neck brush, standing on the counter, "
 "big, soft and out of focus (blurred), cut by the bottom-left corner of the frame, filling at most the bottom-left "
 "15 percent of the frame, no hand on it, nothing touching it, a clear gap between it and the cape. "
 "3) The barber's RIGHT hand is above the boy's head at the top picture-right: only the long steel scissor blade tips "
 "enter from the top-right, snipping the tips of his black spikes; the hand is at the frame edge. "
 "4) " + H1 + LIPTUFT + guards("dry") + NOTEXT,
 "S03 H1: CAM C from the brush; dome soft in the bottom-left corner, eyes fixed on it, lips sealed, tuft on his lip")
# ---- S1-03w1: CAM B wide, edit of S1-07
job("S1-03w1", [F + "S1-07.png", MASTER, C1, P1],
 "Edit the first attached image. Keep the camera, the framing, the whole shop (open shop front and street at the left, "
 "wall fan, hairstyle chart, calendar, bench, curtain, ceiling fan, tube light), the light, the chair and plank, the "
 "brush in its exact place, size and shape at the bottom-left, the boy's size, place and head pose, his hair, the cape "
 "and every clipping on the cape, the barber's body, shirt, belt, LEFT hand on the boy's crown with the kada and red "
 "thread, and his RIGHT hand with the scissors beside the boy's head, all exactly the same, and the same drawing style. "
 "Change only this: 1) the brush's white bristle tips are clean: remove the black hairs caught in the bristles. "
 "2) the scissors in the barber's right hand are open, snipping the tips of the boy's spikes above his head. "
 "3) the black mark on the boy's upper lip becomes: " + LIPTUFT +
 "4) FACE (quiet hope, a tiny smile starting): both irises in the lower-left corners of his eyes, looking down-left at "
 "the white brush dome in the foreground; upper lids high, both highlights showing; brows softly raised, inner ends up "
 "a little, NOT pinched, not sad, not worried; lips sealed and pressed, both mouth corners lifted just a hair, cheeks "
 "round. " + guards("dry") + NOTEXT,
 "S03W H2: wide, brush big in front with clean tips, eyes on it, tiny sealed smile, scissors snipping, tuft on his lip")
# ---- S1-06c: CAM E close, edit of S1-06b
job("S1-06c", [F + "S1-06b.png", MASTER, C1, P1, C3],
 "Edit the first attached image. Keep the camera, the framing, the shop background (shop front and street, scooter, "
 "chart, bench, fan, tube light), the light, the chair, the cape and every clipping on it, the boy's hair and every "
 "clipping on his face exactly the same, the barber's shirt at the top-right, and the same drawing style. Change only "
 "this: 1) The barber's LEFT hand on the boy's crown: now only four fingertips lightly touching one spike of hair at the "
 "top of his head (checking it), the kada and red thread still on that wrist, the forearm running up and right to his "
 "body. 2) THE BRUSH arrives in the air: the barber's RIGHT hand, coming in from the right edge with the forearm and "
 "the checked sleeve joined to his body at the right, holds the neck brush by its red handle (fingers wrapped round "
 "it, thumb on top, NO kada on this wrist), the white bristle dome hanging still in the air beside the boy's cheek at "
 "picture-right, at cheek height, just past his ear. A clear gap of empty air, at least 85 pixels wide (about a "
 "finger), between the dome and his cheek, ear and hair, and between the dome and the cape: it touches nothing. "
 "3) The boy leans his head about 4 degrees toward the bristles (his cheek tilting toward picture-right), body still. "
 "4) FACE (wanting, a little closer): his gold eye open with the iris slid hard toward picture-right onto the "
 "bristles; his brown eye (the nearer one) half closed, dreamy; brows relaxed and up, not pinched; mouth shut, lips "
 "pressed, both corners up a little. " + guards("dry") + NOTEXT,
 "S06 F11: brush hangs in the air a finger from his cheek; barber's left fingertips check a spike; he leans, near eye half closed")
for c in "bcde":
    job("S1-01" + c, [F + "S1-01" + c + ".png", F + "S1-01a.png"], NOSEFIX + NOTEXT,
        "hair map: horizontal nose-bridge creases replaced by 4 separate strands (edit only that)")
if __name__ == "__main__":
    json.dump({"board": B, "jobs": J}, open(OUTF, "w"), indent=1)
    print(len(J), "jobs ->", OUTF)
