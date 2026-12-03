"""Agent B batch 3: shot 02 lean. leana moved his head ~100 px (too big), so the key = HALFWAY to leana and two
smaller in-betweens, all from the closed base (base02c) toward leana."""
import json
P = "projects/reel13-story-copy"
TB = f"{P}/s2anim/tools-b"
R = lambda n: f"{P}/s2anim/shots/02/raw/{n}.png"
X = ("Image 1 and image 2 are two keyframes of the same shot of our anime short (same camera, same classroom). Draw "
     "the in-between drawing that is only {f} of the way from image 1 to image 2: the big boy on the right leans "
     "{f} of the way toward his image 2 lean (his head about {px} pixels toward the picture-left and a little down "
     "toward the small boy's tin, tilting {f} as much), eyes looking down sideways at the small boy's burnt food, "
     "mouth CLOSED in the same smug smirk as image 1. His folded forearms, hands and the black watch stay EXACTLY as "
     "in image 1; his size, shirt and hair the same. Everything else is image 1 exactly: the small boy on the left "
     "(his face, hair, hands, his food, the lid, the cloth), the tiffin stack, the desks, the room and the children "
     "behind. Every body part anatomically possible. No text.")
jobs = [{"id": f"02-{n}", "prompt": X.format(f=f, px=px), "refs": [f"{TB}/base02c.png", f"{P}/s2anim/shots/02/raw/leana.png"],
         "out": R(n), "aspect": "9:16"} for n, f, px in [("H", "half", 50), ("H2", "half", 50),
                                                          ("Q1", "one sixth", 17), ("Q2", "one third", 33)]]
json.dump({"jobs": jobs}, open(f"{TB}/jobs3.json", "w"), indent=1)
