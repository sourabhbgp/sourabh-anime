"""Codex jobs for Scenes 6+7: mouth, laugh and blink states as in-place edits of the tight crops (crops/*-1024.png),
Scene 5 v2 method. Run: python3 make_jobs.py -> jobs.json, then scripts/codex_image.py --jobs ... (no board: no gate)."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
REL = "projects/thoda-waqt-hi/anim/S6-S7/faces"

KEEP = ("Square 1:1 frame. Edit this exact picture. Keep EVERYTHING identical, pixel for pixel: the same framing and "
        "size, the same head position and angle, the hair and every hair strand, the ears, the nose, the neck, the "
        "clothes, the skin colour and every skin line, the warm indoor evening light and shadows, the background, the "
        "same anime cel style with clean dark ink outlines and flat cel colour; do not simplify, do not move, resize or "
        "redraw anything. ")
LIPS = (" The mouth keeps its exact place and size on the face, the corners where they are; ONE upper lip line and ONE "
        "lower lip with ONE clean contour (never a second line or a double lower lip, never two chins); the same lip "
        "and ink colours as the original; no new wrinkles; the chin outline moves only as much as the jaw needs. "
        "Brows relaxed and level, never pulled up and together. Eyes dry, no tears. No text, no labels.")
ONLY_MOUTH = "ONLY the mouth changes (the lips and the opening, the jaw a hair with it); the eyes and eyebrows stay EXACTLY as they are. "
MOUTH_CHEEKS = "ONLY the mouth and the cheeks right beside it change, as written; the eyes and eyebrows stay EXACTLY as they are. "
EYES_ONLY = ("ONLY his eyelids change, as written; the eyebrows, the mouth, the nose and everything else stay EXACTLY as they "
             "are. ")


def job(id_, crop, pre, txt, end=LIPS):
    return dict(id=id_, out=f"{REL}/raw/{id_}.png", refs=[f"{REL}/crops/{crop}-1024.png"], prompt=KEEP + pre + txt + end)


SP = {
    "closed": "Mouth CLOSED, as on an 'm': the lips meet in one soft dark line about the width of the original mouth, the "
              "corners up (a happy face), no teeth, no gap; the chin a little higher because the jaw is closed.",
    "slight": "Mouth only SLIGHTLY open, as on a soft consonant: a thin dark gap between the lips about one quarter as tall "
              "as the original opening, the lower edge of the upper teeth just visible, the same width and happy corners.",
    "o": "Mouth on the vowel 'o' / 'oo': the lips pushed slightly forward and rounded, the opening a small dark rounded "
         "oval about half as wide as the original mouth and a little taller than wide, only a hint of the upper teeth.",
    "ee": "Mouth on the vowel 'ee': the lips stretched a little wider sideways, the opening a narrow slit showing the upper "
          "and lower teeth close together, the jaw almost closed, the corners up.",
    "aa": "Mouth open on the vowel 'aa': the opening about one third as tall as it is wide, the upper teeth along the top, "
          "the dark inside below them, the corners up.",
    "smile": "Mouth CLOSED in a warm happy smile: the lips together in one dark curved line, both corners turned up, no "
             "teeth, no gap.",
}
HIM63 = "He is a cheerful young man calling into the house, 'Mummy!', bright and happy. "
HIM71A = "He is a young man grinning proudly at his mother like a kid, saying 'Dho liye!'. "
MUM71B = ("She is a mother of about 40 to 45 at the stove, playfully mock-scolding her son with smiling eyes, saying "
          "'Chal hat!' (never angry). ")
LAUGH_HALF = ("The SAME laugh with the mouth HALF as open: the opening about half as tall as the original, the upper teeth "
              "along the top, less of the dark inside and the tongue; the cheeks still pushed up high, the eyes exactly as they are.")
LAUGH_SMILE = ("The laugh settling for a breath into a big CLOSED-mouth smile: the lips together in one curved dark line, "
               "both corners up high, the cheeks pushed up; the eyes exactly as they are.")

JOBS = []
for st in ("closed", "slight", "o", "ee", "smile"):
    JOBS.append(job(f"him63-{st}", "him63", ONLY_MOUTH, HIM63 + SP[st]))
for st in ("closed", "slight", "o", "ee"):
    JOBS.append(job(f"him71a-{st}", "him71a", ONLY_MOUTH, HIM71A + SP[st]))
for st in ("slight", "aa", "ee", "smile"):
    JOBS.append(job(f"mum71b-{st}", "mum71b", ONLY_MOUTH, MUM71B + SP[st]))
JOBS.append(job("him71b-half", "him71b", MOUTH_CHEEKS, "He is a young man, caught stealing a bite, starting to LAUGH: "
                "the grin opens into a laughing mouth, open about one third as tall as it is wide, the upper teeth along "
                "the top, the dark inside below, both corners pulled wide up, the cheeks pushed up."))
JOBS.append(job("him71b-wide", "him71b", MOUTH_CHEEKS, "He is a young man, caught stealing a bite, bursting into an open "
                "LAUGH: the mouth wide open, about half as tall as it is wide, the upper teeth along the top, the dark "
                "inside and a bit of tongue, both corners pulled wide up, the cheeks pushed up high."))
for face, who in (("him72a", "He is a young man"), ("mum72a", "She is a mother of about 40 to 45"),
                  ("him72b", "He is a young man"), ("mum72b", "She is a mother of about 40 to 45")):
    JOBS.append(job(f"{face}-half", face, MOUTH_CHEEKS, f"{who} laughing together with family. " + LAUGH_HALF))
    JOBS.append(job(f"{face}-smile", face, MOUTH_CHEEKS, f"{who} laughing together with family. " + LAUGH_SMILE))
TWO = ("A young man and his mother laughing together, her head resting on his shoulder. ONLY their two mouths change; "
       "their eyes, brows, heads and hair stay EXACTLY as they are. ")
JOBS.append(job("two73a-half", "two73a", "", TWO + "Both laughing mouths HALF as open as now: each opening about half as "
                "tall, the upper teeth along the top, the corners still wide up, the cheeks still high."))
JOBS.append(job("two73a-smile", "two73a", "", TWO + "Both between two laughs: each mouth CLOSED in a big smile, the lips "
                "together in one curved dark line, both corners up high, cheeks high."))
LIDS = {"half": "His eyelids HALF closed mid-blink: the upper lids lowered to cover the top half of each iris, the same lash "
                "line shape, the lower lids where they are, the eyes looking the same way.",
        "closed": "His eyes CLOSED mid-blink: each upper lid down to meet the lower lid in one gently curved lash line "
                  "(a relaxed closed eye, NOT a squeeze, NOT a laughing crescent), the lashes the same ink colour."}
for face in ("him64a", "him64b", "him64c"):
    for st, txt in LIDS.items():
        JOBS.append(job(f"{face}-{st}", face, EYES_ONLY, "He is a young man smiling, listening to his mother's voice. " + txt,
                        end=" Eyes dry, no tears. No text, no labels."))
(HERE / "jobs.json").write_text(json.dumps({"defaults": {"aspect": "1:1"}, "jobs": JOBS}, indent=1))
print(len(JOBS), "jobs")
