"""Which words of each take's line Whisper heard; also voiced share per word (pYIN). Prints romanized only."""
import json, sys
import numpy as np, librosa
A = {"le": ["ले","लें","लो"], "beta": ["बेटा","बेटे"], "tera": ["तेरा"], "tiffin": ["टिफिन","टिफिंग","टिफ़िन","टिफन"],
 "maaf": ["माफ","माफ़"], "karna": ["करना"], "kal": ["कल"], "bhi": ["भी"], "jal": ["जल"], "gaya": ["गया"], "tha": ["था"],
 "na": ["ना","न"], "meri": ["मेरी"], "aankhein": ["आँखें","आंखें","आखें","आँखे","आंखे"], "ab": ["अब"], "theek": ["ठीक"],
 "se": ["से"], "dikhta": ["दिखता"], "nahi": ["नहीं","नही"], "koi": ["कोई"], "baat": ["बात"], "mummy": ["मम्मी","ममी","मम्मि","मुमी"],
 "achha": ["अच्छा","अछा"], "sach": ["सच"], "mein": ["में","मैं","मे"], "thank": ["थैंक","तेंक","थेंक","थांक","thank","Thank"],
 "you": ["यू","you"]}
L = {"maa1": "le beta tera tiffin", "maa2": "maaf karna beta kal bhi jal gaya tha na meri aankhein ab theek se dikhta nahi",
     "boy3": "koi baat nahi mummy achha tha sach mein", "boy4": "thank you mummy", "maa5": "thank you beta"}
for l in open(sys.argv[1]):
    d = json.loads(l); f = d["file"]; heard = " ".join(w[0] for w in d["words"])
    line = L[f.split("-")[0]]
    miss = [w for w in line.split() if not any(a in heard for a in A[w])]
    y, sr = librosa.load(f, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=80, fmax=900, sr=sr, frame_length=1024, hop_length=hop)
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0]; db = 20*np.log10(rms+1e-9)
    per = []
    for w in d["words"]:
        a, b = int(w[1]*sr/hop), max(int(w[2]*sr/hop), int(w[1]*sr/hop)+1)
        per.append(f"{round(float(np.mean(vf[a:b]))*100)}%/{round(float(np.max(db[a:b])))}dB")
    print(json.dumps({"file": f, "missing": miss, "n": len(d["words"]), "voiced_level_per_word": per}))
