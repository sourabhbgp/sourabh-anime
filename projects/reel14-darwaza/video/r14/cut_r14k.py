#!/usr/bin/env python3
"""Reel 14 Darwaza r14k (CUT-R14K-BRIEF.md): scene 6's hook echo restored. Base: darwaza-r14j.mp4 (everything else).

His note on r14j: "In scene 6 her falling is missing. I wanted her to fall." r14i's echo (r14i frames 1664-1748, 85
frames, 2.83 s: the ring, her "aa rahi hoon", her run and fall, her cry, then r14i's own cut outside to the boys) goes
back in at r14j frame 1635 (the cut from the S5 wide (age 68) to the boys). r14j's substitute thud goes (sound).

r14k frames: [0, 1635) = r14j [0, 1635); [1635, 1720) = r14i [1664, 1749); [1720, end) = r14j [1635, end).
Picture: r14j packets stream copied before and after (r14j keyframes 1635 and 1712 are closed-GOP IDRs: 1635 opens the
boys' GOP), r14i packets for the echo's first two GOPs (r14i IDRs at 1664, 1700, 1725). Only r14i [1725, 1749) (24
frames, the echo's tail GOP runs on past the cut) is re-encoded (x264 as the master). Sound: sound/r14/reel-r14k.wav
(sound/r14/mix_r14k.py), AAC 256k 48 kHz as r14j.

Run (from projects/reel14-darwaza): ../../.venv-parler/bin/python video/r14/cut_r14k.py
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
import shot_splice as S  # noqa: E402

FPS = 30
BASE = HERE / "darwaza-r14j.mp4"
DONOR = HERE / "darwaza-r14i.mp4"
OUT = HERE / "darwaza-r14k.mp4"
WAV = PRJ / "sound/r14/reel-r14k.wav"
TMP = HERE / "work" / "cut-r14k"
W, H = 1080, 1920
AT = 1635                       # r14j frame: the echo goes in before it
ECHO = (1664, 1749)             # r14i frames
ADDED = ECHO[1] - ECHO[0]       # 85
DONOR_COPY = (1664, 1725)       # r14i packets, stream copied
DONOR_ENC = (1725, 1749)        # r14i frames re-encoded (one closed GOP)


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def nframes(p):
    return int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                    "stream=nb_read_packets", "-of", "csv=p=0", p]).strip())


def main():
    if OUT.exists():
        raise SystemExit(f"{OUT} exists: new name per render")
    TMP.mkdir(parents=True, exist_ok=True)
    for f in TMP.glob("*"):
        f.unlink()
    bi, di = S.info(BASE), S.info(DONOR)
    assert bi["extradata"] == di["extradata"] and bi["tb"] == di["tb"], "r14j and r14i must share SPS/PPS and timebase"
    tb = bi["tb"].split("/")[1]
    kb, _, cb = S.keyframes(S.vpackets(BASE))
    kd, _, cd = S.keyframes(S.vpackets(DONOR))
    assert cb and cd and AT in kb and DONOR_COPY[0] in kd and DONOR_COPY[1] in kd, (kb, kd)
    nb = nframes(BASE)

    # the r14i echo tail GOP, re-encoded from the decoded r14i frames
    enc_p = TMP / "E1.mp4"
    dec = S.decoder(DONOR, W, H)
    enc = S.encoder(enc_p, W, H, ["-video_track_timescale", tb])
    for f in range(DONOR_ENC[1]):
        b = S.read(dec, W, H)
        if f >= DONOR_ENC[0]:
            enc.stdin.write(b)
    dec.kill(); enc.stdin.close(); enc.wait()
    if S.info(enc_p)["extradata"] != bi["extradata"]:
        raise SystemExit("E1: SPS/PPS differ from the master's")

    run(["ffmpeg", "-v", "error", "-y", "-i", BASE, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
         str(AT), "-segment_format", "mp4", "-reset_timestamps", "1", TMP / "j%d.mp4"])
    run(["ffmpeg", "-v", "error", "-y", "-i", DONOR, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
         f"{DONOR_COPY[0]},{DONOR_COPY[1]}", "-segment_format", "mp4", "-reset_timestamps", "1", TMP / "i%d.mp4"])
    for p in TMP.glob("i*.mp4"):
        if p.name != "i1.mp4":
            p.unlink()
    parts = [TMP / "j0.mp4", TMP / "i1.mp4", enc_p, TMP / "j1.mp4"]
    nfr = [nframes(p) for p in parts]
    assert nfr == [AT, DONOR_COPY[1] - DONOR_COPY[0], DONOR_ENC[1] - DONOR_ENC[0], nb - AT], nfr
    # each part's exact length pinned in the list, so no timestamp drifts (cut_r14j.py)
    (TMP / "concat.txt").write_text("".join(f"file '{p.resolve()}'\nduration {n / FPS:.6f}\n" for p, n in zip(parts, nfr)))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", TMP / "concat.txt",
         "-i", WAV, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
         "-video_track_timescale", tb, "-movflags", "+faststart", OUT])
    print("built", OUT, sum(nfr), "frames")


if __name__ == "__main__":
    main()
