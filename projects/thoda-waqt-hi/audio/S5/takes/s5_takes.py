"""Scene 5 voice takes (Text to Dialogue, eleven_v4, stability 0.0, one request per take; a throwaway NARRATOR guard
line after each request so the last real word is not cut; the guard is cut off at the pause). As Scene 3's s3_takes.py.
Run: python3 s5_takes.py [set ...]   sets: him (BETA, 3 takes), reply (FRIEND_A background chat, 2), bchuckle, blaugh, alaugh, hislaugh (2 each)
Plan: board/S5-PLAN.md "Sound". His line is the script's Hindi word for word."""
import json, os, sys, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[5]
for line in (root / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip("'\""))
cast = json.loads((root / "brand/voice/cast.json").read_text())
V = {k: cast[k]["voice_id"] for k in ["BETA", "NARRATOR", "FRIEND_A", "FRIEND_B"]}
G = ("NARRATOR", "[pause] अच्छा।")
LINE = "और सुना, तेरा क्या चल रहा है?"
SETS = {
 "him": [  # S5-02: easy interest, warm, relaxed, normal pace, a smile in the voice; never loud, never performed
   [("BETA", "[warmly, relaxed, curious] " + LINE), G],
   [("BETA", "[casually, with a smile] " + LINE), G],
   [("BETA", "[friendly, easy interest] " + LINE), G],
 ],
 "reply": [  # A's ordinary reply, background (words need not be understood): a small funny turn, then the punch line
   [("FRIEND_A", "[casually, pleased] अरे कुछ खास नहीं यार, नया काम पकड़ा है, दिन भर भाग-दौड़... "
                 "[amused] पर सुन ना, पहले ही दिन बॉस की कुर्सी पे बैठ गया! [laughing] वो बोला, भाई, एक चाय ला दे!"), G],
   [("FRIEND_A", "[easy, chatty] कुछ खास नहीं यार, नया काम पकड़ा है, दिन भर भाग-दौड़... "
                 "[grinning] और सुन, पहले ही दिन बॉस की कुर्सी पे बैठ गया! [laughing] वो आके बोला, भाई, चाय ला दे!"), G],
 ],
 # laughs: one voice per take so the speaker is certain (the combined take ran 10 s with no clear turns: deleted)
 "bchuckle": [  # B's small laugh off screen at about 6.9, on A's funny turn
   [("FRIEND_B", "[chuckles] हेहे।"), G], [("FRIEND_B", "[snickers softly] हह।"), G]],
 "blaugh": [  # the three laugh at 9.87: B's laugh the biggest
   [("FRIEND_B", "[bursts out laughing] हाहाहा!"), G], [("FRIEND_B", "[laughs heartily] हाहाहाहा!"), G]],
 "alaugh": [  # A laughing at his own punch line
   [("FRIEND_A", "[laughing] हाहाहा।"), G], [("FRIEND_A", "[laughs] हाहा।"), G]],
 "hislaugh": [  # his own short soft breath laugh, under the friends' (small: Scene 7's laughter is muted)
   [("BETA", "[laughs softly, a short breath laugh] हेहे।"), G], [("BETA", "[soft short laugh] हह।"), G]],
 # round 2 (the bare chuckle and his breath laugh read as sigh / throat clearing on AST): the laugh leads a short
 # phrase, as in Scene 3's murmur; the phrase is cut off in the mix, only the laugh is used
 "bchuckle2": [
   [("FRIEND_B", "[chuckles] हेहेहे, अच्छा?"), G], [("FRIEND_B", "[laughing softly] हाहा, सच में?"), G]],
 "hislaugh2": [
   [("BETA", "[laughs lightly] हाहा, सही है यार।"), G], [("BETA", "[chuckles warmly] हेहे, क्या बात है।"), G]],
 "alaugh2": [
   [("FRIEND_A", "[laughing] हाहाहा, सच में यार!"), G]],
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
