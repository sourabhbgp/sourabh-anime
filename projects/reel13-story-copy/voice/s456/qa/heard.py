"""Whisper every take twice (large-v3-turbo and large-v3), padded 0.4 s each side (method of s3/qa-v2/heard.py).
A line word counts as heard by a model when one of its spellings appears as a whole Whisper word (punctuation
stripped). Also writes word times (large-v3) for perword/trace. Usage: .venv-voice/bin/python heard.py out.jsonl files..."""
import json, sys, subprocess, tempfile, os, re
import mlx_whisper
A = {"chal": ["चल", "चलो", "chal"], "dekhte": ["देखते", "देखते"], "hain": ["हैं", "है", "हें"], "aaj": ["आज", "aaj"], "ka": ["का", "ka"],
 "lagta": ["लगता", "लग"], "hai": ["है", "हैं"], "mummy": ["मम्मी", "ममी", "मुमी", "मम्मि", "mummy"], "ne": ["ने"], "kuch": ["कुछ"],
 "alag": ["अलग"], "tarah": ["तरह"], "se": ["से"], "banaya": ["बनाया"], "ab": ["अब"], "jala": ["जला", "जल"], "hua": ["हुआ"],
 "nahi": ["नहीं", "नही"], "thank": ["थैंक", "थेंक", "तेंक", "थांक", "तांक", "थैंग", "thank", "तेंक्यू", "थैंक्यू", "थेंक्यू", "थैंकयू"],
 "you": ["यू", "यु", "you", "तेंक्यू", "थैंक्यू", "थेंक्यू", "थैंकयू"], "aapko": ["आपको"], "dikhta": ["दिखता", "दिखती"], "bhi": ["भी"],
 "phir": ["फिर"], "aap": ["आप"], "itni": ["इतनी"], "koshish": ["कोशिश"], "karti": ["करती"], "ho": ["हो"]}
L = {"s4bully": "chal dekhte hain aaj ka", "s4boy": "lagta hai aaj mummy ne kuch alag tarah se banaya hai",
     "s6l1": "ab jala hua nahi lagta", "s6l2": "thank you mummy",
     "s6l3": "aapko dikhta bhi nahi phir bhi aap itni koshish karti ho"}
out = open(sys.argv[1], "w")
for p in sys.argv[2:]:
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", "adelay=400:all=1,apad=pad_dur=0.4", "-ar", "16000", "-ac", "1", tmp], check=True)
    key = os.path.basename(p).split("-")[0]; line = L.get(key)
    rec = {"file": os.path.basename(p), "path": p}
    for tag, repo in (("turbo", "mlx-community/whisper-large-v3-turbo"), ("v3", "mlx-community/whisper-large-v3-mlx")):
        tr = mlx_whisper.transcribe(tmp, language="hi", word_timestamps=True, path_or_hf_repo=repo, temperature=0.0)
        ws = [w for sg in tr["segments"] for w in sg.get("words", [])]
        toks = [re.sub(r"[.,?!।\s]", "", w["word"]).lower() for w in ws]
        rec[tag] = " ".join(w["word"].strip() for w in ws)
        if line: rec[tag + "_miss"] = [w for w in line.split() if not any(a.lower() in toks for a in A[w])]
        if tag == "v3": rec["words"] = [[w["word"].strip(), round(max(0, w["start"] - .4), 2), round(max(0, w["end"] - .4), 2)] for w in ws]
    os.unlink(tmp); out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
