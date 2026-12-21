"""Events in a sound file: start, length to -30 dB, level, spectral centre, and what the AST tagger hears. scan.py files..."""
import sys, subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor as F, ASTForAudioClassification as M
n = "MIT/ast-finetuned-audioset-10-10-0.4593"; f = F.from_pretrained(n); m = M.from_pretrained(n).eval()
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32); h = 160; e = 20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-7); print("==", p.split("/")[-1], "%.2f s peak %.1f floor %.0f" % (len(x)/16000, 20*np.log10(abs(x).max()+1e-9), np.percentile(e, 5))); i = 0; k = 0
    while i < len(e) and k < 9:
        if e[i] > max(e.max()-26, np.percentile(e, 5)+10) and e[i] >= e[i:i+4].max()-3:
            j = i
            while j < len(e) and e[j:j+12].max() > e.max()-30: j += 1
            s = x[i*h:j*h]; S = np.abs(np.fft.rfft(s))**2; q = np.fft.rfftfreq(len(s), 1/16000); y = x[max(0,i*h-1600):j*h+1600]
            with torch.no_grad(): z = torch.sigmoid(m(**f(y/abs(y).max()*.5, sampling_rate=16000, return_tensors="pt")).logits)[0]
            t = z.topk(4); print("  %.2f to %.2f  %.0f dB  centre %.0f Hz " % (i/100, j/100, e[i:j].max(), (S*q).sum()/S.sum()), ", ".join(f"{m.config.id2label[int(a)]} {b:.2f}" for a, b in zip(t.indices, t.values))); k += 1; i = j+3
        else: i += 1
