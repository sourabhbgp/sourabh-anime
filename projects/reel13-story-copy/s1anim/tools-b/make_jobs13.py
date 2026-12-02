"""Agent B fix round 3: shot 05 settle after the laugh, facing front, smug grin with OPEN eyes (from d05 = i0)."""
import json
P = "projects/reel13-story-copy"
D = f"{P}/s1anim/shots/05"
G = ("Image 1 is a frame of our anime short. Return the SAME image edited in place: identical camera, framing, crop, "
     "scale, colours, lighting, outlines, line style and every detail, except the change below. Change ONLY the big "
     "boy on the right in the white shirt: his EYES OPEN: smug, half-lidded eyes (upper lids lowered to about half), "
     "pupils looking down and to the picture-left toward the small boy eating at the left desk; eyebrows relaxed and "
     "cocky; he keeps the same broad closed-mouth smug grin. His head stays exactly where it is, facing the camera, "
     "the same size, same hair, same ears; his shirt, arms, watch, hands, legs and shoes do not change. The small boy, "
     "the desks, the tiffins, the background children and the room stay identical. No text.")
jobs = [{"id": f"05-smug{v}", "out": f"{D}/raw/smug{v}.png", "refs": [f"{D}/d05.png"], "prompt": G} for v in "ab"]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs13.json", "w"), indent=1)
