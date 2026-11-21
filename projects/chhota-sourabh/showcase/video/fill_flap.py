"""Write the lip-flap states (assets/flap.json from scripts/lipflap.py on assets/voice-kid.wav) into compositions/scene.html."""
import json, re
s = json.load(open("assets/flap.json"))["states"]
p = "compositions/scene.html"
h = open(p).read()
h = re.sub(r"/\*FLAP\*/\[[^\]]*\]", "/*FLAP*/[" + ",".join(map(str, s)) + "]", h)
open(p, "w").write(h)
print(len(s), "frames")
