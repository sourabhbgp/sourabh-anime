"""S7-01 kitchen drawn in-betweens (worker kib): Codex in-place edits of the registered keys, one fresh job each.
  python3 ib/make_jobs.py [round-suffix]  ->  ib/jobs.json
IB-r1 = edit of P1 (arm mid-reach), IB-r2 = edit of P2-reg (hand in the kadhai, ladle raised: the tap is then an
arm-only change), IB-b1 = edit of P2-reg (potato lifted out, ladle off his wrist), IB-b2 = edit of P3-reg (potato halfway up, ladle going back: the bite is then an arm-only change).
"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REL = "projects/thoda-waqt-hi/anim/S6-S7/kitchen"
SUF = sys.argv[1] if len(sys.argv) > 1 else ""
PHYS = (HERE / "physics.txt").read_text().replace("\n", " ").replace("#", "").strip()

KEEP = ("Edit this exact picture (image 1). It is one drawing of an animation: keep EVERYTHING identical, pixel for "
        "pixel: the same camera, framing and size, the whole kitchen (window, shelves, tins, plant, towel, tap and sink, "
        "fridge, floor tiles, lamp), the black granite counter and the wooden cabinets, the two-burner stove, the black "
        "kadhai with potatoes and the steel saucepan, the steam, the warm evening light and shadows; BOTH people's heads, "
        "faces, eyes, mouths, hair, bodies, clothes, legs and bare feet exactly as drawn, in the same places; the same "
        "anime cel style with clean dark ink outlines and flat cel colour. Do not simplify, move, resize or redraw anything "
        "that is not named below. ")
TAIL = (" Five fingers on every visible hand, thumb on the correct side, wrists natural, never twisted. Nothing passes "
        "through anything. Eyes open on both. No text, no labels, no motion lines, no blur. Same 9:16 picture.")

JOBS = {
 "IB-r1": ("P1.png",
   "ONLY his two arms change (the young man sitting on the counter at picture left). "
   "His RIGHT arm (the one whose open hand is raised beside his face on picture LEFT) swings down and across in front "
   "of his body toward the kadhai: MID-REACH. The right hand is now in front of the middle of his chest, at about the "
   "height of the bottom of his navy t-shirt's yellow collar plus a hand lower, halfway between where it was and the "
   "kadhai, palm facing down, fingers together and relaxed, pointing toward the kadhai (picture right); we see the back "
   "of the hand, the thumb on the side toward his chest. The elbow bent, the denim jacket sleeve with its yellow cuff "
   "follows the arm. "
   "His LEFT arm (the hand raised on picture RIGHT, near the kadhai) comes down: the left hand rests flat on the black "
   "granite counter top beside his left thigh (picture right of his shorts), palm down, fingers toward the camera, "
   "fully on top of the counter. "
   "Mother (standing at picture right) does not change at all: her right hand stirs the kadhai with the ladle exactly "
   "as drawn, her left hand on the counter exactly as drawn, her head upright, smiling at him."),
 "IB-r2": ("P2-reg.png",
   "ONLY two things change. "
   "1) Mother's RIGHT arm and the ladle: she has lifted the ladle UP, ready to tap. The ladle's bowl is now about a "
   "hand's width ABOVE his right wrist (not touching it), the ladle pointing down at his wrist, its handle still in her "
   "right hand with her fingers wrapped round it, her elbow and hand a little higher than in image 1; the same steel "
   "ladle, the same bangles. Her head, face, body, saree and left hand do not change. "
   "2) His RIGHT hand (the one reaching into the kadhai): a little lower, the fingertips down among the potatoes inside "
   "the kadhai, thumb and two fingers closing round one potato (the potato still in the kadhai). The same arm, sleeve "
   "and yellow cuff, the forearm at nearly the same angle. His LEFT hand stays flat on the counter top exactly as drawn. "
   "His head and face do not change."),
 "IB-b1": ("P2-reg.png",
   "ONLY two things change. "
   "1) His RIGHT hand (the one at the kadhai, pinching a potato): it has lifted the potato UP and out of the kadhai, "
   "about a hand's width above the kadhai's rim, starting to pull back toward himself (a little toward picture left), "
   "the potato pinched between thumb and two fingers, the forearm a little higher and bent a little more at the elbow. "
   "The same sleeve and yellow cuff. His LEFT hand stays flat on the counter top exactly as drawn. His head and face "
   "do not change. "
   "2) Mother's RIGHT arm and the ladle: the ladle has just tapped and is lifting OFF his wrist: its bowl a few "
   "centimetres above where his wrist was, still in her right hand, fingers wrapped round the handle. Her head, face, "
   "body, saree and left hand do not change."),
 "IB-b2": ("P3-reg.png",
   "ONLY two things change. "
   "1) His RIGHT arm (the one holding the potato at his mouth in image 1): the hand is now HALFWAY between the kadhai "
   "and his mouth: in front of his chest, a little below his chin and a little toward the kadhai (picture right), the "
   "elbow bent lower, still pinching the SAME small potato between thumb and two fingers, the potato a little away from "
   "his lips. The same sleeve and yellow cuff. His mouth stays open as drawn (about to bite). His LEFT hand stays flat "
   "on the counter top exactly as drawn. "
   "2) Mother's RIGHT arm and the ladle: the ladle is on its way back into the kadhai: the bowl just ABOVE the potatoes "
   "near the kadhai's left side (a little higher and a little more to picture left than in image 1), the handle in her "
   "right hand, fingers wrapped round it, her forearm a little higher. Her head, face, body, saree and left hand do "
   "not change."),
}
jobs = []
for jid, (key, change) in JOBS.items():
    jobs.append({"id": jid + SUF, "refs": [f"{REL}/frames/{key}"], "out": f"{REL}/ib/raw/{jid}{SUF}.png",
                 "prompt": KEEP + change + " The fixed set and contact rules (must stay true): " + PHYS + TAIL})
(HERE / f"jobs{SUF}.json").write_text(json.dumps({"defaults": {"aspect": "9:16"}, "jobs": jobs}, indent=1))
print(len(jobs), "jobs", [len(j["prompt"]) for j in jobs])
