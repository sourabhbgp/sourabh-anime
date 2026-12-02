"""Agent B fix round 3 (2026-12-02): shot 04 bully eyes to the boy (picture LEFT), a relaxed smug open smirk."""
import json
P = "projects/reel13-story-copy"
PL = f"{P}/board/frames/S1-04a.png"
SH = lambda n: f"{P}/s1anim/shots/04/raw/{n}"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else; his head position, face shape, hair, ears, nose, skin and the blurred boy in the foreground stay "
     "identical). No marks, moles or spots on his face. No text.")
EYES = ("the big boy's EYES only: he looks DOWN and to the PICTURE-LEFT, at the small boy sitting in the blurred "
        "foreground at the bottom-left: both pupils move to the picture-left corners of his eyes and a little down, "
        "upper lids lowered to about half (smug, mocking, half-lidded), eyebrows exactly as they are. The same eye "
        "shapes, same lashes and line weight; only the pupils and the upper lids change. His mouth stays exactly as "
        "it is. ")
SMIRK = ("the big boy's MOUTH only: a relaxed, smug open smirk while saying 'ae' in a mocking drawl: lips loosely "
         "parted, the dark inside of the mouth and a thin line of upper teeth showing, both corners turned UP, the "
         "picture-right corner a little higher; loose and cocky, NOT clenched, NOT bared teeth, NOT a grimace, NOT "
         "a laugh, no tongue. The mouth stays at exactly the same place and size as his closed mouth in image 1. "
         "His eyes, eyebrows and everything else stay exactly as they are. ")
jobs = []
for v in "ab":
    jobs.append({"id": f"04-eyesL{v}", "out": SH(f"eyesL{v}.png"), "refs": [PL], "prompt": G.format(c=EYES)})
    jobs.append({"id": f"04-smirk{v}", "out": SH(f"smirk{v}.png"), "refs": [PL], "prompt": G.format(c=SMIRK)})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs12.json", "w"), indent=1)
print(len(jobs), "jobs")
