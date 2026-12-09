#!/usr/bin/env python3
"""Reel 14 Darwaza r14i (CUT-R14I-BRIEF.md, plan CUT-R14I-PLAN.md): the opening trimmed by 479 frames (15.97 s).

Kept r14h frames: [0,500) [528,553) [881,1235) [1276,1306) [1327,1496) [1557,end).
Stream copied (r14h packets, closed-GOP IDR edges): [0,396), [881,1235), [1581,end).
Re-encoded (only their own GOPs, x264 as the master): shoes [396,500)+[528,553); jet [1276,1306); airport [1327,1405);
chair [1405,1496)+[1557,1581).
Push match: two cuts sit inside a held drawing under the slow push (shoes f499 > f528, chair f1495 > f1557). The frames
before each cut get an eased extra zoom about the push's own centre (ECC registration on the same drawing), so the last
kept frame lands on the next kept frame's framing (shoes ramp f464-499, chair ramp f1405-1495). Frames after the cuts
are untouched.
Sound: sound/r14/reel-r14i.wav (sound/r14/mix_r14i.py), AAC 256k 48 kHz as build_r13.py.

Run (from projects/reel14-darwaza): ../../.venv-parler/bin/python video/r14/cut_r14i.py
"""
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
import shot_splice as S  # noqa: E402

FPS = 30
MASTER = HERE / "darwaza-r14h.mp4"
OUT = HERE / "darwaza-r14i.mp4"
WAV = PRJ / "sound/r14/reel-r14i.wav"
TMP = HERE / "work" / "cut-r14i"
W, H = 1080, 1920
KEEP = [(0, 500), (528, 553), (881, 1235), (1276, 1306), (1327, 1496), (1557, None)]
REMOVED = 479
CHUNKS = [("E1", [(396, 500), (528, 553)]), ("E2", [(1276, 1306)]), ("E3", [(1327, 1405)]),
          ("E4", [(1405, 1496), (1557, 1581)])]
COPY_SPLIT = [396, 553, 881, 1235, 1581]            # segment muxer: seg0 [0,396) seg3 [881,1235) seg5 [1581,end)
RAMPS = [dict(name="shoes", ref=(499, 527), last=499, nxt=528, k0=464),
         dict(name="chair", ref=(1495, 1556), last=1495, nxt=1557, k0=1405)]


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def new_of(old):
    n = 0
    for a, b in KEEP:
        b = b if b is not None else 10 ** 9
        if a <= old < b:
            return n + old - a
        n += b - a
    return None


def decode_range(src, frames):
    """{f: HxWx3 uint8} for the wanted master frames (one sequential pass)"""
    want, out, f = set(frames), {}, 0
    dec = S.decoder(src, W, H)
    top = max(want)
    while f <= top:
        b = S.read(dec, W, H)
        if b is None:
            break
        if f in want:
            out[f] = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        f += 1
    dec.kill()
    return out


def ecc_scale(a, b):
    """W with b(x) ~ a(W x): W = [[s, 0, tx], [0, s, ty]] (push = zoom about c = t / (1 - s))"""
    ga = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    gb = cv2.cvtColor(b, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    Wm = np.eye(2, 3, dtype=np.float32)
    cc, Wm = cv2.findTransformECC(gb, ga, Wm, cv2.MOTION_AFFINE,
                                  (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), None, 5)
    return float(cc), Wm


def zoom(img, s, c):
    Wm = np.array([[s, 0, (1 - s) * c[0]], [0, s, (1 - s) * c[1]]], np.float32)
    return cv2.warpAffine(img, Wm, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)


def main():
    if OUT.exists():
        raise SystemExit(f"{OUT} exists: new name per render")
    TMP.mkdir(parents=True, exist_ok=True)
    for f in TMP.glob("*"):
        f.unlink()
    mi = S.info(MASTER)
    pk = S.vpackets(MASTER)
    keys, _, closed = S.keyframes(pk)
    assert closed and all(k in keys for k in COPY_SPLIT), "copy edges must be closed-GOP keyframes"
    need = sorted({f for _, rr in CHUNKS for a, b in rr for f in range(a, b)} | {f for r in RAMPS for f in r["ref"]})
    fr = decode_range(MASTER, need)

    # push match
    log = {}
    for r in RAMPS:
        cc, Wm = ecc_scale(fr[r["ref"][0]], fr[r["ref"][1]])
        s_ref = float((Wm[0, 0] + Wm[1, 1]) / 2)
        c = (float(Wm[0, 2]) / (1 - s_ref), float(Wm[1, 2]) / (1 - s_ref))
        n_ref = r["ref"][1] - r["ref"][0]
        s_tot = s_ref ** ((r["nxt"] - r["last"]) / n_ref)          # the push across the removed frames (+1)
        span = r["last"] - r["k0"]
        for k in range(r["k0"], r["last"] + 1):
            x = (k - r["k0"]) / span
            u = 3 * x * x - 2 * x ** 3                             # smoothstep: no extra speed at either end
            fr[k] = zoom(fr[k], 1 - u * (1 - s_tot), c)
        cc2, W2 = ecc_scale(fr[r["last"]], fr[r["nxt"]] if r["nxt"] in fr else fr[r["ref"][1]])
        log[r["name"]] = dict(ecc=round(cc, 5), push_scale_over_ref=round(s_ref, 5), centre_px=[round(c[0]), round(c[1])],
                              extra_zoom_pct=round((1 / s_tot - 1) * 100, 2), ramp_frames=[r["k0"], r["last"]],
                              residual_scale_after=round(float((W2[0, 0] + W2[1, 1]) / 2), 5),
                              residual_shift_px=[round(float(W2[0, 2]), 2), round(float(W2[1, 2]), 2)])
    print(json.dumps(log, indent=1), flush=True)

    # encode the chunks
    tb = mi["tb"].split("/")[1]
    chunk_files = {}
    for name, rr in CHUNKS:
        dst = TMP / f"{name}.mp4"
        enc = S.encoder(dst, W, H, ["-video_track_timescale", tb])
        for a, b in rr:
            for f in range(a, b):
                enc.stdin.write(fr[f].tobytes())
        enc.stdin.close(); enc.wait()
        if S.info(dst)["extradata"] != mi["extradata"]:
            raise SystemExit(f"{name}: SPS/PPS differ from the master's")
        chunk_files[name] = dst
    run(["ffmpeg", "-v", "error", "-y", "-i", MASTER, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
         ",".join(map(str, COPY_SPLIT)), "-segment_format", "mp4", "-reset_timestamps", "1", TMP / "seg%d.mp4"])
    parts = [TMP / "seg0.mp4", chunk_files["E1"], TMP / "seg3.mp4", chunk_files["E2"], chunk_files["E3"],
             chunk_files["E4"], TMP / "seg5.mp4"]
    (TMP / "concat.txt").write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", TMP / "concat.txt",
         "-i", WAV, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
         "-video_track_timescale", tb, "-movflags", "+faststart", OUT])
    json.dump(dict(push=log), open(HERE / "r14i-push.json", "w"), indent=1)
    print("built", OUT)


if __name__ == "__main__":
    main()
