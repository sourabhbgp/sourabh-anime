#!/usr/bin/env python3
"""Post a reel to @sourabh.anime through Meta's official API (Facebook Login route).

Nothing posts itself: `post` is a dry run unless --post is given, and --post is
only used after Sourabh approved the MP4 and said "post it" in his own message
(.claude/skills/insta-upload/SKILL.md).

  check  VIDEO --caption FILE [--cover IMAGE]
  post   VIDEO --caption FILE [--cover IMAGE] [--cover-url URL | --thumb-offset MS]
         [--trial manual|auto] [--share-to-feed yes|no] [--ai-label yes|no]
         [--stage-only | --post]
  publish CONTAINER_ID [--post]
  status CONTAINER_ID
  whoami

--caption takes a UTF-8 text file, or a reel's publish.md (the block under
"## Caption" is used). Stdlib + ffmpeg/ffprobe only.
"""

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ig_api as api  # noqa: E402

MB = 1024 * 1024

# Error subcodes (docs/research/instagram-api.md section 5.1; full list there).
SUBCODES = {
    2207001: "Instagram server error: retry",
    2207003: "media download timed out: retry",
    2207004: "image over 8 MB",
    2207005: "unsupported image format (cover must be JPEG)",
    2207006: "media not found (permissions or expired token): new container",
    2207008: "container missing or expired: retry over 30 s to 2 min, then new container",
    2207010: "caption too long (2,200 chars, 30 hashtags, 20 @ tags)",
    2207020: "media expired: new container",
    2207023: "unknown media type",
    2207026: "unsupported video format: fix to spec (run check)",
    2207027: "media not ready: wait for FINISHED",
    2207032: "media creation failed: retry",
    2207040: "more than 20 @ tags",
    2207042: "daily publishing limit reached: try tomorrow",
    2207050: "account restricted or checkpointed: open the Instagram app and clear it",
    2207051: "action flagged as spam",
    2207052: "media could not be fetched from the URL (cover_url must be public)",
    2207053: "unknown upload error: new container",
    2207057: "thumb_offset outside the video length",
}


def explain(text):
    for m in re.findall(r"22070\d\d", str(text)):
        if int(m) in SUBCODES:
            return f"{m}: {SUBCODES[int(m)]}"
    return ""


# ---------------------------------------------------------------- local checks

def ffprobe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path],
        capture_output=True, text=True)
    if out.returncode != 0:
        api.die(f"ffprobe failed on {path}: {out.stderr.strip()}")
    return json.loads(out.stdout)


def top_boxes(path, limit=64):
    """Top-level MP4 boxes in file order: [(type, offset, size)]."""
    boxes, size_total = [], os.path.getsize(path)
    with open(path, "rb") as f:
        off = 0
        while off < size_total and len(boxes) < limit:
            f.seek(off)
            hdr = f.read(16)
            if len(hdr) < 8:
                break
            size = int.from_bytes(hdr[:4], "big")
            typ = hdr[4:8].decode("latin-1")
            if size == 1:
                size = int.from_bytes(hdr[8:16], "big")
            elif size == 0:
                size = size_total - off
            if size < 8:
                break
            boxes.append((typ, off, size))
            off += size
    return boxes


def has_edit_list(path, boxes):
    for typ, off, size in boxes:
        if typ == "moov" and size < 64 * MB:
            with open(path, "rb") as f:
                f.seek(off)
                return b"elst" in f.read(size)
    return False


