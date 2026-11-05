"""AST sliding windows (2.5 s, hop 1.25 s) over baby recordings: babble / child speech / cry / adult speech / laughter.
Prints windows ranked by (babble + child) - cry - adult. Usage: baby_ast.py f.wav ..."""
import sys, numpy as np, torch, subprocess, io, soundfile as sf
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"; fe = ASTFeatureExtractor.from_pretrained(M); md = ASTForAudioClassification.from_pretrained(M).eval(); L = md.config.label2id
K = dict(bab="Babbling", chi="Child speech, kid speaking", cry="Baby cry, infant cry", wom="Female speech, woman speaking", man="Male speech, man speaking", lau="Baby laughter", sp="Speech")
rows = []
for p in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "wav", "-"], capture_output=True).stdout
    x, _ = sf.read(io.BytesIO(raw)); W, H = int(2.5 * 16000), int(1.25 * 16000)
    for i in range(0, max(1, len(x) - W), H):
        y = x[i:i + W]; r = np.sqrt((y ** 2).mean())
        if r < 1e-3: continue
        with torch.no_grad(): q = torch.sigmoid(md(**fe(y / r * .05, sampling_rate=16000, return_tensors="pt")).logits[0]).numpy()
        d = {k: float(q[L[v]]) for k, v in K.items()}; s = d["bab"] + d["chi"] - 2 * d["cry"] - d["wom"] - d["man"]
        rows.append((s, p.split("/")[-1], i / 16000, d, 20 * np.log10(r)))
rows.sort(key=lambda z: -z[0])
for s, f, t, d, lv in rows[:30]: print(f"{s:5.2f} {f:28s} {t:6.1f}s {lv:5.1f}dB " + " ".join(f"{k}={v:.2f}" for k, v in d.items()))
