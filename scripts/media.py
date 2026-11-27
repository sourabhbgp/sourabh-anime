#!/usr/bin/env python3
"""Heavy media off the Mac: push a folder's untracked files to the private HF dataset repo, verify, free, pull back.

Git keeps code and text; every file git does not track (art, voices, music, renders) lives in
hf.co/datasets/sourabhbgp1994/sourabh-anime-media at the same path. MEDIA.json in the folder (committed to git)
lists each file's path, size and sha256 plus the HF commit, so any git commit names its exact media version.

  media.py push   <folder>    upload untracked files, verify every hash on HF, write <folder>/MEDIA.json
  media.py verify <folder>    re-check MEDIA.json against HF (no upload)
  media.py free   <folder>    delete local untracked files that MEDIA.json lists and HF holds (asks; --yes skips)
  media.py pull   <folder> [--to DIR] [--sample N]   download the files MEDIA.json lists (at its HF commit)

Run with .venv-voice/bin/python (huggingface_hub, HF token stored). Skipped, never uploaded: __pycache__, .DS_Store,
node_modules (free deletes them too: they rebuild).
Pruning drafts on HF later: deleting a path in a new commit does NOT free quota (old commits keep the file). Use the
repo's Settings > "List LFS files" or HfApi.super_squash_history; quota updates within ~36 h.
"""
import argparse, hashlib, json, os, random, subprocess, sys, tempfile
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download

REPO = "sourabhbgp1994/sourabh-anime-media"
ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                           cwd=Path(__file__).parent, check=True).stdout.strip())
SKIP = ("__pycache__", ".DS_Store", "node_modules")  # cache files: never pushed, deleted by free
LOCAL = (".venv", "venv")  # Python installs: never pushed, never deleted
api = HfApi()


def rel(folder):
    p = (Path.cwd() / folder).resolve()
    return p.relative_to(ROOT).as_posix()


