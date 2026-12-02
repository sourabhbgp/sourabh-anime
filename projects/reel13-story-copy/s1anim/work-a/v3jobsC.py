import json
R = "projects/reel13-story-copy/"; A = R + "s1anim/work-a/"
KEEP = ("Return the SAME picture: same framing and size, same camera, same line art, colours, light, texture, style "
        "and every object exactly where it is. Everything else stays pixel-identical. Do not crop, zoom, shift, "
        "recolour or restyle anything. No text.")
M = {"aa": "OPEN saying 'aa' quietly: the lower lip and the jaw drop so the open mouth is a soft rounded shape; the mouth "
           "from its left corner at the edge of the face to its right corner spans about ONE SEVENTH of the picture's "
           "width, and it is open about half as tall as it is wide; dark red-brown inside, NO teeth, no tongue; a quiet "
           "sad boy talking softly, not shouting",
     "o": "a ROUND 'o': lips pushed a little forward around a round dark opening about ONE TENTH of the picture's width "
          "across, no teeth",
     "ee": "saying 'ee' quietly: a wide flat narrow opening stretched sideways, the mouth spans about ONE SEVENTH of the "
           "picture's width, open only a thin dark slit, no teeth",
     "slight": "SLIGHTLY open, talking softly: the lips parted with a small dark gap; the mouth spans about ONE EIGHTH "
               "of the picture's width, no teeth"}
jobs = []
for name, how in M.items():
    for k in "ab":
        jobs.append({"id": f"03-mb-{name}{k}", "out": A + f"03/v3/mb-{name}{k}.png", "aspect": "1:1",
                     "refs": [A + "03/v3/face-crop.png"],
                     "prompt": "IN-PLACE EDIT of image 1, a close crop of a boy's face from our anime film (three-quarter "
                     "view, looking down; his mouth is at the edge of his face). " + KEEP + " Change ONLY his mouth: " + how +
                     ". The mouth stays at the same place on the face (its left corner on the edge of the face, just above "
                     "the chin), drawn in the same simple anime line art and skin colour, with ONE clean mouth only: no "
                     "old mouth line or second mouth left over, a smooth clean face edge above it. Eyes, brows, nose, "
                     "cheek, hair, shirt and background do not change."})
json.dump({"jobs": jobs}, open("jobs-v3c.json", "w"), indent=1); print(len(jobs))
