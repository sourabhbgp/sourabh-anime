"""kvid: mouth states for the new kitchen finals P1-P3 (Codex in-place edits of crops/*-1024.png, the S6-S7 faces method)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "faces"))
import make_jobs as F   # noqa: E402  (its KEEP/LIPS/SP texts; importing rewrites ../faces/jobs.json identically)
REL = "projects/thoda-waqt-hi/anim/S6-S7/moves/kitchen/faces"
HIM = "He is a young man sitting on the kitchen counter grinning proudly at his mother like a kid, saying 'Dho liye!'. "
MUM = ("She is a mother of about 40 to 45 at the stove, playfully mock-scolding her son, smiling and laughing with bright "
       "open eyes, saying 'Chal hat!' (never angry). ")
J = []
def job(i, crop, txt):
    J.append(dict(id=i, out=f"{REL}/raw/{i}.png", refs=[f"{REL}/crops/{crop}-1024.png"], prompt=F.KEEP + F.ONLY_MOUTH + txt + F.LIPS))
for st in ("closed", "slight", "o", "ee"):
    job(f"himP1-{st}", "himP1", HIM + F.SP[st])
for st in ("ee", "slight", "closed"):
    job(f"mumP2-{st}", "mumP2", MUM + F.SP[st])
for st in ("slight", "closed", "smile"):
    job(f"mumP3-{st}", "mumP3", MUM + F.SP[st])
(HERE / "jobs.json").write_text(json.dumps({"defaults": {"aspect": "1:1"}, "jobs": J}, indent=1))
print(len(J), "jobs")
