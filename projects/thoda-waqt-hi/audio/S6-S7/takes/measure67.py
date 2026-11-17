"""Measure every Scene 6+7 take: speech runs (>= 0.25 s quiet splits), Whisper text similarity to the expected line
(no Devanagari printed), median pitch, pitch spread, run length; AST labels for the laugh takes per 0.5 s window.
Run: ../../../../../.venv-voice/bin/python measure67.py  -> takes.json"""
import sys, subprocess, difflib, json, numpy as np, mlx_whisper, torch
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "S1" / "girl-cast"))
from measure import f0_track
from transformers import ASTFeatureExtractor, ASTForAudioClassification
SR = 16000
EXP = {"call": "मम्मी कहाँ हो", "haath": "यहाँ हूँ पहले हाथ धो ले", "dho": "धो लिए", "chal": "चल हट"}
AM = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe, model = ASTFeatureExtractor.from_pretrained(AM), ASTForAudioClassification.from_pretrained(AM).eval()


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le",
                                         "-"], capture_output=True).stdout, np.float32).copy()


def runs(x, gap=0.25):
    f = 160
    e = 20 * np.log10(np.sqrt(np.mean(x[:len(x) // f * f].reshape(-1, f) ** 2, 1)) + 1e-9)
    act = e > e.max() - 38
    segs, cur, q, end = [], None, 0, 0
    for i, a in enumerate(act):
        if a:
            if cur is None:
                cur = i
            q = 0; end = i
        elif cur is not None:
            q += 1
            if q >= gap * 100:
                segs.append((cur * 0.01, (end + 1) * 0.01)); cur = None; q = 0
    if cur is not None:
        segs.append((cur * 0.01, (end + 1) * 0.01))
    return segs


def ast(x, k=3):
    with torch.no_grad():
        pr = torch.sigmoid(model(**fe(x, sampling_rate=SR, return_tensors="pt")).logits[0])
    i = pr.argsort(descending=True)[:k]
    return [(model.config.id2label[int(j)], round(float(pr[j]), 2)) for j in i]


clean = lambda s: s.replace("।", "").replace(",", "").replace("?", "").replace("!", "").replace(".", "").strip()
res = {}
for p in sorted(HERE.glob("*.mp3")):
    key = p.stem.split("-")[0]
    x = load(p)
    segs = runs(x)
    info = {"len": round(len(x) / SR, 2), "runs": [[round(a, 2), round(b, 2)] for a, b in segs]}
    if key in EXP:
        # the line = every run before the guard (the guard is the last run)
        a, b = segs[0][0], (segs[-2][1] if len(segs) > 1 else segs[0][1])
        y = x[max(0, int((a - 0.05) * SR)):int((b + 0.1) * SR)]
        r = mlx_whisper.transcribe(y, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                                   word_timestamps=True)
        t = clean(r["text"])
        sim = difflib.SequenceMatcher(None, t, EXP[key]).ratio()
        f0 = f0_track(y)
        sp = 12 * np.log2(np.percentile(f0, 90) / np.percentile(f0, 10)) if len(f0) > 3 else 0
        info.update(line=[round(a, 2), round(b, 2)], sim=round(sim, 2), exact=t == EXP[key],
                    f0=round(float(np.median(f0)), 0) if len(f0) else 0, spread_st=round(float(sp), 1),
                    words=[[round(w["start"] + a - 0.05, 2), round(w["end"] + a - 0.05, 2)]
                           for s in r["segments"] for w in s.get("words", [])])
        print(f"{p.name:16s} line {a:5.2f}-{b:5.2f} ({b - a:4.2f}s) sim {sim:.2f} exact {t == EXP[key]} "
              f"f0 {info['f0']:4.0f} spread {sp:4.1f}st words {info['words']}")
    else:
        win = []
        for s in np.arange(0, len(x) / SR, 0.5):
            seg = x[int(s * SR):int((s + 0.5) * SR)]
            if np.sqrt(np.mean(seg ** 2)) > 0.004:
                win.append([round(float(s), 1), ast(seg)])
        f0 = f0_track(x)
        info.update(ast=win, f0=round(float(np.median(f0)), 0) if len(f0) else 0)
        print(f"{p.name:16s} len {info['len']} runs {info['runs']} f0 {info['f0']}")
        for s, l in win:
            print(f"     {s:4.1f}s " + ", ".join(f"{n} {v}" for n, v in l))
    res[p.name] = info
(HERE / "takes.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
