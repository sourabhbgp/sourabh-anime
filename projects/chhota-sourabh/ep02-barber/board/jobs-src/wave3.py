import json, sys
sys.path.insert(0, 'projects/chhota-sourabh/ep02-barber/board/jobs-src')
from blocks import *
J = []
def job(id, refs, prompt, note):
    J.append({"id": id, "aspect": "9:16", "refs": refs, "prompt": prompt, "out": F + id + ".png", "note": note})
job("S1-03a", [F + "S0-shop-A.png", C1, C3, MASTER],
 STYLE + "CAMERA B (wide): the shop from the first attached image (chair 1, the bench, the hairstyle chart, the calendar, "
 "the curtain, the bright open shop front at the far picture-left), seen from the counter in front of chair 1, lens at "
 "0.95 m, level, framed around the boy and the brush. FOREGROUND: the neck brush standing on the counter at the bottom "
 "picture-left (x 6 to 30 %), its white dome between 52 and 70 % from the top of the frame, its red handle going down "
 "and its base cut by the bottom edge; no counter edge or line across the frame. " + BRUSH +
 "THE BOY at x 52 %, his head high in the frame, 22 to 34 % from the top, his face about 20 % of the frame width. He SITS "
 "ON a worn wooden plank that lies across the two chrome arms of the maroon barber chair, exactly as in the seated view "
 "of the barber-look sheet: the plank is UNDER him, hidden by the cape, and only its two short ends show at hip level "
 "where they rest on the chair arms on both sides. NOTHING lies across his chest or lap; no bar or tray in front of him. "
 "The cape falls from his neck over his knees and is cut by the bottom edge: no feet, no footrest. " + BOY +
 "POSE: he leans about 12 degrees forward and toward the picture-left, head and shoulders, toward the brush. FACE "
 "(longing): BOTH irises turned DOWN and to the picture-LEFT, onto the brush in the lower-left foreground; upper lids "
 "high so the irises are fully visible; inner ends of the brows softly up; lips rolled in and pressed shut. "
 + BARBER + "He stands at the picture-right beside the chair, seen chest to waist, cut by the top and right edges (no "
 "face, no neck), comb in his pocket. His LEFT hand: four fingertips resting lightly on the top of the boy's head, gently "
 "easing him back upright, no thumb pressure, no grip; the kada and red thread on that wrist. His RIGHT hand holds the "
 "long steel scissors OPEN, raised and waiting in the air right beside the picture-right side of the boy's head, at the "
 "height of his ear, blades a hand's width from the ear. " + guards("dry") + NOTEXT,
 "S03 P2 + F4 v2: he sits ON the plank (nothing across his lap); leans to the brush; fingertips ease him back; scissors open by his ear")
json.dump({"board": B, "jobs": J}, open(B + "/jobs-board-5-wave3.json", "w"), indent=1)
