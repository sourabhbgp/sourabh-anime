"""Scene 6 set check + calibration. (1) AST 'Crying, sobbing' / 'Whimper' / 'Sigh' on the reference's real crying lines
(ref/s6.wav), to see if the classifier can hear crying speech at all. (2) Voiced level (median dB of voiced active
frames) per take, which ignores breaths and pauses. (3) Every combination of the line takes that pass alone: pitch
range (st), voiced-level range (dB), worst MFCC distance between the three (same-request sets as the yardstick).
Run from voice/ with .venv-parler."""
import json, itertools, numpy as np, librosa, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"; fe, model = ASTFeatureExtractor.from_pretrained(M), ASTForAudioClassification.from_pretrained(M).eval()
lab = model.config.label2id
def ast(y):
    out = {"crying": 0, "whimper": 0, "sigh": 0}
    for s in range(0, max(len(y) - 8000, 1), 8000):
        seg = y[s:s + 16000]
        if np.sqrt(np.mean(seg ** 2)) < 0.003: continue
        with torch.no_grad(): pr = torch.sigmoid(model(**fe(seg, sampling_rate=16000, return_tensors="pt")).logits[0])
        for k, l in (("crying", "Crying, sobbing"), ("whimper", "Whimper"), ("sigh", "Sigh")): out[k] = max(out[k], round(float(pr[lab[l]]), 2))
    return out
for lab_, a, b in [("REF cry L1", 1.42, 3.32), ("REF cry L2", 4.44, 5.56), ("REF cry L3", 7.18, 11.14), ("REF whole S6 stem", 0, 13)]:
    y, _ = librosa.load("s456/ref/s6.wav", sr=16000, offset=a, duration=b - a); print(lab_.ljust(18), ast(y))
R = {json.loads(l)["file"][:-4]: json.loads(l) for l in open("s456/qa/measures.jsonl") if json.loads(l)["dir"] == "takes"}
def vlevel(n):
    y, sr = librosa.load(f"s456/takes/{n}.mp3", sr=16000)
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=160)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=160)[0] + 1e-9); act = db > db.max() - 35
    return float(np.median(db[vf & act]))
VL = {n: vlevel(n) for n in R if n.startswith("s6")}
print("voiced level dB:", {k: round(v, 1) for k, v in sorted(VL.items())})
def dist(a, b): return float(np.linalg.norm(np.array(R[a]["mfcc"]) - np.array(R[b]["mfcc"])))
print("same-request distances l1-l2 / l2-l3 / l1-l3:", {x: (round(dist(f"s6l1-{x}", f"s6l2-{x}")), round(dist(f"s6l2-{x}", f"s6l3-{x}")), round(dist(f"s6l1-{x}", f"s6l3-{x}"))) for x in "abcde"})
P1, P2, P3 = ["a", "b"], ["a"], ["a", "c"]
for x, y_, z in itertools.product(P1, P2, P3):
    t = [f"s6l1-{x}", f"s6l2-{y_}", f"s6l3-{z}"]; f = [R[n]["f0"] for n in t]; v = [VL[n] for n in t]
    print(t, "f0", f, f"range {12*np.log2(max(f)/min(f)):.1f} st", "voiced level", [round(q, 1) for q in v], f"range {max(v)-min(v):.1f} dB",
          "LUFS", [R[n]["lufs"] for n in t], "worst MFCC dist", round(max(dist(t[0], t[1]), dist(t[1], t[2]), dist(t[0], t[2]))))
