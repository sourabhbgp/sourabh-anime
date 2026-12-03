"""Which of the line's words Whisper heard (prints romanized names, no Devanagari in the terminal)."""
import json, sys
W = {"oye": ["ओए", "ओय", "ओये", "ओई", "Oye", "oye"], "sab": ["सब"], "dekho": ["देखो"], "iska": ["इसका", "इस का"],
     "khaana": ["खाना"], "jala": ["जला"], "hua": ["हुआ", "हुवा"], "hai": ["है"]}
for l in open(sys.argv[1]):
    d = json.loads(l)
    miss = [k for k, alts in W.items() if not any(a in d["heard"] for a in alts)]
    print(d["file"], d["dur"], "all heard" if not miss else "missing: " + " ".join(miss))