def untracked(folder):
    out = subprocess.run(["git", "ls-files", "--others", "-z", "--", folder], capture_output=True, cwd=ROOT,
                         check=True).stdout.decode().split("\0")
    files = [f for f in out if f and not os.path.islink(ROOT / f) and not any(s in f.split("/") for s in LOCAL)]  # symlinks stay local (they point at pushed files)
    keep = [f for f in files if not any(s in f.split("/") for s in SKIP) and f != f"{folder}/MEDIA.json"]
    return keep, [f for f in files if f not in keep and f != f"{folder}/MEDIA.json"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_blob_sha1(path):
    data = Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def remote_tree(folder, revision=None):
    tree = {}
    for e in api.list_repo_tree(REPO, repo_type="dataset", path_in_repo=folder, recursive=True, expand=True,
                                revision=revision):
        if getattr(e, "size", None) is not None and e.__class__.__name__ == "RepoFile":
            tree[e.path] = e
    return tree


def matches(entry, f):
    if entry is None or entry.size != f["size"]:
        return False
    if entry.lfs is not None:
        return entry.lfs.sha256 == f["sha256"]
    if "git_sha1" in f:  # small files HF keeps as plain git blobs
        return entry.blob_id == f["git_sha1"]
    local = ROOT / f["path"]  # manifests written before git_sha1: hash-checked at push; size only once freed
    return entry.blob_id == git_blob_sha1(local) if local.exists() else True


def check(folder, files, revision=None):
    tree = remote_tree(folder, revision)
    return [f["path"] for f in files if not matches(tree.get(f["path"]), f)]


def manifest_path(folder):
    return ROOT / folder / "MEDIA.json"


def load(folder):
    m = manifest_path(folder)
    if not m.exists():
        sys.exit(f"no {m.relative_to(ROOT)}: run push first")
    return json.loads(m.read_text())


def push(folder):
    files, _ = untracked(folder)
    if not files:
        sys.exit("nothing untracked to push")
    print(f"{folder}: {len(files)} files, {sum(os.path.getsize(ROOT / f) for f in files) / 1e9:.2f} GB; hashing")
    entries = [{"path": f, "size": os.path.getsize(ROOT / f), "sha256": sha256(ROOT / f), "git_sha1": git_blob_sha1(ROOT / f)}
               for f in files]
    api.create_repo(REPO, repo_type="dataset", private=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as stage:
        for f in files:  # hard links: the stage costs no disk and holds only the untracked files
            dst = Path(stage) / f
            dst.parent.mkdir(parents=True, exist_ok=True)
            os.link(ROOT / f, dst)
        api.upload_large_folder(repo_id=REPO, repo_type="dataset", folder_path=stage, private=True)
    bad = check(folder, entries)
    if bad:
        sys.exit(f"{len(bad)} files not verified on HF (first: {bad[:5]}); MEDIA.json not written")
    commit = api.list_repo_commits(REPO, repo_type="dataset")[0].commit_id
    manifest_path(folder).write_text(json.dumps({"repo": f"datasets/{REPO}", "commit": commit, "files": entries},
                                                indent=1) + "\n")
    print(f"verified {len(entries)} files on HF at {commit[:10]}; wrote {folder}/MEDIA.json (commit it)")


def verify(folder):
    m = load(folder)
    bad = check(folder, m["files"], m["commit"])
    print(f"{len(m['files']) - len(bad)}/{len(m['files'])} verified at {m['commit'][:10]}" + (f"; BAD: {bad[:10]}" if bad else ""))
    return not bad


def free(folder, yes):
    m = load(folder)
    listed = {f["path"]: f for f in m["files"]}
    files, junk = untracked(folder)
    extra = [f for f in files if f not in listed]
    if extra:
        sys.exit(f"{len(extra)} untracked files are not in MEDIA.json (first: {extra[:5]}); push again first")
    changed = [f for f in files if os.path.getsize(ROOT / f) != listed[f]["size"] or sha256(ROOT / f) != listed[f]["sha256"]]
    if changed:
        sys.exit(f"{len(changed)} files changed since push (first: {changed[:5]}); push again first")
    if not verify(folder):
        sys.exit("HF does not hold every file; nothing deleted")
    size = sum(listed[f]["size"] for f in files)
    print(f"delete {len(files)} files ({size / 1e9:.2f} GB) + {len(junk)} cache files from {folder}")
    if not yes and input("type yes: ").strip() != "yes":
        sys.exit("cancelled")
    for f in files + junk:
        parent = (ROOT / f).parent  # folders unzipped read-only (sound packs) refuse deletes
        if not os.access(parent, os.W_OK):
            os.chmod(parent, parent.stat().st_mode | 0o200)
        os.remove(ROOT / f)
    for d, _, _ in sorted(os.walk(ROOT / folder), key=lambda t: -len(t[0])):
        if d != str(ROOT / folder) and not os.listdir(d):
            os.rmdir(d)
    print(f"freed {size / 1e9:.2f} GB; bring it back with: media.py pull {folder}")


def pull(folder, to, sample):
    m = load(folder)
    files = m["files"] if not sample else random.Random(0).sample(m["files"], min(sample, len(m["files"])))
    dest = Path(to).resolve() if to else ROOT
    bad = []
    for i, f in enumerate(files, 1):
        p = hf_hub_download(REPO, f["path"], repo_type="dataset", revision=m["commit"], local_dir=dest)
        if os.path.getsize(p) != f["size"] or sha256(p) != f["sha256"]:
            bad.append(f["path"])
        if i % 200 == 0:
            print(f"  {i}/{len(files)}")
    print(f"pulled {len(files) - len(bad)}/{len(files)} files to {dest} with matching sha256" + (f"; BAD: {bad[:10]}" if bad else ""))
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["push", "verify", "free", "pull"])
    ap.add_argument("folder")
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--to")
    ap.add_argument("--sample", type=int)
    a = ap.parse_args()
    folder = rel(a.folder)
    {"push": lambda: push(folder), "verify": lambda: verify(folder) or sys.exit(1),
     "free": lambda: free(folder, a.yes), "pull": lambda: pull(folder, a.to, a.sample)}[a.cmd]()
