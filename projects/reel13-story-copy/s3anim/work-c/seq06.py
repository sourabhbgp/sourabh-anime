"""Shot 06 timeline -> s3anim/shots/06. Times on the current timing-s3.json; every entry carries a "beat" label
(word or action) so the lead can re-time after the pauses are shortened."""
import json
import sys
sys.path.insert(0, "projects/reel13-story-copy/s3anim/work-c")
from c import compose, write_seq, alpha_of, FR, WC, SH  # noqa: E402
from PIL import Image
import numpy as np

pp = f"{WC}/p06"
FPS = 30
BG = Image.open(f"{pp}/BG-low.png").convert("RGB")
ARM = {"low": BG, "mid1": compose(BG, [f"{pp}/mid1c.png"]), "mid2": compose(BG, [f"{pp}/mid2.png"]),
       "touch": compose(BG, [f"{pp}/touch.png"]), "cheek": Image.open(FR("06a")).convert("RGB"),
       "thumb": compose(FR("06a"), [f"{pp}/thumbNa.png"])}
# (time, layer, state, beat)
EV = [(31.667, "arm", "low", "start: her hand low by her waist"),
      (31.667, "mouth", "closed", ""), (31.667, "eye", "open", ""),
      (31.933, "arm", "mid1", "hand rises (bangle clink 32.15)"),
      (32.233, "arm", "mid2", "hand near his jaw, searching"),
      (32.567, "arm", "touch", "fingertips touch his ear and jaw"),
      (32.967, "arm", "cheek", "palm settles on his cheek (06a hold)"),
      # "Thank you, beta." (voice 34.00-34.95 on the current stem; shapes lead 1-2 frames)
      (33.933, "mouth", "slight", "Th-"), (34.033, "mouth", "aa", "-a(nk)"), (34.200, "mouth", "slight", "-nk"),
      (34.267, "mouth", "o", "you"), (34.400, "mouth", "ee", "be-"), (34.533, "mouth", "slight", "-t-"),
      (34.600, "mouth", "aa", "-ta"), (34.733, "mouth", "slight", "tail"),
      (34.833, "mouth", "closed", "warm closed smile, held"),
      (35.400, "arm", "thumb", "thumb strokes his cheek"), (35.667, "arm", "cheek", "thumb back"),
      (35.600, "eye", "half", "his eyes close into her hand"), (35.833, "eye", "closed", "closed to the cut")]
END = 37.37
EV.sort(key=lambda e: e[0])
state, entries = {}, []
for t, layer, s, beat in EV:
    state[layer] = s
    key = (state.get("arm"), state.get("mouth"), state.get("eye"))
    if entries and abs(entries[-1][0] - t) < 1e-6:
        entries[-1] = (t, key, "; ".join(b for b in (entries[-1][2], beat) if b))
    else:
        entries.append((t, key, beat))
out, cache = [], {}
for t, (arm, mouth, eye), beat in entries:
    name = f"06-{arm}-{mouth}-{eye}"
    if name not in cache:
        L = [f"{pp}/closed.png"] + ([f"{pp}/m-{mouth}.png"] if mouth != "closed" else [])
        L += [f"{pp}/b{eye}.png"] if eye != "open" else []
        cache[name] = compose(ARM[arm], L)
    out.append((name, cache[name], t))
allowed = np.zeros(alpha_of(f"{pp}/closed.png").shape, bool)
for n in ["low", "mid1c", "mid2", "touch", "thumbNa", "closed", "m-slight", "m-aa", "m-ee", "m-o", "bhalf", "bclosed"]:
    allowed |= alpha_of(f"{pp}/{n}.png")
write_seq("06", out, FR("06a"), allowed)
seq = json.load(open(f"{SH}/06/seq.json"))
for e, (t, k, beat) in zip(seq, entries):
    e["beat"] = beat
json.dump(seq, open(f"{SH}/06/seq.json", "w"), indent=1)
ts = [e["from"] for e in seq] + [END]
print("min hold frames", min(round((b - a) * FPS) for a, b in zip(ts, ts[1:])))
for e in seq:
    print(e["from"], e["img"], e["beat"])
