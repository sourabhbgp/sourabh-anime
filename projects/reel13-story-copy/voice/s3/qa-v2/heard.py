"""Whisper every take twice (large-v3-turbo and large-v3), each clip padded with 0.4 s silence both sides so short
clips do not lose edge words. Writes word lists + which line words were missed by each model (romanized only).
Usage: .venv-voice/bin/python heard.py out.jsonl files..."""
import json, sys, subprocess, tempfile, os
import mlx_whisper
A = {"le": ["ले","लें","लो","लेक"], "beta": ["बेटा","बेटे","बेटी"], "tera": ["तेरा","तेरे"], "tiffin": ["टिफिन","टिफिंग","टिफ़िन","टिफन","टिफ़न"],
 "maaf": ["माफ","माफ़"], "karna": ["करना"], "kal": ["कल"], "bhi": ["भी"], "jal": ["जल"], "gaya": ["गया"], "tha": ["था"],
 "na": ["ना","न"], "meri": ["मेरी"], "aankhein": ["आँखें","आंखें","आखें","आँखे","आंखे","आंख","आँख"], "ab": ["अब"], "theek": ["ठीक"],
 "se": ["से"], "dikhta": ["दिखता","दिखती"], "nahi": ["नहीं","नही"], "koi": ["कोई"], "baat": ["बात"], "mummy": ["मम्मी","ममी","मम्मि","मुमी","Mummy","mummy"],
 "achha": ["अच्छा","अछा","अच्छ"], "sach": ["सच"], "mein": ["में","मैं","मे"], "thank": ["थैंक","तेंक","थेंक","थांक","थैंग","Thank","thank"],
 "you": ["यू","you","You","यु"]}
L = {"maa1": "le beta tera tiffin", "maa2": "maaf karna beta kal bhi jal gaya tha na meri aankhein ab theek se dikhta nahi",
     "boy3": "koi baat nahi mummy achha tha sach mein", "boy4": "thank you mummy", "maa5": "thank you beta"}
out = open(sys.argv[1], "w")
for p in sys.argv[2:]:
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", "adelay=400:all=1,apad=pad_dur=0.4", "-ar", "16000", "-ac", "1", tmp], check=True)
    line = L[os.path.basename(p).split("-")[0]]; rec = {"file": os.path.basename(p), "dir": os.path.abspath(p).split("/")[-2]}
    for tag, repo in (("turbo", "mlx-community/whisper-large-v3-turbo"), ("v3", "mlx-community/whisper-large-v3-mlx")):
        tr = mlx_whisper.transcribe(tmp, language="hi", word_timestamps=True, path_or_hf_repo=repo, temperature=0.0)
        words = [w["word"].strip() for sg in tr["segments"] for w in sg.get("words", [])]
        heard = " ".join(words)
        rec[tag] = heard; rec[tag + "_miss"] = [w for w in line.split() if not any(a in heard for a in A[w])]
    os.unlink(tmp); out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
