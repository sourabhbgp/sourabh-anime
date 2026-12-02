"""Agent B fix round 1 (2026-12-02): small smug mouths 02/04, 05 turn at constant size + clean bg + kids, 07 plate fix."""
import json
P = "projects/reel13-story-copy"
F = lambda n: f"{P}/board/frames/S1-{n}.png"
SH = lambda s, n: f"{P}/s1anim/shots/{s}/{n}"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else; the room, desks, tiffins, other people and their hands stay identical). Eyes dry, no tears. No text.")
BULLY = ("Keep the big boy's eyes, eyebrows, hair, head position, face shape, nose and line weight exactly as they are; "
         "only his lips and the mouth opening change. He is quietly smug and sneering, NOT laughing and NOT shouting: "
         "a small mouth, the same line weight as his closed smile in image 1.")
jobs = []


def J(id_, out, refs, prompt, **kw):
    jobs.append({"id": id_, "prompt": prompt, "refs": refs, "out": out, **kw})


AA = ("the big boy's mouth opens only a little, as when he drawls 'aa' lazily: a SMALL open mouth, about half as tall "
      "and a little narrower than a normal open mouth, a short dark opening with at most a thin sliver of upper teeth, "
      "NO tongue visible, the corner on his cheek side still curled up in a smirk. ")
EE = ("the big boy says 'ee' in a narrow one-sided smirk: the lips part only on ONE side of his mouth (the corner "
      "that is curled up), showing a short narrow strip of closed teeth there, the other side of the mouth stays closed; "
      "small, sly, sneering, no wide grin, no grimace. ")
for shot in ["02", "04"]:
    pl = F(shot + "a")
    for v in "12":
        J(f"{shot}-m-aa2{v}", SH(shot, f"raw/m-aa2{v}.png"), [pl], G.format(c="the big boy's mouth only: " + AA + BULLY))
        J(f"{shot}-m-ee2{v}", SH(shot, f"raw/m-ee2{v}.png"), [pl], G.format(c="the big boy's mouth only: " + EE + BULLY))

# ---- 05: the big boy turns away, constant size
SIZE = ("He keeps EXACTLY his size from image 1: his head is the same size as in image 1, the top of his hair no higher "
        "than in image 1, his shoulders no wider than his body in image 1; he stays seated in the same seat behind the "
        "same red, yellow and blue tiffin stack, which stays in front of him, unchanged. Same white short-sleeve school "
        "shirt, same black spiky hair. ")
KEEP05 = ("The small boy on the left, his food, the desks, the background children, the chalkboard and the room do not "
          "change at all. ")
BASE05 = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
          "framing, crop, scale, colours, lighting, outlines and line style. Change ONLY the big boy on the right: {p} "
          + SIZE + KEEP05 + "No text.")
POSEREF = " Image 2 shows only the pose to copy; ignore its size, use image 1's size."
T = {
 "i1": ("he has just finished laughing: his head comes back down level from the thrown-back laugh and starts to turn "
        "toward the picture-right, face in a slight three-quarter view, eyes still squeezed happy, a broad CLOSED-mouth "
        "grin (no teeth gap, no open mouth), shoulders starting to turn.", F("05a")),
 "i2": ("he turns away toward the front of the class: face in three-quarter view toward the picture-right, a closed "
        "smug smile, eyes half shut, his upper body turned a quarter away, his left arm (picture-left) now hidden behind "
        "his body, his right forearm still on the desk beside the tiffin stack with a black digital watch on the wrist.",
        SH("05", "raw/t1.png")),
 "i3": ("he turns further away: his head in profile looking toward the picture-right, a closed smug smile, we see his "
        "ear and the side of his face, upper body half turned away so we see half of his back, right forearm on the "
        "desk beside the tiffin stack with a black digital watch on the wrist.", SH("05", "raw/t2.png")),
 "i4": ("he has almost turned his back to us: the back and side of his head, his ear, only the edge of his cheek (the "
        "cheek outline closed, no mouth, no teeth, no eyebrow visible), the back of his white shirt, right forearm "
        "resting beside the tiffin stack with a black digital watch on the wrist.", SH("05", "raw/t3.png")),
 "t5": ("he now sits with his BACK to the camera, turned toward the front of the class: the back of his head and "
        "spiky hair, his ear and only the closed outline of his cheek at the picture-right (NO teeth, NO mouth, NO "
        "eyebrow visible, no stray lines), the back of his white shirt, his right forearm resting beside the tiffin "
        "stack at the picture-right with a black digital watch on the wrist.", F("05b")),
}
for nm, (p, ref) in T.items():
    for v in ("a", "b"):
        J(f"05-{nm}{v}", SH("05", f"raw/{nm}{v}.png"), [F("05a"), ref], BASE05.format(p=p) + POSEREF)
J("05-cleanbg", SH("05", "raw/cleanbg.png"), [F("05a")],
  "Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, framing, "
  "crop, scale, colours, lighting, outlines and line style. Change ONLY: the big laughing boy on the right is removed "
  "completely; where he sat we now see his empty wooden chair back, the empty desk behind the tiffin stack, the "
  "classroom behind him (the background desks, the seated children in the back rows seen from behind, the green "
  "chalkboard and wall) continuing naturally. The red, yellow and blue tiffin stack stays on the desk exactly where "
  "it is. The small boy on the left and everything else stay identical. No text.")
for v, p in [("k1", "shoulders hunched up and shaking with laughter, heads tilted a little down"),
             ("k2", "shoulders shaking with laughter, heads tilted a little to one side and back")]:
    J(f"05-{v}", SH("05", f"raw/{v}.png"), [F("05a")], G.format(c=(
        "the three seated children in the back rows seen from behind, between the small boy's head and the big boy "
        f"(and the one just left of the small boy's head), react to the laugh: {p}, still facing the chalkboard. "
        "Small changes only. The big laughing boy, the small boy and the room stay identical.")))

# ---- 07: plate continuity fix
J07 = ("Change ONLY the lonely small boy sitting alone at the left desk and his lunch on that desk: his lunch is now "
       "the SAME lunch as in image 2: a rectangular dull steel tiffin box (not a round dish) holding dark, burnt, "
       "blackened parathas, resting on a red checked cloth (gamchha) spread on the desk, drawn small at this wide "
       "shot's scale. His right eye (picture-left) is golden yellow, his left eye brown, as the small boy in image 2. "
       "His pose, hand at his mouth, hair, uniform and size stay as in image 1. The group of children on the right, "
       "the room, the windows, the light and every other desk stay identical. Image 2 is another approved frame of the "
       "same scene: copy only the lunch box, the burnt parathas, the cloth and his eye colour from it. No text.")
for v in "ab":
    J(f"07-fix{v}", SH("07", f"raw/fix{v}.png"), [F("07a"), F("02a")],
      G.split("Change ONLY")[0] + J07)
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs4.json", "w"), indent=1)
print(len(jobs), "jobs")