def read_caption(path):
    raw = open(path, "rb").read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        return None, f"not UTF-8 ({e})"
    if path.endswith(".md"):
        m = re.search(r"^## Caption[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
        if not m:
            return None, "no '## Caption' block in the .md file"
        text = m.group(1)
    return text.strip("\n").strip(), None


def caption_rows(text):
    rows = []
    n = len(text)
    rows.append(("caption length", f"{n} chars", "PASS" if n <= 2200 else "FAIL"))
    tags = re.findall(r"(?<![\w&])#\w+", text)
    rows.append(("hashtags", f"{len(tags)} ({' '.join(tags)})" if tags else "0",
                 "PASS" if len(tags) <= 30 else "FAIL"))
    ats = re.findall(r"(?<![\w.])@[A-Za-z0-9_.]+", text)
    rows.append(("@mentions", str(len(ats)), "PASS" if len(ats) <= 20 else "FAIL"))
    dashes = [c for c in text if c in "\u2014\u2013"]
    rows.append(("em/en dashes", str(len(dashes)), "PASS" if not dashes else "FAIL"))
    lines = [l for l in text.splitlines() if l.strip()]
    music = [i for i, l in enumerate(lines) if l.strip().lower().startswith("music:")]
    if not music:
        rows.append(("music credit", "no 'Music:' line", "INFO"))
    else:
        ok = music == [len(lines) - 1]
        rows.append(("music credit", "last line" if ok else f"line {music[0] + 1} of {len(lines)}",
                     "PASS" if ok else "FAIL"))
    first = lines[0] if lines else ""
    rows.append(("first line", first[:70] + ("..." if len(first) > 70 else ""), "INFO"))
    return rows


def prepare_cover(path, tmpdir):
    """Return (jpeg_path, rows). PNG and others are converted to a temp JPEG."""
    rows = []
    if not os.path.exists(path):
        return None, [("cover", f"{path} not found", "FAIL")]
    src = path
    if not path.lower().endswith((".jpg", ".jpeg")):
        src = os.path.join(tmpdir, "cover.jpg")
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-q:v", "2", src],
                           capture_output=True, text=True)
        if r.returncode != 0:
            return None, [("cover", f"PNG to JPEG failed: {r.stderr.strip()}", "FAIL")]
        rows.append(("cover format", "converted to a temp JPEG", "PASS"))
    else:
        rows.append(("cover format", "JPEG", "PASS"))
    size = os.path.getsize(src)
    rows.append(("cover size", f"{size / MB:.2f} MB", "PASS" if size <= 8 * MB else "FAIL"))
    st = [s for s in ffprobe(src)["streams"] if s.get("codec_type") == "video"]
    if st:
        w, h = st[0]["width"], st[0]["height"]
        ok = abs(w / h - 9 / 16) < 0.01
        rows.append(("cover aspect", f"{w}x{h}", "PASS" if ok else "WARN (9:16 recommended)"))
    return src, rows


def video_rows(path):
    rows = []
    ext = os.path.splitext(path)[1].lower()
    info = ffprobe(path)
    fmt = info["format"]
    vs = [s for s in info["streams"] if s.get("codec_type") == "video"]
    aus = [s for s in info["streams"] if s.get("codec_type") == "audio"]
    ok = ext in (".mp4", ".mov") and "mp4" in fmt.get("format_name", "") + "mov"
    rows.append(("container", f"{ext} ({fmt.get('format_name')})", "PASS" if ok else "FAIL"))
    size = int(fmt.get("size", os.path.getsize(path)))
    rows.append(("file size", f"{size / MB:.1f} MB", "PASS" if size <= 300 * MB else "FAIL"))
    dur = float(fmt.get("duration", 0))
    rows.append(("duration", f"{dur:.1f} s", "PASS" if 3 <= dur <= 900 else "FAIL"))
    if not vs:
        rows.append(("video stream", "none", "FAIL"))
    else:
        v = vs[0]
        rows.append(("video codec", v.get("codec_name"),
                     "PASS" if v.get("codec_name") in ("h264", "hevc") else "FAIL"))
        pf = v.get("pix_fmt", "")
        rows.append(("pixel format", pf, "PASS" if "420" in pf else "FAIL"))
        num, den = (v.get("avg_frame_rate") or v.get("r_frame_rate") or "0/1").split("/")
        fps = float(num) / float(den or 1) if float(den or 1) else 0
        rows.append(("frame rate", f"{fps:.2f} fps", "PASS" if 23 <= fps <= 60 else "FAIL"))
        w, h = int(v.get("width", 0)), int(v.get("height", 0))
        rows.append(("width", f"{w}x{h}", "PASS" if w <= 1920 else "FAIL"))
        rows.append(("aspect 9:16", f"{w / h:.4f}" if h else "?",
                     "PASS" if h and abs(w / h - 9 / 16) < 0.01 else "WARN (9:16 recommended)"))
        br = int(v.get("bit_rate") or 0)
        if br:
            rows.append(("video bitrate", f"{br / 1e6:.1f} Mbps", "PASS" if br <= 25e6 else "FAIL"))
    if not aus:
        rows.append(("audio stream", "none", "WARN"))
    else:
        a = aus[0]
        rows.append(("audio codec", a.get("codec_name"), "PASS" if a.get("codec_name") == "aac" else "FAIL"))
        sr = int(a.get("sample_rate") or 0)
        rows.append(("audio rate", f"{sr} Hz", "PASS" if 0 < sr <= 48000 else "FAIL"))
        ch = int(a.get("channels") or 0)
        rows.append(("audio channels", str(ch), "PASS" if 1 <= ch <= 2 else "FAIL"))
    boxes = top_boxes(path)
    order = [b[0] for b in boxes]
    if "moov" in order and "mdat" in order:
        front = order.index("moov") < order.index("mdat")
        rows.append(("moov atom", "at the front" if front else
                     "after mdat: post remuxes a temp copy with +faststart (source untouched)",
                     "PASS" if front else "WARN"))
    else:
        rows.append(("moov atom", f"top boxes: {order}", "FAIL"))
    if has_edit_list(path, boxes):
        rows.append(("edit list", "present (Meta asks for none; most ffmpeg MP4s have one; if "
                     "processing fails, remux with -use_editlist 0)", "WARN"))
    return rows, boxes


