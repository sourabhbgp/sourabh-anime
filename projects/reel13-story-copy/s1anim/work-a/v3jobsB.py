import json
R = "projects/reel13-story-copy/"; A = R + "s1anim/work-a/"
KEEP = ("Return the SAME picture: same framing and size, same camera, same line art, colours, light, texture, style "
        "and every object exactly where it is. Everything else stays pixel-identical. Do not crop, zoom, shift, "
        "recolour or restyle anything. No text.")
HEAD = "IN-PLACE EDIT of image 1, a frame from our anime film. "
jobs = []
def J(id, out, prompt, refs):
    jobs.append({"id": id, "out": A + out, "prompt": prompt, "refs": refs, "aspect": "9:16"})
for side, hand, wall in (("L", "the hand on the picture LEFT (his right hand)", "LEFT"), ("R", "the hand on the picture RIGHT (his left hand)", "RIGHT")):
    for k in "ab":
        J(f"01-{side}1{k}", f"01/v3/{side}1{k}.png", HEAD + KEEP + f" Change ONLY {hand}: it stays at the same place "
          f"holding the lid's side, but its index and middle fingertips slide down off the lid's rim and PRESS DOWN on "
          f"the small round steel clip (latch) on the box's {wall} side wall just below the lid, pushing the clip so it "
          "starts to flip open (the clip tilted about halfway down). Same small child hand, five fingers, same skin and "
          "line art. The other hand, the arms, the lid, the box, the food, the cloth and the desk do not change.",
          [A + "01/v3/C0.png"])
for st, how in (("mid", "about one finger-width"), ("hi", "about two finger-widths")):
    for k in "ab":
        J(f"03-lift-{st}{k}", f"03/v3/lift-{st}{k}.png", HEAD + KEEP + " Change ONLY the boy's right hand resting in "
          "the steel tin (picture left, lower part): with his thumb and index finger he picks up a small torn bit of "
          f"the burnt paratha and lifts it {how} above the paratha, slowly; the hand and the wrist rise with it by the "
          "same small amount, the forearm stays on the same line. Five fingers, same skin and line art. His face, "
          "mouth, eyes, shirt, the tin, the rest of the food, the lid and everything else do not change.",
          [A + "03/v3/d3-base.png"])
json.dump({"jobs": jobs}, open("jobs-v3b.json", "w"), indent=1); print(len(jobs))
