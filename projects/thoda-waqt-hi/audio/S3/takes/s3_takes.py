"""Scene 3 voice takes (Text to Dialogue, one request per take; a throwaway NARRATOR guard line after each request
so the last real word is not cut; the guard is cut off at the pause).
Run: python3 s3_takes.py [set ...]   sets: food (MUMMY + BETA), msg (GIRL voice message), frienda (FRIEND_A),
     murmur (FRIEND_B + FRIEND_A background talk)."""
import json, os, sys, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[5]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
V = {k: cast[k]["voice_id"] for k in ["MUMMY", "BETA", "GIRL", "NARRATOR", "FRIEND_A", "FRIEND_B"]}
G = ("NARRATOR", "[pause] अच्छा।")
SETS = {
 "food": [  # 3A: her soft line from the door, his quiet flat answer without turning
   [("MUMMY", "[gently, caring] थोड़ा खा ले बेटा।"), ("BETA", "[quietly, flat, low] हाँ माँ, रख दो।"), G],
   [("MUMMY", "[tenderly, warm] थोड़ा खा ले बेटा।"), ("BETA", "[flatly, distant] हाँ माँ, रख दो।"), G],
   [("MUMMY", "[gently, caring, quiet] थोड़ा खा ले बेटा।"), ("BETA", "[quiet, flat, without emotion] हाँ माँ, रख दो।"), G],
 ],
 "msg": [  # 3B: the OLD voice message, warm and happy; cut mid-word in the mix
   [("GIRL", "[laughs warmly] हाहा... [happily] सुन ना, मैं आज ना सोच रही थी कि"), G],
   [("GIRL", "[giggles, happy] हेहे... [warmly] सुन ना, मैं ना कल तुम्हें"), G],
   [("GIRL", "[laughing, playful] हाहाहा! [warmly] अच्छा सुन ना, मैं सोच रही थी"), G],
 ],
 "frienda": [  # 3C: easy, warm, not pushing; he does not wait for an answer
   [("FRIEND_A", "[warmly, easy, not pushing] तू आया कर, बात करने का मन नहीं है तो मत कर।"), G],
   [("FRIEND_A", "[casually, gentle] तू आया कर, बात करने का मन नहीं है तो मत कर।"), G],
   [("FRIEND_A", "[easy, warm, matter-of-fact] तू आया कर, बात करने का मन नहीं है तो मत कर।"), G],
 ],
 "murmur": [  # background only (3C, 3D, 3F): B tells ordinary stories, A laughs; mixed far, words not clear
   [("FRIEND_B", "[animated] अरे फिर पता है क्या हुआ? वो बंदा सीधा अंदर घुस गया, बोला भैया दो चाय, कड़क वाली!"),
    ("FRIEND_A", "[laughs] हाहाहा! पागल है वो।"),
    ("FRIEND_B", "[laughing] सच में यार, और फिर पैसे भी मेरे से माँगे!"),
    ("FRIEND_A", "[laughing heartily] हाहाहा!"),
    ("FRIEND_B", "[casually] कल मैच देखा? लास्ट ओवर में क्या मारा उसने।"),
    ("FRIEND_A", "[easy] हाँ यार, मज़ा आ गया।"),
    ("FRIEND_B", "[chatty] अच्छा सुन, संडे को चलें? वो नई जगह खुली है ना।"),
    ("FRIEND_A", "[chuckles] चल देखते हैं।"), G],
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
