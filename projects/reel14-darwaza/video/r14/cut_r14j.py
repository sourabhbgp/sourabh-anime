#!/usr/bin/env python3
"""Reel 14 Darwaza r14j (CUT-R14J-BRIEF.md): scenes 5 to 10 trimmed by 422 frames (14.07 s). Base: darwaza-r14i.mp4.

Kept r14i frames: [0,1575) [1592,1652) [1749,1947) [2060,2153) [2255,2538) [2553,3146) [3197,3272) [3287,4093)
[4105,end). What goes:
  S5 "next evening" wide 3.0 > 2.0 s, the whole age change kept: head 1575-1591 and tail 1652-1663
  S6 the hook echo inside, whole (1664-1748): scene 6 opens on the boys (1749)
  S7 her close after "Beta...?": the frames under "Abhi toh daanta bhi nahi... ungli kyun hata li?" (1947-2059);
     the close comes in at 2060, mouth closed (from 2046 on), 1.3 s of it + the wide's 0.4 s after "Beta...?"
  S8 the polish, whole (2153-2254, with the soft cut into SET): LIFT cuts straight to SET (2255, the pair on the tile)
  S8 her alone at the gate 2.0 > 1.5 s: head 2538-2552
  S9 corridor 1.8 > 1.0 s: tail 3146-3170; S10 opening wide, whole (3171-3196): the corridor cuts to the switch
  S10 him at the bell 2.0 > 1.5 s: tail 3272-3286
  S10 the switch, his hand falls 1.6 > 1.2 s: tail 4093-4104 (the button alone)
Every cut is between two different shots (no cut inside a held drawing under a push: no push match needed).
Stream copied (r14i packets, closed-GOP IDR edges): [0,1575) [1826,1947) [2099,2153) [2333,2538) [2599,3116)
[3197,3227) [3287,4057) [4105,end). Re-encoded (their GOPs only, x264 as the master): E1 [1592,1652)+[1749,1826),
E2 [2060,2099), E3 [2255,2333), E4 [2553,2599), E5 [3116,3146), E6 [3227,3272), E7 [4057,4093).
Sound: sound/r14/reel-r14j.wav (sound/r14/mix_r14j.py), AAC 256k 48 kHz as r14i.

Run (from projects/reel14-darwaza): ../../.venv-parler/bin/python video/r14/cut_r14j.py
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
import shot_splice as S  # noqa: E402

FPS = 30
MASTER = HERE / "darwaza-r14i.mp4"
OUT = HERE / "darwaza-r14j.mp4"
WAV = PRJ / "sound/r14/reel-r14j.wav"
TMP = HERE / "work" / "cut-r14j"
W, H = 1080, 1920
KEEP = [(0, 1575), (1592, 1652), (1749, 1947), (2060, 2153), (2255, 2538), (2553, 3146), (3197, 3272), (3287, 4093),
        (4105, None)]
REMOVED = 422
CHUNKS = [("E1", [(1592, 1652), (1749, 1826)]), ("E2", [(2060, 2099)]), ("E3", [(2255, 2333)]), ("E4", [(2553, 2599)]),
          ("E5", [(3116, 3146)]), ("E6", [(3227, 3272)]), ("E7", [(4057, 4093)])]
COPY_SPLIT = [1575, 1826, 1947, 2099, 2153, 2333, 2538, 2599, 3116, 3197, 3227, 3287, 4057, 4105]
COPIED = [(0, 1575), (1826, 1947), (2099, 2153), (2333, 2538), (2599, 3116), (3197, 3227), (3287, 4057), (4105, 10 ** 9)]
ORDER = ["seg0", "E1", "seg2", "E2", "seg4", "E3", "seg6", "E4", "seg8", "E5", "seg10", "E6", "seg12", "E7", "seg14"]


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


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
    # kept frames add up
    nf = len(pk)
    kept = sum((b if b is not None else nf) - a for a, b in KEEP)
    assert kept == nf - REMOVED, kept
    assert sum(b - a for _, rr in CHUNKS for a, b in rr) + sum(min(b, nf) - a for a, b in COPIED) == kept

    # encode the chunks while decoding the master once, in order (no frames held in memory)
    tb = mi["tb"].split("/")[1]
    want = {}
    for name, rr in CHUNKS:
        for a, b in rr:
            for f in range(a, b):
                want[f] = name
    last = {name: max(b for _, b in rr) - 1 for name, rr in CHUNKS}
    encs, files = {}, {}
    dec = S.decoder(MASTER, W, H)
    top = max(want)
    for f in range(top + 1):
        b = S.read(dec, W, H)
        if b is None:
            raise SystemExit(f"master ended at {f}")
        name = want.get(f)
        if name is None:
            continue
        if name not in encs:
            files[name] = TMP / f"{name}.mp4"
            encs[name] = S.encoder(files[name], W, H, ["-video_track_timescale", tb])
        encs[name].stdin.write(b)
        if f == last[name]:
            encs[name].stdin.close(); encs[name].wait()
    dec.kill()
    for name, p in files.items():
        if S.info(p)["extradata"] != mi["extradata"]:
            raise SystemExit(f"{name}: SPS/PPS differ from the master's")
    run(["ffmpeg", "-v", "error", "-y", "-i", MASTER, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
         ",".join(map(str, COPY_SPLIT)), "-segment_format", "mp4", "-reset_timestamps", "1", TMP / "seg%d.mp4"])
    parts = [files[x] if x in files else TMP / f"{x}.mp4" for x in ORDER]
    # each part's exact length in the list: a segment's container duration can come out a few ticks short
    # (seg8: 507 of 512 on its last packet), which would shift every later timestamp
    nfr = [int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                    "stream=nb_read_packets", "-of", "csv=p=0", p]).strip()) for p in parts]
    assert sum(nfr) == nf - REMOVED, nfr
    (TMP / "concat.txt").write_text("".join(f"file '{p.resolve()}'\nduration {n / FPS:.6f}\n" for p, n in zip(parts, nfr)))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", TMP / "concat.txt",
         "-i", WAV, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
         "-video_track_timescale", tb, "-movflags", "+faststart", OUT])
    print("built", OUT)


if __name__ == "__main__":
    main()
