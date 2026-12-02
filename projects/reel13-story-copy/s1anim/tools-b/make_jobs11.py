"""Agent B fix round 2 batch C: shot 07 group, HEAD-ONLY edits of 3 kids on the warm base (the rest locked)."""
import json
P = "projects/reel13-story-copy"
BASE = f"{P}/s1anim/shots/07/raw/base-warm.png"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the change below. "
     "Change ONLY the HEADS (faces, hair, necks) of three children in the group at the right: the boy with short "
     "spiky black hair in the back centre, the bigger boy in the middle with the black watch, and the boy with the "
     "navy blue turban at the right edge. {c} Their shirts, arms, hands and bodies do not move. Every other child "
     "(the girl with glasses, the girl with the red ribbon, the girl with the yellow headband seen from behind, the "
     "curly-haired boy at the front right), the tiffins, the desks, the lonely boy at the left and the room stay "
     "pixel-identical. No text.")
jobs = []
for v in "ab":
    jobs.append({"id": f"07-gbob3{v}", "out": f"{P}/s1anim/shots/07/raw/gbob3{v}.png", "refs": [BASE], "prompt": G.format(c=(
        "Their heads dip a little forward and down toward the middle of the group, as if leaning in to share a joke, "
        "smiling with their mouths closed or slightly open."))})
    jobs.append({"id": f"07-glaugh3{v}", "out": f"{P}/s1anim/shots/07/raw/glaugh3{v}.png", "refs": [BASE], "prompt": G.format(c=(
        "They burst out laughing: heads tipped a little back, eyes squeezed shut, mouths wide open laughing."))})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs11.json", "w"), indent=1)
