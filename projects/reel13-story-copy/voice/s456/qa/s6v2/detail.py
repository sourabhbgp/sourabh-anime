"""Scene 6 v2 QA detail (QA worker). (1) 10 ms frame classes (V voiced, w whisper, c creak, f fricative, . quiet, ' '
silent) with level, over the spots the word checks flagged: s6l1-v2a end ("lagta..."), s6l2-v2a (the "you... Mummy"
pause). (2) Voiced level (median dB of voiced active frames) per take. (3) Pitch of the first 0.4 s of voice ("Thank").
(4) Voice colour (MFCC) distances inside sets and to his approved calm takes. Run from voice/s456 with .venv-parler."""
import json, itertools, numpy as np, librosa
def frames(p):
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop)) ** 2; fr = librosa.fft_frequencies(sr=sr, n_fft=1024)
    n = min(S.shape[1], len(vf)); S, vf, f0 = S[:, :n], vf[:n], f0[:n]
    db = 10 * np.log10(S.sum(0) + 1e-12); act = db > db.max() - 35
    low = S[fr < 400].sum(0) / (S[fr < 4000].sum(0) + 1e-12); cen = (fr[:, None] * S).sum(0) / (S.sum(0) + 1e-12)
    cls = np.full(n, " ", dtype="<U1"); un = act & ~vf
    cls[act & vf] = "V"; cls[un] = "."; cls[un & (low < .15) & (cen < 3500)] = "w"; cls[un & (low >= .4)] = "c"; cls[un & (cen >= 3500)] = "f"
    return f0, vf, db, act, cls
for name, a, b in [("s6l1-v2a", 1.1, 1.95), ("s6l2-v2a", 0.3, 1.95)]:
    f0, vf, db, act, cls = frames(f"s6v2/takes/{name}.mp3"); i, j = int(a * 100), int(b * 100)
    print(name, f"{a:.2f}-{b:.2f}s, one char per 10 ms:"); print("  ", "".join(cls[i:j]))
    print("   level dB vs peak per 50 ms:", [round(float(db[k:k + 5].mean() - db.max())) for k in range(i, min(j, len(db)), 5)])
    print("   pitch per 50 ms:", [round(float(np.nanmedian(f0[k:k + 5]))) if np.any(vf[k:k + 5]) else "-" for k in range(i, min(j, len(db)), 5)])
R = {json.loads(l)["file"][:-4]: json.loads(l) for l in open("qa/s6v2/measures.jsonl")}
R.update({json.loads(l)["file"][:-4]: json.loads(l) for l in open("qa/measures.jsonl") if json.loads(l)["file"][:-4] in ("boy3-single-f", "boy4-single-e", "s6l1-a", "s6l2-a", "s6l3-c")})
VL, TH = {}, {}
for n in [k for k in R if k.startswith("s6l") and "v2" in k]:
    f0, vf, db, act, _ = frames(f"s6v2/takes/{n}.mp3"); VL[n] = float(np.median(db[vf & act]))
    gi = np.where(vf & act & ~np.isnan(f0))[0]; TH[n] = round(float(np.median(f0[gi[gi < gi[0] + 40]])))
print("voiced level dB:", {k: round(v, 1) for k, v in sorted(VL.items())})
print("first 0.4 s of voice Hz:", dict(sorted(TH.items())))
d = lambda a, b: round(float(np.linalg.norm(np.array(R[a]["mfcc"]) - np.array(R[b]["mfcc"]))))
for x in ("v2a", "v2b", "v2c", "v2d"):
    t = [f"s6l1-{x}", f"s6l2-{x}", f"s6l3-{x}"]
    print(x, "colour l1-l2/l2-l3/l1-l3", d(t[0], t[1]), d(t[1], t[2]), d(t[0], t[2]),
          "| to boy3-single-f", [d(q, "boy3-single-f") for q in t], "to s4boy-e", [d(q, "s4boy-e") for q in t], "to round-1 set", [d(q, r) for q, r in zip(t, ("s6l1-a", "s6l2-a", "s6l3-c"))])
print("yardstick boy3-single-f vs boy4-single-e", d("boy3-single-f", "boy4-single-e"), "| boy3-single-f vs s4boy-e", d("boy3-single-f", "s4boy-e"))