def print_table(title, rows):
    print(f"\n{title}")
    w1 = max(len(r[0]) for r in rows)
    w2 = min(max(len(str(r[1])) for r in rows), 72)
    print(f"  {'check'.ljust(w1)}  {'value'.ljust(w2)}  result")
    print(f"  {'-' * w1}  {'-' * w2}  ------")
    for name, val, res in rows:
        print(f"  {name.ljust(w1)}  {str(val).ljust(w2)}  {res}")


def run_check(args, tmpdir):
    """All local checks. Returns (failed, caption_text, cover_jpeg, moov_front)."""
    if not os.path.exists(args.video):
        api.die(f"Video not found: {args.video}")
    vrows, boxes = video_rows(args.video)
    order = [b[0] for b in boxes]
    moov_front = "moov" in order and "mdat" in order and order.index("moov") < order.index("mdat")
    text, err = read_caption(args.caption)
    crows = [("caption file", err, "FAIL")] if err else caption_rows(text)
    cover_jpeg, cvrows = (None, [])
    if args.cover:
        cover_jpeg, cvrows = prepare_cover(args.cover, tmpdir)
    print_table(f"VIDEO  {args.video}", vrows)
    print_table(f"CAPTION  {args.caption}", crows)
    if cvrows:
        print_table(f"COVER  {args.cover}", cvrows)
    failed = [r for r in vrows + crows + cvrows if r[2] == "FAIL"]
    print(f"\nRESULT: {'FAIL (' + str(len(failed)) + ' failing)' if failed else 'PASS'}")
    return failed, text, cover_jpeg, moov_front


# ---------------------------------------------------------------- API pieces

def account(env):
    return api.get(env["IG_USER_ID"], env["FB_PAGE_TOKEN"],
                   fields="username,name,followers_count,media_count")


def quota(env):
    q = api.get(f"{env['IG_USER_ID']}/content_publishing_limit", env["FB_PAGE_TOKEN"],
                fields="quota_usage,config")
    d = (q.get("data") or [{}])[0]
    total = (d.get("config") or {}).get("quota_total")
    used = d.get("quota_usage")
    return used, total


def container_status(cid, env):
    try:
        return api.get(cid, env["FB_PAGE_TOKEN"], fields="id,status_code,status,video_status")
    except api.GraphError:
        return api.get(cid, env["FB_PAGE_TOKEN"], fields="id,status_code,status")


def newest_media(env):
    d = api.get(f"{env['IG_USER_ID']}/media", env["FB_PAGE_TOKEN"],
                fields="id,permalink,timestamp,media_product_type", limit=1)
    return (d.get("data") or [{}])[0]


def build_params(args, caption):
    p = {"media_type": "REELS", "upload_type": "resumable", "caption": caption}
    if args.trial:
        p["trial_params"] = json.dumps(
            {"graduation_strategy": "MANUAL" if args.trial == "manual" else "SS_PERFORMANCE"})
    else:
        p["share_to_feed"] = "true" if args.share_to_feed == "yes" else "false"
    if args.cover_url:
        p["cover_url"] = args.cover_url
    elif args.thumb_offset is not None:
        p["thumb_offset"] = str(args.thumb_offset)
    if args.ai_label == "yes":
        p["is_ai_generated"] = "true"
    return p


