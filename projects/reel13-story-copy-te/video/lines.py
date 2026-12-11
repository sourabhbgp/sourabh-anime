"""Lines for the mouth charts: which shot, which reel frames may be re-charted (end exclusive), phrases from beats.json
with the words spelled as they sound. Word starts in beats.json are a soft prior for the aligner."""
import json
import te
LEAD = 0.025                      # s: picture ahead of sound (0 to 1 frame)
REG = {"01": ("s1-02", (79, 166)), "02": ("s1-03", (236, 305)), "03": ("s1-03", (305, 354)), "04": ("s1-04", (354, 466)),
       "05": ("s2-02", (935, 1018)), "06": ("s2-03", (1034, 1088)), "07": ("s3-02", (1806, 1869)),
       "08": ("s3-03", (1869, 2057)), "09": ("s3-04", (2074, 2182)), "10": ("s3-05", (2201, 2236)),
       "11": ("s3-06", (2249, 2290)), "12": ("s4-41", (2431, 2571)), "13": ("s4-44", (2961, 3076)),
       "14": ("s4-61", (3403, 3465)), "15": ("s4-61", (3489, 3536)), "16": ("s4-61", (3574, 3708))}
SPELL = {"thank": "thaank", "you": "yuu", "box": "baaks", "tiffin": "tifin", "thank you": "thaank yuu"}
_b = json.load(open(te.TE / "audio/beats.json"))
LINES = []
for l in _b["lines"]:
    shot, reg = REG[l["id"]]
    ph = []
    for k, (a, b) in enumerate(l["phrases"]):
        ws = []
        for w in l["words"]:
            mid = (w["start"] + w["end"]) / 2
            own = min(range(len(l["phrases"])), key=lambda i: max(l["phrases"][i][0] - mid, mid - l["phrases"][i][1], 0))
            if own == k:
                r = SPELL.get(w["roman"].lower().strip(".,!?"), w["roman"])
                for j, part in enumerate(r.split()):
                    ws.append((part, w["start"] - a if j == 0 else None))
        ph.append((a, b, ws))
    LINES.append(dict(id=l["id"], shot=shot, region=reg, ph=ph, roman=l["roman"]))
