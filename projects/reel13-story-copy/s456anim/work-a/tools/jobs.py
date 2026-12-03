"""Agent A (shot 61) Codex jobs. python jobs.py wave1|wave2 -> ../jobs-<wave>.json"""
import json, sys
P = "projects/reel13-story-copy/s456anim/work-a/"
FACE = ("IN-PLACE EDIT of image 1, a close crop of a boy's face from our anime film. Return the SAME picture: same "
        "framing, same head position, size and tilt, same hair (every strand), face shape, ears, nose, skin colour, line "
        "art, light and style; the hand and food at the bottom left stay. Everything else stays pixel-identical. Do not "
        "crop, zoom, shift or restyle anything. No text. Change ONLY this: ")
NORED = (" No red or pink anywhere on his face: no blush, no red cheeks, no red nose, no red eye rims. Matte skin.")
KEEPWET = " His eyes, eyelids, eyebrows and the wet shine in his eyes do not change." + NORED
MOUTH = (" Small child mouth, the same size as now, sad: the mouth corners turned slightly DOWN, never a smile. No teeth, "
         "no tongue. One clean lip line, no second line." + KEEPWET)
J = []
def job(i, prompt, refs, out, aspect="1:1"):
    J.append({"id": "61-" + i, "prompt": prompt, "refs": [P + r for r in refs], "out": P + "out/" + out, "aspect": aspect})
w = sys.argv[1]
if w == "wave1":
    b = "in/f-b.png"
    for n, d in [("closed", "his lips are CLOSED, softly together, a short single lip line with both corners turned "
                  "slightly down (sad, holding back tears)."),
                 ("slight", "his mouth is SLIGHTLY open while talking quietly: a small dark gap between the lips."),
                 ("aa", "his mouth is OPEN as saying 'aa' quietly: the lower lip dropped, dark inside, small (not wide), "
                  "the corners pulled down."),
                 ("ee", "his mouth is NARROW as saying 'ee': a thin short dark gap, the jaw almost closed, corners down."),
                 ("o", "his mouth is a SMALL round 'o' as saying 'you', lips softly rounded, dark inside, small."),
                 ("press", "he holds back a cry: his lips are pressed tightly together, the mouth line a little shorter, "
                  "both corners pulled DOWN, the chin pushed up slightly with a small soft crease under the lower lip."),
                 ("press2", "his lips tremble while he holds back a cry: lips pressed together, the lower lip pushed up "
                  "a little and wavy, both corners pulled DOWN harder than now."),
                 ("chew1", "he is chewing with his mouth CLOSED: the lips together, the mouth line a little lower and "
                  "pushed slightly to the picture-right side, the cheek on that side a little fuller."),
                 ("chew2", "he is chewing with his mouth CLOSED: the lips together, pressed, the mouth line a little "
                  "shorter and higher than now.")]:
        job("m-" + n, FACE + d + MOUTH, [b], f"m-{n}.png")
    job("e-a-half", FACE + "his eyes are HALF closed in a slow blink (upper eyelids down to the middle of the irises), "
        "still looking down. The left iris (picture left) stays golden yellow, the other dark brown. Eyebrows and mouth "
        "do not change. Eyes dry: no tears, no wet shine." + NORED, ["in/f-a.png"], "e-a-half.png")
    job("e-a-closed", FACE + "his eyes are CLOSED in a blink (soft curved closed lids with lashes). Eyebrows and mouth "
        "do not change. Eyes dry: no tears, no wet shine." + NORED, ["in/f-a.png"], "e-a-closed.png")
    job("e-b-half", FACE + "he starts to squeeze his eyes shut against tears: the upper eyelids come down to the "
        "middle of the irises, the lower lids pushed up a little, wet lashes, the welled tears still along the lower "
        "lids. The left iris (picture left) stays golden yellow, the other dark brown. The inner ends of the eyebrows "
        "pulled up and together a little more. Mouth does not change." + NORED, ["in/f-b.png"], "e-b-half.png")
    job("e-d-closed", FACE + "his eyes are gently CLOSED (soft curved closed lids with wet lashes, a thin wet line "
        "along each closed lid). The eyebrows stay exactly as now (inner ends up, sad). The tear line running down his "
        "cheek stays exactly as it is. Mouth does not change." + NORED, ["in/f-d.png"], "e-d-closed.png")
    job("e-d-half", FACE + "his eyes are HALF closed in a slow wet blink (upper eyelids down to the middle of the "
        "irises, wet lashes, the welled tears still along the lower lids). The left iris (picture left) stays golden "
        "yellow, the other dark brown. The eyebrows stay exactly as now. The tear line running down his cheek stays "
        "exactly as it is. Mouth does not change." + NORED, ["in/f-d.png"], "e-d-half.png")
    job("h-end", "IN-PLACE EDIT of image 1, a crop from our anime film (a crying boy at his school desk). Return the SAME "
        "picture: same framing, size, line art, colours, light and style; his face, mouth, eyes, tear, shirt, collar "
        "and the background stay pixel-identical. No text. Change ONLY this: his RIGHT hand (at the picture left, "
        "holding the folded paratha piece with the yellow potato filling) is lifted slowly a little higher toward his "
        "mouth: the hand and the piece are about 4 percent of the picture height HIGHER than now and a little closer to "
        "his chin, the piece's top edge still BELOW his lips (the mouth stays fully visible). The same hand grip "
        "(thumb and fingers pinching the piece, child hand, five fingers), the same piece (same size, shape and "
        "filling). The forearm rises with it from the same elbow at the bottom left, same sleeve.", ["in/h-d.png"],
        "h-end.png")
if w == "wave2":
    for k, frac in (("h-mid1", "one third of the way"), ("h-mid2", "two thirds of the way")):
        job(k, "IN-PLACE EDIT of image 1, a crop from our anime film (a crying boy at his school desk). Return the "
            "SAME picture: same framing, size, line art, colours, light and style; his face, mouth, eyes, tear, shirt, "
            "collar and the background stay pixel-identical. No text. Change ONLY this: his right hand (picture left) "
            f"holding the folded paratha piece is {frac} from its position in image 1 to its position in image 2 "
            "(lifting slowly toward his mouth). Same grip, child hand, five fingers, same piece (same size and "
            "filling), the forearm from the same elbow.", ["in/h-d.png", "out/h-end.png"], f"{k}.png")
json.dump({"jobs": J}, open(P.split("work-a/")[0] + f"work-a/jobs-{w}.json", "w"), indent=1)
print(len(J), "jobs")
