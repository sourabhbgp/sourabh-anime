"""Hook step 2, Codex batch 2: full-size in-place edits of the H-00 turn and the H-06 sink from the guide cells."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
FR = ROOT / "projects/darwaza-hi/board/frames"
rel = lambda p: str(Path(p).resolve().relative_to(ROOT))
KEEP0 = ("Edit image 1 in place. Keep the whole picture identical: the same framing and size, {bg}, the light, and the anime style and line quality of image 1. "
         "Do not move, zoom, crop or mirror anything. Change ONLY the woman's {what}, to exactly the pose of the woman in image 2 (image 2 is only a pose guide: do not copy "
         "its blur, softness, colours or background). She stays exactly the woman of image 1: {who} ")
BG00 = "the blue wall, framed photo, plant, cabinet, the wooden door on picture-right, the pendant lamp at the top, the mustard sweater at the left edge"
WHO = ("an old Indian woman of about 60, grey hair in a low bun with loose strands, thin gold oval reading glasses, small maroon bindi, maroon-brown shawl over a faded rose "
       "saree, gold stud earrings; same face, same wrinkles and age, same head size. Eyes open, dry, no tears. Do not simplify. No text.")
T = {"e2": ("H-00a", "Only her EYES have moved: they look up toward the door on picture-right; her head, shoulders, brows and closed mouth stay exactly as image 1."),
     "e3": ("H-00a", "Her head has begun to lift and turn toward picture-right, about a third of the way, brows starting to rise, lips just parting."),
     "e4": ("H-00b", "Her head is halfway between bowed and turned: lifted and turned toward picture-right less than in image 1, brows up, mouth opening."),
     "e5": ("H-00b", "Her head is almost at the angle of image 1, a little less turned and lifted, brows up, mouth open in a hopeful call.")}
jobs = []
for k, (base, act) in T.items():
    g = {"e2": "g02", "e3": "g03", "e4": "g04", "e5": "g05"}[k]
    jobs.append(dict(id=f"H00-turn-{k}", aspect="9:16", out=rel(HERE / f"turn/{k}.png"), refs=[rel(FR / f"{base}.png"), rel(HERE / f"turn/g/{g}.png")],
                     prompt=KEEP0.format(bg=BG00, what="head, face and shoulders", who=WHO) + act))
BG06 = ("the plaster wall with its crack and falling flakes, the wooden door frame on picture-right, the key hook with keys, the light switch, the dark blue hall behind on "
        "picture-left with its small lamp")
WHO6 = ("an old Indian woman of about 60, grey hair in a low bun with loose strands, maroon-brown shawl over a faded rose saree, gold stud earrings; same face, wrinkles and "
        "age, same head size. Eyes dry, no tears, no blood. Do not simplify. No text.")
S = {"s2": ("H-06a", "Her forehead is still against the wall, eyes squeezed shut, mouth open in pain; her body has started to slide down a little; her gold glasses have flown a little further from her face and are falling, exactly where they are in image 2."),
     "s3": ("H-06a", "She has slid lower down the wall, her head tipping away from it toward us, eyes closing, mouth open; the gold glasses are lower, falling past her chin, exactly where they are in image 2."),
     "s4": ("H-06b", "She is a little higher than in image 1, sliding down, her head turned toward us, eyes closed, mouth slack; the gold glasses are falling near her chest, exactly where they are in image 2."),
     "s5": ("H-06b", "She is almost as in image 1, only slightly higher on the wall; the gold glasses are falling, exactly where they are in image 2.")}
for k, (base, act) in S.items():
    g = {"s2": "g02", "s3": "g03", "s4": "g04", "s5": "g05"}[k]
    jobs.append(dict(id=f"H06-sink-{k}", aspect="9:16", out=rel(HERE / f"sink/{k}.png"), refs=[rel(FR / f"{base}.png"), rel(HERE / f"sink/g/{g}.png")],
                     prompt=KEEP0.format(bg=BG06, what="body, head, face and the falling glasses", who=WHO6) + act))
json.dump({"jobs": jobs}, open(HERE / "jobs-2.json", "w"), indent=1)
print(len(jobs))
