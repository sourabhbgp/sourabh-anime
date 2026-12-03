"""Which words of each take's line Whisper heard (romanized names only; Devanagari stays in heard.jsonl)."""
import json, sys
A = {"abey": ["अबे", "अब्बे", "अबय", "अबै"], "teri": ["तेरी"], "mummy": ["मम्मी", "मम्मि", "ममी"], "ne": ["ने"],
     "phir": ["फिर", "फ़िर", "फीर", "फिइर"], "koyla": ["कोयला", "कोईला", "कोयले"], "bhej": ["भेज"], "diya": ["दिया"],
     "kya": ["क्या"], "re": ["रे"], "aaj": ["आज"], "jala": ["जला", "जल"], "hua": ["हुआ", "हुवा"], "khaana": ["खाना"],
     "oye": ["ओए", "ओय", "ओये", "ओई", "ओएए"], "sab": ["सब"], "dekho": ["देखो"], "iska": ["इसका", "इस का"],
     "gaya": ["गया"], "arre": ["अरे"], "tiffin": ["टिफिन", "टिफ़िन"], "poora": ["पूरा", "पुरा"], "kaala": ["काला"], "hai": ["है"]}
L = {"bully-t": "abey teri mummy ne phir koyla bhej diya", "bully-alt": "kya re aaj phir jala hua khaana",
     "bully-": "aaj phir jala hua khaana", "kid2-t": "oye sab dekho iska khaana phir jala gaya",
     "kid2-alt": "arre dekho iska tiffin poora kaala hai", "kid2-": "oye sab dekho iska khaana jala hua hai"}
for l in open(sys.argv[1]):
    d = json.loads(l); name = d["file"]
    line = next(v for k, v in L.items() if name.startswith(k))
    miss = [w for w in line.split() if not any(a in d["heard"] for a in A[w])]
    print(name, d["dur"], "all heard" if not miss else "missing: " + " ".join(miss))