def cover_plan(args):
    if args.cover_url:
        return f"cover_url {args.cover_url} (Instagram fetches it; must stay public until FINISHED)"
    if args.thumb_offset is not None:
        extra = f" (local --cover {args.cover} is NOT sent)" if args.cover else ""
        return f"frame at thumb_offset {args.thumb_offset} ms of the video{extra}"
    if args.cover:
        return (f"NONE SENDABLE: local {args.cover} has no upload path in the API. "
                "Pass --cover-url URL or --thumb-offset MS (--post refuses until one is given)")
    return "NOT CHOSEN: pass --cover-url URL or --thumb-offset MS (--post refuses until one is given)"


def upload(uri, path, env, cid, size):
    """Resumable upload of the local file to rupload, resuming from bytes_transferred."""
    offset = 0
    for attempt in range(4):
        with open(path, "rb") as f:
            f.seek(offset)
            print(f"  uploading {size - offset:,} bytes from offset {offset:,} ...")
            try:
                r = api.request("POST", uri, env["FB_PAGE_TOKEN"], data=f, timeout=1800,
                                headers={"offset": str(offset), "file_size": str(size),
                                         "Content-Length": str(size - offset),
                                         "Content-Type": "application/octet-stream"})
                if r.get("success"):
                    print(f"  upload: {r.get('message', 'ok')}")
                    return
                print(api.mask(f"  upload answer: {r}"))
            except api.GraphError as e:
                print(f"  upload error: {e}")
        time.sleep(5 * (attempt + 1))
        st = container_status(cid, env)
        up = ((st.get("video_status") or {}).get("uploading_phase") or {})
        offset = int(up.get("bytes_transferred") or 0)
        if up.get("status") == "complete" or offset >= size:
            print("  upload complete per container status")
            return
    api.die("Upload failed after 4 attempts. The container stays unpublished and expires in 24 h.")


def wait_finished(cid, env, poll, max_wait):
    start = time.time()
    while True:
        st = container_status(cid, env)
        code = st.get("status_code")
        print(f"  [{int(time.time() - start):4d} s] status_code={code}")
        if code == "FINISHED":
            return st
        if code in ("ERROR", "EXPIRED"):
            meaning = explain(st.get("status")) or ("not published within 24 h" if code == "EXPIRED" else "")
            api.die(f"Container {cid} {code}: {st.get('status')}  {meaning}")
        if code == "PUBLISHED":
            api.die(f"Container {cid} is already PUBLISHED.")
        if time.time() - start > max_wait:
            api.die(f"Still {code} after {max_wait} s. Check later: ig_publish.py status {cid}")
        time.sleep(poll)


def publish(cid, env):
    """media_publish once; never twice. Retries only while the container is still FINISHED."""
    token = env["FB_PAGE_TOKEN"]
    st = container_status(cid, env).get("status_code")
    if st == "PUBLISHED":
        print("Container already PUBLISHED; not publishing again.")
        return finish_report(newest_media(env).get("id"), env)
    if st != "FINISHED":
        api.die(f"Container {cid} is {st}, not FINISHED. Not publishing.")
    media_id = None
    for attempt in range(3):
        try:
            media_id = api.post(f"{env['IG_USER_ID']}/media_publish", token, {"creation_id": cid}).get("id")
            break
        except api.GraphError as e:
            print(f"  publish error: {e} {explain(e)}")
            time.sleep(15 * (attempt + 1))
            st = container_status(cid, env).get("status_code")
            if st == "PUBLISHED":
                print("  container is PUBLISHED after the error: the publish went through.")
                media_id = newest_media(env).get("id")
                break
            retriable = e.transient or e.subcode in (2207027, 2207001, 2207032)
            if st != "FINISHED" or not retriable or attempt == 2:
                api.die(f"Not published. Container {cid} is {st}.")
    finish_report(media_id, env)


def finish_report(media_id, env):
    if not media_id:
        api.die("Published, but the media id is unknown: check the profile in Chrome.")
    m = api.get(media_id, env["FB_PAGE_TOKEN"], fields="id,permalink,timestamp,media_product_type")
    print(f"\nPUBLISHED  media id {m.get('id')}  ({m.get('media_product_type')})")
    print(f"  permalink: {m.get('permalink')}")
    print(f"  timestamp: {m.get('timestamp')} (UTC)")


# ---------------------------------------------------------------- commands

def cmd_check(args):
    with tempfile.TemporaryDirectory() as tmp:
        failed, *_ = run_check(args, tmp)
    sys.exit(1 if failed else 0)


