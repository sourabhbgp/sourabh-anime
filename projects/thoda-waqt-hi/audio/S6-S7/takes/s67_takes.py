"""Scenes 6 + 7 voice takes (Text to Dialogue, eleven_v4, one request per take; a throwaway NARRATOR guard line after
each request so the last real word is not cut; the guard is cut off at the pause). As Scene 5's s5_takes.py.
Run: python3 s67_takes.py [set ...]
Sets: call (BETA "Mummy! Kahan ho?"), haath (MUMMY "Yahan hoon, pehle haath dho le."), dho (BETA "Dho liye!"),
      chal (MUMMY "Chal hat!"), hislaugh, herlaugh (laugh leads a short phrase, the phrase is cut off in the mix),
      duo (the whole kitchen exchange in one request, for the natural hand-over of the laugh).
Plan: board/S6-S7-PLAN.md "Sound". Lines word for word (script.md Scenes 6 + 7, and the approved new lines).
Voices: BETA = Chinku (locked), MUMMY = Kahani (Scene 2's Mother)."""
import json, os, sys, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[5]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
V = {k: cast[k]["voice_id"] for k in ["BETA", "MUMMY", "NARRATOR"]}
G = ("NARRATOR", "[pause] अच्छा।")
CALL = "मम्मी! कहाँ हो?"
HAATH = "यहाँ हूँ, पहले हाथ धो ले।"
DHO = "धो लिए!"
CHAL = "चल हट!"
SETS = {
 "call": [  # S6-03: the lightest he has sounded in the film; called into the house, projected, not shouted
   [("BETA", "[cheerfully, calling into the house] " + CALL), G],
   [("BETA", "[happy, light, calling out with a smile] " + CALL), G],
   [("BETA", "[brightly, calling from the door] " + CALL), G],
 ],
 "haath": [  # S6-04: off screen from the kitchen, busy and warm, the ordinary everyday mother tone (no worry)
   [("MUMMY", "[warmly, busy cooking, everyday] " + HAATH), G],
   [("MUMMY", "[calling back casually, with a smile] " + HAATH), G],
   [("MUMMY", "[affectionately, matter of fact] " + HAATH), G],
 ],
 "dho": [  # S7-01: palms up, proud like a kid
   [("BETA", "[proudly, like a little kid] " + DHO), G],
   [("BETA", "[playful, proud, grinning] " + DHO), G],
   [("BETA", "[cheekily proud] " + DHO), G],
 ],
 "chal": [  # S7-01: the ladle tap; mock scold, a smile in it, never guilt
   [("MUMMY", "[playfully, mock-scolding, smiling] " + CHAL), G],
   [("MUMMY", "[laughing a little, teasing] " + CHAL), G],
   [("MUMMY", "[fondly, pretending to be stern] " + CHAL), G],
 ],
 "hislaugh": [  # S7-02: his open belly laugh at her, real, not a cartoon "haha"
   [("BETA", "[bursts out laughing] हाहाहाहा... अरे यार!"), G],
   [("BETA", "[laughs openly, heartily] हाहाहा, हाहाहा, सच में!"), G],
 ],
 "herlaugh": [  # S7-02: her first laugh, warm, a little higher, catching his
   [("MUMMY", "[laughs warmly] हाहाहा... ये लड़का भी ना!"), G],
   [("MUMMY", "[breaks into a laugh] हाहाहा, हाहा... पागल!"), G],
 ],
 "duo": [  # the kitchen exchange in one request: the laugh passing from him to her
   [("BETA", "[proudly, like a little kid] " + DHO), ("MUMMY", "[playfully, mock-scolding, smiling] " + CHAL),
    ("BETA", "[bursts out laughing] हाहाहाहा!"), ("MUMMY", "[laughing warmly with him] हाहाहा... ये लड़का भी ना!"),
    ("BETA", "[still laughing] हाहाहा!"), G],
   [("BETA", "[playful, proud, grinning] " + DHO), ("MUMMY", "[laughing a little, teasing] " + CHAL),
    ("BETA", "[laughs heartily] हाहाहा, हाहाहा!"), ("MUMMY", "[laughs with him, warm] हाहाहा, हाहा!"),
    ("BETA", "[giggling softly] हेहेहे।"), G],
 ],
 # round 2 laughs (round 1 had throat-clear onsets): longer laughs, the phrase after is cut off in the mix
 "hislaugh2": [
   [("BETA", "[laughing out loud, can't stop laughing] हाहाहाहाहा... हाहाहा... अरे बस!"), G],
   [("BETA", "[belly laugh, warm and open] हाहाहाहा, हाहाहाहा... क्या माँ!"), G],
   [("BETA", "[cracks up laughing] हाहाहाहाहा! हाहा... बस बस!"), G],
 ],
 "herlaugh2": [
   [("MUMMY", "[laughing heartily, warmly] हाहाहाहा... हाहाहा... बस कर!"), G],
   [("MUMMY", "[bursts out laughing, warm] हाहाहाहा, हाहाहा... ये लड़का!"), G],
   [("MUMMY", "[giggles, then laughs warmly] हिहिहि, हाहाहाहा... पागल!"), G],
 ],
 "chuckle": [  # the faint shared chuckle at the end (through the window)
   [("BETA", "[soft chuckle] हेहे, हाँ।"), G],
   [("MUMMY", "[soft fond chuckle] हिहि, हाँ।"), G],
 ],
 "herlaugh3": [  # round 3: happy, bright laughs (round 2 read as cry/whimper on AST in places)
   [("MUMMY", "[laughs happily] हाहाहाहा! हाहाहा! अरे बाबा!"), G],
   [("MUMMY", "[amused, laughing brightly] हाहाहा, हाहाहाहा! चल!"), G],
   [("MUMMY", "[chuckles, then laughs out loud, delighted] हाहा... हाहाहाहाहा! हे भगवान!"), G],
   [("MUMMY", "[cheerful laughter] हाहाहाहा, हाहाहा! तू ना!"), G],
 ],
 "chalsoft": [  # Sourabh 2026-11-17: SOFT, gentle, playful, almost a smile in the voice, not loud; must read "chal"
   [("MUMMY", "[softly, with a smile in her voice] " + CHAL), G],
   [("MUMMY", "[gently, playfully, almost laughing] चल हट।"), G],
   [("MUMMY", "[quietly, fondly teasing] चल हट।"), G],
   [("MUMMY", "[soft and amused, smiling] चल हट।"), G],
 ],
 "chalsoft2": [  # round 2: a small pause before "hat" so its h is heard; still soft
   [("MUMMY", "[softly, smiling] चल, हट।"), G],
   [("MUMMY", "[gently, with a fond little laugh in her voice] चल, हट।"), G],
   [("MUMMY", "[soft, playful, smiling] चल... हट।"), G],
 ],
 "chalfun": [  # round 3 (Sourabh 2026-11-17 late): FUNNY, teasing, amused, almost laughing; never stern; one quick phrase, no gap
   [("MUMMY", "[teasing, amused, laughing] " + CHAL), G],
   [("MUMMY", "[playfully, with a giggle] " + CHAL), G],
   [("MUMMY", "[sarcastic but fond, smiling] " + CHAL), G],
   [("MUMMY", "[laughing, joking with her son] " + CHAL), G],
   [("MUMMY", "[amused, quick, light] चलहट!"), G],
   [("MUMMY", "[chuckling, teasing] चलहट!"), G],
   [("MUMMY", "[giggles] " + CHAL), G],
   [("MUMMY", "[cheekily, laughing at him] " + CHAL), G],
 ],
}
out = Path(__file__).parent
for s in (sys.argv[1:] or SETS):
    for i, inputs in enumerate(SETS[s], 1):
        body = {"model_id": cast["_settings"]["model"], "language_code": "hi",
                "inputs": [{"text": t, "voice_id": V[w]} for w, t in inputs], "settings": {"stability": 0.0}}
        req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128",
            method="POST", data=json.dumps(body).encode(),
            headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r: (out / f"{s}-{i}.mp3").write_bytes(r.read())
        print("ok", s, i)
