"""Scene 5 v3 (QA B8): open laughing eyes on the LOCKED S5-04 heads of him and A (features only).
Round 1: eyes-open versions of the plate's wide laugh (mouth untouched), 2 variants each; pick one, then round 2
rebuilds the mouth states (half, smile) on the picked eyes. Run: python3 make_jobs_eyes.py [2 <him-pick> <a-pick>]"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REL = "projects/thoda-waqt-hi/anim/S5"
F2 = f"{REL}/faces2/crops"

KEEP = ("Square 1:1 frame. Edit image 1, this exact picture. Keep EVERYTHING identical, pixel for pixel: the same framing "
        "and size, the same head position, tilt and angle, the hair and every hair strand (strands that hang in front of "
        "the eyes stay in front of them, unchanged), the ears, the nose, the open laughing mouth with its teeth and "
        "tongue EXACTLY as it is, the chin, the neck, the clothes, the skin colour, the warm golden late-afternoon light "
        "and shadows, the background, the same anime cel style with clean dark ink outlines and flat cel colour; do not "
        "simplify, do not move, resize or redraw anything else. ONLY the two eyes and the eyebrows change, as written. ")
TAIL = (" Both eyes the same size and openness, matching each other, same height on the face. Not shocked or scared: "
        "no white showing all around the iris, no tiny pupils. Eyes dry, no tears, no sparkle stars, no blush lines, no "
        "sweat drops. Image 2 is ONLY a guide for this person's eye colour and how his open eyes are drawn; do not copy "
        "anything else from image 2. No text, no labels.")
HIM = ("He is laughing happily with his friends, head tilted back a little. His eyes are now OPEN and bright, looking "
       "toward his friends on the right side of the picture: amber-yellow irises with a dark pupil and one small white "
       "highlight each, drawn like his open eyes in image 2. ")
A = ("He is a stocky young man laughing happily with his friends. His eyes are now OPEN and bright, looking toward his "
     "friend on the left side of the picture: warm brown irises with a dark pupil and one small white highlight each, "
     "drawn like his open eyes in image 2. ")
V1 = ("A warm laughing look: the lower eyelids pushed up by the raised laughing cheeks so each eye is a little narrowed "
      "from below in a happy curve, about two thirds of the round iris showing, the upper lids arched high, a tiny laugh "
      "crease at the outer corner of each eye; the eyebrows lifted and relaxed in soft high arches, never pulled together.")
V2 = ("A bright open laughing look: the eyes clearly open with the round iris almost fully showing, the lower eyelids "
      "pushed up only a little by the raised cheeks, the upper lids arched high, a tiny laugh crease at the outer corner "
      "of each eye; the eyebrows raised high in soft relaxed arches, never pulled together.")

jobs = []
if len(sys.argv) == 1:
    for face, who, ref in (("him04", HIM, "him02"), ("a04", A, "a02")):
        for v, txt in (("v1", V1), ("v2", V2)):
            jobs.append(dict(id=f"{face}-eo-{v}", out=f"{REL}/faces3/raw/{face}-eo-{v}.png",
                             refs=[f"{F2}/{face}-1024.png", f"{F2}/{ref}-1024.png"], prompt=KEEP + who + txt + TAIL))
    (HERE / "jobs-eyes.json").write_text(json.dumps({"defaults": {"aspect": "1:1"}, "jobs": jobs}, indent=1))
print(len(jobs), "jobs")

# Round 2 (picked: him04 v1, a04 v1): mouth states on the eyes-open base (base/<face>-eo-1024.png = plate + picked eyes)
KEEP2 = ("Square 1:1 frame. Edit this exact picture. Keep EVERYTHING identical, pixel for pixel: the same framing and "
         "size, the same head position and angle, the hair and every hair strand, the ears, the nose, the OPEN EYES and "
         "eyebrows exactly as they are (same irises, highlights, lids and gaze), the neck, the clothes, the skin colour, "
         "the warm golden late-afternoon light and shadows, the background, the same anime cel style with clean dark ink "
         "outlines and flat cel colour; do not simplify, do not move, resize or redraw anything. ONLY the mouth changes "
         "(the lips and the opening, the jaw a hair with it, the cheeks right beside it). ")
LAUGH2 = "He is laughing with his friends, eyes open and bright. "
LIPS = (" The mouth keeps its exact place and size on the face, the corners where they are; ONE upper lip line and ONE "
        "lower lip with ONE clean contour (never a second line or a double lower lip, never two chins); the same lip "
        "and ink colours as the original; no new wrinkles; the chin outline moves only as much as the jaw needs. "
        "Eyes dry, no tears. No text, no labels.")
HALF = ("The SAME laugh with the mouth HALF as open: the opening about half as tall as the original, the upper teeth "
        "along the top, less of the dark inside and the tongue; the cheeks still pushed up.")
SMILE = ("The laugh settling into a big CLOSED-mouth smile: the lips together in one curved dark line, both corners up "
         "high, the cheeks pushed up, no teeth, no gap.")
if len(sys.argv) > 1 and sys.argv[1] == "2":
    for face in ("him04", "a04"):
        for st, txt in (("half", HALF), ("smile", SMILE)):
            jobs.append(dict(id=f"{face}-{st}", out=f"{REL}/faces3/raw/{face}-{st}.png",
                             refs=[f"{REL}/faces3/base/{face}-eo-1024.png"], prompt=KEEP2 + LAUGH2 + txt + LIPS))
    (HERE / "jobs-mouths.json").write_text(json.dumps({"defaults": {"aspect": "1:1"}, "jobs": jobs}, indent=1))
    print(len(jobs), "mouth jobs")

# Round 3: B (profile). His plate eye is open but neutral; give it the same warm open laughing eye (no squeeze),
# then (round 4) rebuild his half and smile on it. Run: python3 make_jobs_eyes.py 3 | 4
B_EYE = ("He is a slim young man in three-quarter profile, laughing happily toward his friends on the left. Keep his "
         "open laughing mouth EXACTLY as it is. ONLY his eye and eyebrow change: the eye stays OPEN and bright, same "
         "brown iris with its dark pupil and one small white highlight, looking left toward his friends, but now with a "
         "warm laughing look: the lower eyelid pushed up a little by the raised laughing cheek so the eye is slightly "
         "narrowed from below in a happy curve (about two thirds of the iris showing), the upper lid arched, a tiny laugh "
         "crease at the outer corner; the eyebrow lifted a little in a soft relaxed arch. Not squeezed shut, not a "
         "crescent. Eyes dry, no tears, no blush lines, no sparkle. No text, no labels.")
if len(sys.argv) > 1 and sys.argv[1] == "3":
    for v in ("v1", "v2"):
        jobs.append(dict(id=f"b04-eo-{v}", out=f"{REL}/faces3/raw/b04-eo-{v}.png",
                         refs=[f"{F2}/b04-1024.png"], prompt=KEEP + B_EYE))
    (HERE / "jobs-b-eyes.json").write_text(json.dumps({"defaults": {"aspect": "1:1"}, "jobs": jobs}, indent=1))
    print(len(jobs), "B eye jobs")
B_LAUGH = "He is a slim young man in three-quarter profile, laughing toward his friends on the left, eye open and bright. "
if len(sys.argv) > 1 and sys.argv[1] == "4":
    for st, txt in (("half", HALF), ("smile", SMILE.replace("both corners up high", "the corner up high"))):
        jobs.append(dict(id=f"b04-{st}", out=f"{REL}/faces3/raw/b04-{st}.png",
                         refs=[f"{REL}/faces3/base/b04-eo-1024.png"], prompt=KEEP2 + B_LAUGH + txt + LIPS))
    (HERE / "jobs-b-mouths.json").write_text(json.dumps({"defaults": {"aspect": "1:1"}, "jobs": jobs}, indent=1))
    print(len(jobs), "B mouth jobs")
