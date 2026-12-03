"""Crude Latin view of Telugu tokens (so nothing in Telugu script reaches the terminal)."""
import json, sys, unicodedata
V = {"AA": "aa", "I": "i", "II": "ii", "U": "u", "UU": "uu", "E": "e", "EE": "ee", "AI": "ai", "O": "o", "OO": "oo", "AU": "au", "VOCALIC R": "ru"}
def tr(s):
    out = ""
    for ch in s:
        if ord(ch) < 128: out += ch; continue
        n = unicodedata.name(ch, "")
        if "TELUGU LETTER" in n: out += n.split("LETTER ")[1].lower().replace(" ", "") + ("" if n.split("LETTER ")[1] in V else "a")
        elif "VOWEL SIGN" in n: out = (out[:-1] if out.endswith("a") else out) + V.get(n.split("SIGN ")[1], "?")
        elif "VIRAMA" in n: out = out[:-1] if out.endswith("a") else out
        elif "ANUSVARA" in n: out += "m"
        else: out += ""
    return out
d = json.load(open(sys.argv[1]))
print([(tr(w["w"]), w["start"], w["end"]) for w in d["words"]])