def cmd_post(args):
    env = api.load_env()
    if args.cover_url and args.thumb_offset is not None:
        api.die("Give --cover-url or --thumb-offset, not both (cover_url wins in the API).")
    with tempfile.TemporaryDirectory() as tmp:
        failed, caption, cover_jpeg, moov_front = run_check(args, tmp)
        if failed:
            api.die("Fix the failing checks first.")
        acct = account(env)
        used, total = quota(env)
        size = os.path.getsize(args.video)
        sha = hashlib.sha256()
        with open(args.video, "rb") as f:
            for chunk in iter(lambda: f.read(8 * MB), b""):
                sha.update(chunk)
        lines = [l for l in caption.splitlines() if l.strip()]
        mode = "POST (publishes)" if args.post else ("STAGE ONLY (upload, no publish)"
                                                     if args.stage_only else "DRY RUN (nothing is sent)")
        print("\n" + "=" * 72)
        print(f"  {mode}")
        print("=" * 72)
        print(f"  account       @{acct.get('username')} ({acct.get('followers_count')} followers, "
              f"{acct.get('media_count')} posts)")
        if args.trial:
            strat = "MANUAL (Sourabh graduates it in the app)" if args.trial == "manual" else \
                "SS_PERFORMANCE (auto-graduates if it performs)"
            print(f"  type          TRIAL reel, non-followers only, graduation {strat}")
            print("  share to feed n/a for a trial reel (not sent)")
        else:
            print("  type          NORMAL reel (followers and Reels)")
            print(f"  share to feed {args.share_to_feed}")
        print(f"  file          {args.video}")
        print(f"                {size / MB:.1f} MB, sha256 {sha.hexdigest()[:16]}...")
        print(f"  upload        local file, resumable via rupload.facebook.com"
              f"{'' if moov_front else ' (temp +faststart remux first)'}")
        print(f"  caption       {len(caption)} chars; first line: {lines[0] if lines else ''}")
        print(f"                last line: {lines[-1][:90] if lines else ''}")
        print(f"  cover         {cover_plan(args)}")
        print(f"  AI label      {'ON (is_ai_generated=true)' if args.ai_label == 'yes' else 'off (default)'}")
        print(f"  quota         {used} of {total} used in the last 24 h "
              f"({(total or 0) - (used or 0)} left)")
        print("=" * 72)
        if not (args.post or args.stage_only):
            print("Dry run only. Nothing was sent.")
            return
        if args.cover_url is None and args.thumb_offset is None:
            api.die("Refusing: no sendable cover. Pass --cover-url URL or --thumb-offset MS.")
        if args.cover_url:
            try:
                req = urllib.request.Request(args.cover_url, headers={"User-Agent": "curl/8.7.1"})  # tmpfiles 403s HEAD/python UA
                with urllib.request.urlopen(req, timeout=30) as r:
                    ctype = r.headers.get("Content-Type", "")
                if "image/jpeg" not in ctype:
                    api.die(f"cover_url answers Content-Type '{ctype}', not image/jpeg.")
            except Exception as e:  # noqa: BLE001
                api.die(f"cover_url is not reachable: {e}")
        video = args.video
        if not moov_front:
            video = os.path.join(tmp, "faststart.mp4")
            print("Remuxing a temp copy with +faststart ...")
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", args.video, "-c", "copy",
                                "-movflags", "+faststart", video], capture_output=True, text=True)
            if r.returncode != 0:
                api.die(f"Remux failed: {r.stderr.strip()}")
            size = os.path.getsize(video)
        params = build_params(args, caption)
        print("Creating container ...")
        try:
            c = api.post(f"{env['IG_USER_ID']}/media", env["FB_PAGE_TOKEN"], params)
        except api.GraphError as e:
            api.die(f"Container create failed: {e} {explain(e)}")
        cid, uri = c.get("id"), c.get("uri") or f"{api.RUPLOAD}/{c.get('id')}"
        print(f"  container {cid}")
        upload(uri, video, env, cid, size)
        wait_finished(cid, env, args.poll_seconds, args.max_wait)
        print(f"Container {cid} is FINISHED (unpublished; expires in 24 h).")
        if args.stage_only:
            print(f"Publish later with: python3 scripts/ig_publish.py publish {cid} --post")
            return
        publish(cid, env)


