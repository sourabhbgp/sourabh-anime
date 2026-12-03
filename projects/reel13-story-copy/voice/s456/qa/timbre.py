"""Voice colour (MFCC 1-12 mean of voiced frames, from measures.jsonl): distance of each S4 take to the approved
earlier takes of the same character (bully-t2; boy3-single-f, boy4-single-e). Different words raise the distance, so
read it against boy3-f vs boy4-e (same voice, different words). Run from voice/s456/qa."""
import json, numpy as np
R = {json.loads(l)["file"][:-4]: json.loads(l) for l in open("measures.jsonl") if json.loads(l)["dir"] != "full"}
d = lambda a, b: round(float(np.linalg.norm(np.array(R[a]["mfcc"]) - np.array(R[b]["mfcc"]))))
for b in "abcde": print(f"s4bully-{b} vs bully-t2", d(f"s4bully-{b}", "bully-t2"))
for b in "abcde": print(f"s4boy-{b} vs boy3-single-f", d(f"s4boy-{b}", "boy3-single-f"), "vs boy4-single-e", d(f"s4boy-{b}", "boy4-single-e"))
print("yardstick boy3-single-f vs boy4-single-e", d("boy3-single-f", "boy4-single-e"), "| son vs boy3-single-f", d("son", "boy3-single-f"))
