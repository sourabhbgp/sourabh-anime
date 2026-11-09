"""For each source wav: energy events (10 ms frames within REL dB of the file's loudest, merged across gaps < GAP s) and the
AST AudioSet top 3 per event window. Usage: events.py [rel=-25] [gap=0.15] file.wav ..."""
import sys, numpy as np, soundfile as sf, torch
from scipy.signal import resample_poly
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"; fe = ASTFeatureExtractor.from_pretrained(M); model = ASTForAudioClassification.from_pretrained(M).eval()
REL, GAP = -25.0, 0.15; files = []
for a in sys.argv[1:]:
    if a.startswith("rel="): REL = float(a[4:])
    elif a.startswith("gap="): GAP = float(a[4:])
    else: files.append(a)
def ast(x, sr):
    y = resample_poly(x, 16000, sr); y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * 0.05
    if len(y) < 16000: y = np.pad(y, (0, 16000 - len(y)))
    with torch.no_grad(): p = torch.sigmoid(model(**fe(y, sampling_rate=16000, return_tensors="pt")).logits[0]).numpy()
    return ", ".join(f"{model.config.id2label[i]} {p[i]:.2f}" for i in np.argsort(p)[::-1][:3])
for f in files:
    x, sr = sf.read(f, always_2d=True); x = x.mean(1); w = sr // 100; nb = len(x) // w
    e = 20 * np.log10(np.sqrt((x[:nb * w].reshape(nb, w) ** 2).mean(1)) + 1e-12); on = e > e.max() + REL
    ev = []; i = 0
    while i < nb:
        if on[i]:
            j = i
            while j < nb and on[j]: j += 1
            if ev and i * .01 - ev[-1][1] < GAP: ev[-1][1] = j * .01
            else: ev.append([i * .01, j * .01])
            i = j
        else: i += 1
    print(f"== {f.split('/')[-1]} {len(x)/sr:.1f}s peak {e.max():.1f} dB, whole: {ast(x, sr)}")
    for a, b in ev[:14]:
        pk = e[int(a * 100):int(b * 100)].max()
        print(f"   {a:6.2f}-{b:6.2f} pk {pk:5.1f}  {ast(x[int(a*sr):int(b*sr)+int(0.05*sr)], sr)}")