def cmd_publish(args):
    env = api.load_env()
    st = container_status(args.container_id, env)
    print(f"container {args.container_id}: status_code={st.get('status_code')}")
    if not args.post:
        print("Dry run: add --post to publish this container. Nothing was sent.")
        return
    publish(args.container_id, env)


def cmd_status(args):
    env = api.load_env()
    st = container_status(args.container_id, env)
    for k in ("id", "status_code", "status"):
        print(f"{k:12} {st.get(k)}")
    if st.get("video_status"):
        print(f"{'video_status':12} {json.dumps(st['video_status'])}")
    m = explain(st.get("status"))
    if m:
        print(f"{'meaning':12} {m}")


def debug_token(token_key, env):
    tok = env.get(token_key)
    if not tok:
        return None
    try:
        return api.request("GET", f"{api.GRAPH}/debug_token", tok,
                           params={"input_token": tok}).get("data", {})
    except api.GraphError as e:
        return {"error": str(e)}


def cmd_whoami(args):
    env = api.load_env()
    a = account(env)
    used, total = quota(env)
    print(f"account     @{a.get('username')} ({a.get('name')}), IG user {env['IG_USER_ID']}")
    print(f"followers   {a.get('followers_count')}   posts {a.get('media_count')}")
    print(f"quota       {used} of {total} API posts used in the last 24 h")
    for key, label in (("FB_PAGE_TOKEN", "page token"), ("FB_USER_TOKEN", "user token")):
        d = debug_token(key, env)
        if not d:
            print(f"{label:11} not in .env.instagram")
            continue
        if "error" in d:
            print(f"{label:11} debug_token not readable: {d['error']}")
            continue
        exp, dax = d.get("expires_at"), d.get("data_access_expires_at")
        day = dt.datetime.fromtimestamp(exp).date() if exp else None
        dday = dt.datetime.fromtimestamp(dax).date() if dax else None
        deadline = min(x for x in (day, dday) if x) if (day or dday) else None
        left = (deadline - dt.date.today()).days if deadline else None
        warn = ("  RENEW SOON: docs/research/instagram-api-setup.md, Progress log"
                if left is not None and left < 21 else "")
        print(f"{label:11} is_valid={d.get('is_valid')}, token expires {day or 'never'}, "
              f"data access expires {dday or 'never'}"
              f"{f' ({left} days left)' if left is not None else ''}{warn}")
        if key == "FB_PAGE_TOKEN":
            print(f"            scopes: {', '.join(d.get('scopes', []))}")
    print(f"            (.env note: FB_USER_TOKEN_EXPIRES={env.get('FB_USER_TOKEN_EXPIRES')})")
    print("            (posting uses the Page token; the user token only matters for making a new Page token)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("video")
        p.add_argument("--caption", required=True, help="UTF-8 text file or the reel's publish.md")
        p.add_argument("--cover", help="local cover image (checked; PNG converted to JPEG)")

    p = sub.add_parser("check", help="local spec check, no network")
    common(p)
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("post", help="dry run by default; --post publishes")
    common(p)
    p.add_argument("--cover-url", help="public JPEG URL for the cover")
    p.add_argument("--thumb-offset", type=int, help="cover = video frame at this many ms")
    p.add_argument("--trial", choices=["manual", "auto"])
    p.add_argument("--share-to-feed", choices=["yes", "no"], default="yes")
    p.add_argument("--ai-label", choices=["yes", "no"], default="no",
                   help="is_ai_generated (Meta's AI info label); default off")
    p.add_argument("--poll-seconds", type=int, default=60)
    p.add_argument("--max-wait", type=int, default=1200, help="seconds to wait for FINISHED")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--stage-only", action="store_true", help="create, upload, wait for FINISHED; no publish")
    g.add_argument("--post", action="store_true", help="publish. Only on Sourabh's own go.")
    p.set_defaults(func=cmd_post)

    p = sub.add_parser("publish", help="publish a FINISHED container (needs --post)")
    p.add_argument("container_id")
    p.add_argument("--post", action="store_true")
    p.set_defaults(func=cmd_publish)

    p = sub.add_parser("status", help="container status")
    p.add_argument("container_id")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("whoami", help="account, quota, token check")
    p.set_defaults(func=cmd_whoami)

    args = ap.parse_args()
    try:
        args.func(args)
    except api.GraphError as e:
        api.die(f"API error: {e} {explain(e)}")


if __name__ == "__main__":
    main()
