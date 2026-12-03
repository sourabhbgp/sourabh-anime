#!/usr/bin/env python3
"""Fix round 1, Part BOY: Codex face-crop edits for S3-04 (tears that read at phone size, a forced smile) and S3-05
(bigger 'you' and 'ee' mouths). python jobs.py wave1|wave2 -> jobs-<wave>.json"""
import json, sys
P = "projects/reel13-story-copy/s3anim/work-b/"; F = P + "fix1/"
FACE = ("IN-PLACE EDIT of image 1, a close crop of a face from our anime film. Return the SAME picture: same framing, "
        "same head position, size and tilt, same hair (every strand), face shape, ears, nose, skin colour, line art, "
        "light and style. Everything else stays pixel-identical. Do not crop, zoom, shift or restyle anything. No text. "
        "Change ONLY this: ")
NORED = (" NO red or pink anywhere: not on the eyelids, not under the eyes, not on the cheeks or nose; the skin colour "
         "stays exactly as it is. The eye on the LEFT of the picture keeps its GOLD iris, the eye on the right keeps its "
         "BROWN iris.")
KEEPEYES = " His eyes, eyelids, tears and eyebrows do not change. His hair, nose and face outline do not change."
J = []
def job(i, prompt, ref, out):
    J.append({"id": i, "prompt": FACE + prompt, "refs": [ref], "out": F + out, "aspect": "1:1"})

a, c5 = P + "in/c04a-wet.png", P + "in/c05.png"
w = sys.argv[1]
if w == "wave1":
    job("w2-open", "make his welled-up tears MUCH more visible (he is about to cry but holds it in): along BOTH lower "
        "eyelids a thick, bright, clear band of pooled water that catches the light (a glossy light blue-white water "
        "line the full length of each lower lid, clearly brighter than the eye white), a second big round white catch "
        "light on the pooled water in each eye, the bottom of each iris slightly blurred under the water, the lower "
        "lashes clumped and wet. The tears stay on the lids: nothing falls, no streaks on the cheeks." + NORED +
        " His eyebrows, mouth, hair, nose and face outline do not change.", a, "w2-open.png")
    job("fs-closed", "his mouth becomes a SMALL FORCED smile: lips pressed together, the mouth line a little shorter than "
        "now, only the two corners pushed up a little, a tense brave smile he puts on for his mother while holding back "
        "tears (not a happy grin, no teeth, not wide). The chin stays as it is." + KEEPEYES, a, "fs-closed.png")
    job("a-aa2", "his mouth is OPEN as saying 'aa' while sad: the lower lip dropped clearly lower so the dark opening is "
        "taller than a thin slit (a small child's mouth, rounded, dark inside, about one and a half times taller than a "
        "narrow slit), the corners turned slightly down. No teeth, no tongue." + KEEPEYES, a, "a-aa2.png")
    K5 = (" No teeth showing, no tongue. Eyes and eyebrows do not change. His eyes stay dry: no tears, no shine on the "
          "cheeks. His hair, nose and face outline do not change.")
    job("05-o2", "his mouth is a ROUND 'oo' as saying 'you': lips rounded and pushed a little forward, a clear dark round "
        "opening about as tall as it is wide, clearly visible (bigger than a dot, still a small child's mouth), calm."
        + K5, c5, "m05-o2.png")
    job("05-ee2", "his mouth is open as saying 'ee' in 'Mummy': a clear wide dark gap between the lips, about half as tall "
        "as an 'aa', the jaw a little open, calm." + K5, c5, "m05-ee2.png")
else:
    o, s = F + "w2-open.png", F + "fs-closed.png"
    KT = (" Keep the bright pooled tears on the lower lids and the catch lights exactly as they are." + NORED +
          " His eyebrows, mouth, hair, nose and face outline do not change.")
    job("w2-tear", "on the eye on the LEFT of the picture, one small round clear tear drop has gathered at the OUTER end "
        "of the lower eyelid, sitting on the lid edge, swollen and about to fall (it does not fall, no streak on the "
        "cheek). The other eye unchanged." + KT, o, "w2-tear.png")
    job("w2-half", "his eyes are HALF closed (upper eyelids come down to the middle of the irises, slowly closing), the "
        "lashes wet, the bright pooled tears still along both lower lids." + KT, o, "w2-half.png")
    job("w2-closed", "his eyes are gently CLOSED (soft curved closed lids with lashes, wet clumped lashes, a thin bright "
        "wet line along each closed lid). No tears falling." + KT, o, "w2-closed.png")
    KS = (" The smile stays small and forced: both corners only a little up, never wider than now. No teeth, no tongue."
          + KEEPEYES)
    job("fs-mid", "his mouth is half way between pressed flat and this smile: lips pressed together, the corners only "
        "very slightly up (half of what they are now)." + KEEPEYES, s, "fs-mid.png")
    job("fs-slight", "his mouth is SLIGHTLY open while talking, inside this small smile: a small dark gap between the "
        "lips." + KS, s, "fs-slight.png")
    job("fs-aa", "his mouth is OPEN as saying 'aa', inside this small forced smile: the lower lip dropped, a dark "
        "rounded opening, small and child-sized, NOT a wide happy grin." + KS, s, "fs-aa.png")
    job("fs-ee", "his mouth is NARROW-open as saying 'ee' or 'ch', inside this small forced smile: a thin dark gap "
        "between the lips, the jaw almost closed." + KS, s, "fs-ee.png")
json.dump({"jobs": J}, open(__file__.rsplit("/", 1)[0] + f"/jobs-{w}.json", "w"), indent=1)
print(len(J), "jobs")
