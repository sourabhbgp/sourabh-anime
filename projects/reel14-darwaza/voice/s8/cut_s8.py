"""Scene 8 voice cut (part 1): cut both lines from voice/dialogue-full.wav (version A picks, s08-a) with handles,
age Mummy's with the approved old-Mummy post chain (OLD-MUMMY-RECIPE.md, age_voice.py defaults, as scene 7),
and print the phrase timings make_s8.py lays out. No ElevenLabs calls here.
"Pagal Dadi!" (2026-12-08, Sourabh's yes): Tinku (LANEBOY), take s08-tinku-a variant v3 (beats/s08-tinku-a/08-boy-v3.wav,
nervous half laugh then the line, fast; Whisper "hun hun paagal daadee"), in place of the Riya stand-in."""
import json, subprocess, sys
sys.path.insert(0, ".")
from s8lib import *
TINKU = dict(file=ROOT + "beats/s08-tinku-a/08-boy-v3.wav", take="s08-tinku-a v3", speaker="LANEBOY (Tinku)",
             text="[nervous laugh] Pagal Dadi!")
src = {x["id"]: x for x in json.load(open(ROOT + "dialogue-full.json"))["beats"]}
out = {}
for bid, age in (("08-mummy-suno", True), ("08-boy-pagal-dadi", False)):
    if bid == "08-boy-pagal-dadi":
        b = dict(TINKU, start=0.0); x = load(TINKU["file"]); b["duration"] = len(x) / SR
    else:
        b = src[bid]
        x = load(ROOT + "dialogue-full.wav", b["start"], b["duration"])
    on, off = bounds(x); pre, post = 0.10, 0.22
    a, z = max(0, on - pre), min(len(x) / SR, off + post)
    plain = fade(x[int(a * SR):int(z * SR)], 0.01, 0.08)
    if age:
        save(bid + "-plain.wav", plain)
        subprocess.run([VENV_PY, "../scripts/age_voice.py", bid + "-plain.wav", bid + ".wav"], check=True)
    else:
        save(bid + ".wav", plain)
    Y = load(bid + ".wav"); on2, off2 = bounds(Y)
    out[bid] = dict(file=bid + ".wav", text=b["text"], take=b["take"], speaker=b["speaker"],
                    src=("voice/" + b["file"][3:]) if "file" in b else "voice/dialogue-full.wav", src_from=round(b["start"] + a, 3), src_to=round(b["start"] + z, 3),
                    handle_pre=round(on2, 3), length=round(len(Y) / SR, 3), speech=round(off2 - on2, 3),
                    measure=measure(Y[int(on2 * SR):int(off2 * SR)]))
    if age:
        out[bid]["measure_plain"] = measure(plain[int((on - a) * SR):int((off - a) * SR)])
json.dump(out, open("s8-cut.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
