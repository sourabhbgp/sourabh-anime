"""Whisper (hi) on each take, padded 0.4 s each side, turbo and large-v3: expected word stems found in order.
Usage: .venv-voice/bin/python words.py files... (JSON lines; open as a file, Devanagari)."""
import sys, json, subprocess, tempfile
import mlx_whisper
sys.path.insert(0, __file__.rsplit("/", 1)[0])
EXP = {"s4bully": ["चल", "देख", "है", "आज", "का"],
       "s4boy": ["लग", "है", "आज", "मम", "ने", "कुछ", "अलग", "तरह", "से", "बना", "है"],
       "s6l1": ["अब", "जल", "हुआ", "नही", "लग"], "s6l2": [("थ", "त", "ठ", "ट", "झ", "Th", "th"), ("यू", "you"), ("मम", "मुम", "Mumm", "mumm")],
       "s6l3": ["आप", "दिख", "भी", "नही", "फिर", "भी", "आप", "इतन", "कोशि", "करत", "हो"]}
for p in sys.argv[1:]:
    name = p.split("/")[-1].split("-")[0]
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", "adelay=400:all=1,apad=pad_dur=0.4", tmp], check=True)
    r = {"file": p.split("/")[-1]}
    for m in ["whisper-large-v3-turbo", "whisper-large-v3-mlx"]:
        heard = mlx_whisper.transcribe(tmp, language="hi", path_or_hf_repo="mlx-community/" + m)["text"].strip()
        rest, miss = heard, []
        for w in EXP[name]:
            ks = [(rest.find(x), x) for x in (w if isinstance(w, tuple) else (w,)) if rest.find(x) >= 0]
            if not ks: miss.append(w if isinstance(w, str) else w[0])
            else: k, x = min(ks); rest = rest[k + len(x):]
        r["turbo" if "turbo" in m else "v3"] = {"heard": heard, "missing": miss}
    print(json.dumps(r, ensure_ascii=False), flush=True)
