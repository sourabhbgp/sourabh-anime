"""Agent B fix round 2 batch B: 05 turn in-betweens toward the ONE key (raw/Ta.png), 02 lean in-betweens with
their mouths + mouths on the lean key (raw/leanb.png), blinks drawn on the eyes-down faces (raw/ref-down.png)."""
import json
P = "projects/reel13-story-copy"
F = lambda n: f"{P}/board/frames/S1-{n}.png"
SH = lambda s, n: f"{P}/s1anim/shots/{s}/{n}"
jobs = []


def J(id_, out, refs, prompt):
    jobs.append({"id": id_, "prompt": prompt, "refs": refs, "out": out})


# ---- 05 turn: in-betweens from the plate pose (image 1) to the end pose (image 2)
T05 = ("Image 1 is an approved frame of our anime short; image 2 is the END pose of the big boy's turn (same shot). "
       "Return image 1 edited in place: identical camera, framing, crop, scale, colours, lighting, outlines and line "
       "style; the small boy on the left, his food, the desks, the tiffin stack, the background children, the "
       "chalkboard and the room stay exactly as in image 1. Change ONLY the big boy on the right into an IN-BETWEEN "
       "pose of his turn, {f} of the way from image 1 to image 2: {p} He keeps exactly the same body size, head size, "
       "hair, white short-sleeve shirt (same white), grey shorts, white socks and white sneakers as in both images; the "
       "red, yellow and blue tiffin stack stays in front of him unchanged. Whole body turns together (hips, knees, feet, "
       "chest, head), anatomically possible. A broad closed-mouth grin (lips closed or a thin line of teeth), happy "
       "squeezed eyes. No text.")
STEPS = {
 "i1": ("about one quarter", "his head has come down level and turned to a three-quarter view toward the "
        "picture-right; his chest has turned only slightly (about 15 degrees) toward the picture-right; both forearms "
        "still rest on the desk (his left forearm, picture-right, sliding back toward the desk edge); his knees and "
        "feet under the desk have started to swing a little toward the picture-right."),
 "i2": ("about half", "his head is turned almost to profile toward the picture-right; his upper body is turned "
        "about 30 degrees toward the picture-right so we start to see the side of his back; his right forearm "
        "(picture-left, with the black watch) stays on the desk; his left arm (picture-right) has come off the desk and "
        "is moving down toward his thigh; his knees and feet under the desk are swung halfway toward the aisle."),
 "i3": ("about three quarters", "almost the pose of image 2: his head in profile looking to the picture-right, his "
        "upper body turned about 50 degrees so we see more of his back, right forearm with the watch on the desk, left "
        "hand just reaching his thigh, his knees and feet nearly as far toward the aisle as in image 2."),
}
for nm, (f, p) in STEPS.items():
    for v in "ab":
        J(f"05-{nm}{v}", SH("05", f"raw/j{nm[1:]}{v}.png"), [F("05a"), SH("05", "raw/Ta.png")], T05.format(f=f, p=p))

# ---- 02 lean: in-betweens toward raw/leanb.png with their own mouths, and the key's mouths
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (the small boy, his tin and lid, the desks and the "
     "room stay identical). Eyes dry, no tears. No text.")
MOUTH = {"aa": ("his mouth open saying 'aa' in a sneering drawl: a clearly open mouth, taller than a closed smile, "
                "dark inside clearly visible, his upper teeth showing as a white band, the lower lip dropped, one "
                "corner curled up in a smirk; not a laugh, not a shout, no tongue."),
         "slight": "his lips just parted while talking: a short narrow dark gap between the lips, one corner curled up.",
         "o": "his mouth a small rounded 'u' shape while talking (small, not a kiss face), one corner still a bit up."}
LIN = ("the big boy on the right is in the middle of leaning in toward the small boy: his head and shoulders are "
       "{f} of the way from their position in image 1 to their position in image 2 (image 2 is the end of the lean: "
       "head lower, tilted toward the small boy's tin, eyes looking down sideways at the burnt food). His forearms stay "
       "folded on the desk as in image 1, the black watch on the same wrist; same size, same white shirt, same hair. ")
for nm, f, m in [("L1", "one quarter", "aa"), ("L2", "half", "aa"), ("L3", "three quarters", "slight")]:
    J(f"02-{nm}", SH("02", f"raw/{nm}.png"), [SH("02", "raw/ref-down.png"), SH("02", "raw/leanb.png")],
      G.format(c=LIN.format(f=f) + "His mouth: " + MOUTH[m]) + " Image 2 is only the end pose; return image 1 edited.")
for m in ["aa", "slight", "o"]:
    J(f"02-K{m}", SH("02", f"raw/K{m}.png"), [SH("02", "raw/leanb.png")], G.format(c=(
      "the big boy's mouth only: " + MOUTH[m] + " Keep his eyes, eyebrows, hair, head position and tilt, face shape "
      "and nose exactly as they are.")))

# ---- blinks on the eyes-down faces
BL = ("the small boy's eyes only: he blinks, both eyes fully CLOSED: the upper eyelids down, each eye a soft curved "
      "closed lash line where the eye is (looking down), the eyebrows exactly as they are, skin-coloured lids. His "
      "head, hair, mouth and hands do not change.")
for sh in ["02", "05", "07"]:
    J(f"{sh}-blinkd", SH(sh, "raw/blinkd.png"), [SH(sh, "raw/ref-down.png")], G.format(c=BL))
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs10.json", "w"), indent=1)
print(len(jobs), "jobs")
