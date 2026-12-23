"""Fetch single files from the private HF media repo into audio/src/ (never a whole project). usage: fetch.py <repo path>..."""
import json,sys,shutil,glob,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from huggingface_hub import hf_hub_download
OUT=Path("projects/reel17-website/ref-50k")
idx={}
for m in glob.glob('projects/**/MEDIA.json',recursive=True)+glob.glob('lab/**/MEDIA.json',recursive=True):
    d=json.load(open(m))
    for f in d['files']: idx[f['path']]=(f['sha256'],d.get('commit') or d.get('hf_commit') or d.get('revision'))
def get(p):
    sha,rev=idx[p]
    t=OUT/Path(p).name
    if not t.exists():
        c=hf_hub_download("sourabhbgp1994/sourabh-anime-media",p,repo_type="dataset",revision=rev)
        shutil.copyfile(c,t)
    ok=hashlib.sha256(t.read_bytes()).hexdigest()==sha
    print(t.name,"hash ok" if ok else "HASH MISMATCH")
with ThreadPoolExecutor(6) as ex: list(ex.map(get,sys.argv[1:]))
