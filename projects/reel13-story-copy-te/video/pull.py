#!/usr/bin/env python3
"""Pull the reel-13 files the Telugu mouth job needs (paths and commit from HI MEDIA.json), hash-checked."""
import hashlib, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from huggingface_hub import hf_hub_download
ROOT = Path(__file__).resolve().parents[3]
HI = "projects/reel13-story-copy/"
M = json.load(open(ROOT / HI / "MEDIA.json"))
PAT = re.compile(sys.argv[1])
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()
def one(f):
    p = ROOT / f["path"]
    if not (p.exists() and p.stat().st_size == f["size"]):
        hf_hub_download("sourabhbgp1994/sourabh-anime-media", f["path"], repo_type="dataset", revision=M["commit"], local_dir=ROOT)
    return f["path"] if sha(p) != f["sha256"] else None
todo = [f for f in M["files"] if PAT.search(f["path"][len(HI):])]
print(len(todo), "files", sum(f["size"] for f in todo) / 1e6, "MB", flush=True)
with ThreadPoolExecutor(8) as ex:
    bad = [b for b in ex.map(one, todo) if b]
print("done; bad:", bad)
