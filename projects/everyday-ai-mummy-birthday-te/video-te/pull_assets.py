"""Job 3B: pull from HF only the images the re-rendered scenes use (Hindi MEDIA.json commit), into video-te/hf/.
Usage: .venv-voice/bin/python pull_assets.py [--dry]"""
import json, re, sys, hashlib, os
from pathlib import Path
HI = Path("/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-mummy-birthday-hi")
HERE = Path(__file__).resolve().parent
COMPS = ["hook-c", "s1", "b-s2", "s3", "s4", "b-s5", "b-s7", "s8"]
refs = set()
for c in COMPS:
    refs |= set(re.findall(r'assets/img/[A-Za-z0-9_/.-]+\.(?:png|jpg|jpeg|webp)', (HI / "video/compositions" / f"{c}.html").read_text()))
m = json.loads((HI / "MEDIA.json").read_text())
byp = {f["path"]: f for f in m["files"]}
want = []
for r in sorted(refs):
    p = f"projects/everyday-ai-mummy-birthday-hi/video/{r}"
    if p not in byp: print("NOT ON HF:", r); continue
    want.append(byp[p])
print(len(refs), "refs,", len(want), "on HF,", round(sum(f["size"] for f in want) / 1e6, 1), "MB")
if "--dry" in sys.argv: sys.exit()
from huggingface_hub import hf_hub_download
bad = []
for f in want:
    p = hf_hub_download("sourabhbgp1994/sourabh-anime-media", f["path"], repo_type="dataset", revision=m["commit"], local_dir=HERE / "hf")
    if hashlib.sha256(Path(p).read_bytes()).hexdigest() != f["sha256"]: bad.append(f["path"])
print("pulled", len(want) - len(bad), "ok; bad:", bad)
