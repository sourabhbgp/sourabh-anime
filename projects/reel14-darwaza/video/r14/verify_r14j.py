#!/usr/bin/env python3
"""Verify r14j against r14i (CUT-R14J-BRIEF.md) and draw the cut strip.

Picture: every new frame maps to one r14i frame (KEEP). In the stream-copied ranges the video packets must be
bit-identical and the decoded frames pixel-identical. Re-encoded frames: mean abs difference to their r14i frame
(codec only: no frame is altered).
Sound: the 24-bit mix (sound/r14/reel-r14j.json: r14i's own samples outside the join windows), and decoded AAC of
r14j vs r14i before scene 5's first join and after the last one (shifted 422 frames).
Strip: reviews/r14/r14j-cuts.png, one row per new cut, every frame from 6 before to 12 after.
Run (from projects/reel14-darwaza): ../../.venv-parler/bin/python video/r14/verify_r14j.py
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent.parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import shot_splice as S  # noqa: E402
from cut_r14j import KEEP, MASTER, OUT, COPIED, REMOVED, W, H  # noqa: E402

FPS, SR = 30, 48000
SND = json.load(open(PRJ / "sound/r14/reel-r14j.json"))
P0, P1 = SND["copied_new_s"]


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def old_of_new(nf_m):
    m = []
    for a, b in KEEP:
        m += list(range(a, b if b is not None else nf_m))
    return m


def picture():
    mp, np_ = S.vpackets(MASTER), S.vpackets(OUT)
    nf_m, nf_n = len(mp), len(np_)
    om = old_of_new(nf_m)
    fails = []
    if nf_n != nf_m - REMOVED or len(om) != nf_n:
        fails.append(f"frame count {nf_n}, expected {nf_m - REMOVED}")
    step = int(S.info(MASTER)["tb"].split("/")[1]) // FPS
    mpk = {p[0] // step: p[3:] for p in mp}
    npk = {p[0] // step: p[3:] for p in np_}
    copied_new = [n for n, o in enumerate(om) if any(a <= o < b for a, b in COPIED)]
    pk_bad = [n for n in copied_new if npk.get(n) != mpk.get(om[n])]
    if pk_bad:
        fails.append(f"{len(pk_bad)} stream-copied packets differ: {pk_bad[:20]}")
    dm, dn = S.decoder(MASTER, W, H), S.decoder(OUT, W, H)
    f_m, cur = -1, None
    bad, reenc = [], {}
    for n, o in enumerate(om):
        y = S.read(dn, W, H)
        while f_m < o:
            cur = S.read(dm, W, H); f_m += 1
        if y is None:
            fails.append(f"new file ends early at {n}"); break
        if any(a <= o < b for a, b in COPIED):
            if y != cur:
                bad.append(n)
        else:
            reenc[n] = (o, round(float(np.abs(np.frombuffer(y, np.uint8).astype(np.int16)
                                              - np.frombuffer(cur, np.uint8)).mean()), 2))
    if S.read(dn, W, H) is not None:
        fails.append("the new file has extra frames")
    dm.kill(); dn.kill()
    if bad:
        fails.append(f"{len(bad)} decoded frames differ in the copied ranges: {bad[:20]}")
    codec = [d for o, d in reenc.values()]
    if max(codec) > 4.0:
        fails.append(f"a re-encoded frame differs by more than codec noise: {max(codec)}")
    return dict(frames_master=nf_m, frames_new=nf_n, copied_frames_compared=len(copied_new),
                copied_packets_not_identical=len(pk_bad), copied_decoded_differ=len(bad),
                reencoded_frames=len(reenc), reencoded_mean_abs_codec=[round(float(np.mean(codec)), 2), round(float(np.max(codec)), 2)],
                dur_new=float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT]).strip()),
                fails=fails)


def dec_audio(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-f", "f32le", "-ac", "2", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def audio():
    a, b = dec_audio(MASTER), dec_audio(OUT)
    sh = REMOVED * SR // FPS
    def rel(x, y):
        e = float(np.sqrt(np.mean((x - y) ** 2)))
        return "identical" if e == 0 else round(float(20 * np.log10(e / np.sqrt(np.mean(y ** 2)))), 1)
    pre = rel(b[SR:int((P0 - 1) * SR)], a[SR:int((P0 - 1) * SR)])
    j = int((P1 + 1) * SR); n = min(len(a) - sh, len(b)) - SR
    post = rel(b[j:n], a[j + sh:n + sh])
    return dict(aac_before_vs_r14i_db=pre, aac_after_vs_r14i_shifted_db=post)


def lufs(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null",
                        "-"], capture_output=True, text=True).stderr
    t = r[r.rfind("Summary:"):]
    return dict(lufs=float(t.split("I:")[1].split("LUFS")[0]), true_peak_dbtp=float(t.split("Peak:")[1].split("dBFS")[0]),
                lra=float(t.split("LRA:")[1].split("LU")[0]))


NAMES = ["C1 S5 phone insert > next-evening wide (head trimmed)", "C2 S5 wide (age 68) > S6 boys at the bell (echo gone)",
         "C3 S7 wide after 'Beta...?' > her close, mouth closed", "C4 S8 LIFT (pair from the trunk) > SET (pair on the tile)",
         "C5 S8 boys run off > her alone at the gate (head trimmed)", "C6 S9 corridor (1.0 s) > S10 finger on the switch",
         "C7 S10 him at the bell (tail trimmed) > her rising", "C8 S10 switch, hand gone (tail trimmed) > the bow wide"]


def cuts():
    n, out = 0, []
    for k, (a, b) in enumerate(KEEP):
        if k:
            out.append(n)
        n += (b if b is not None else 4580) - a
    return out


def strip():
    tw, th = 135, 240
    cs = cuts()
    picks = sorted({f for c in cs for f in range(c - 6, c + 13)})
    frames = {}
    for chunk in [picks[i:i + 60] for i in range(0, len(picks), 60)]:
        sel = "+".join(f"eq(n\\,{f})" for f in chunk)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT), "-vf", f"select='{sel}',scale={tw}:{th}",
                              "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        for f, x in zip(chunk, np.frombuffer(raw, np.uint8).reshape(-1, th, tw, 3)):
            frames[f] = x
    om = old_of_new(4580)
    gap, lab = 3, 30
    sheet = Image.new("RGB", (19 * (tw + gap), len(cs) * (th + lab)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for r, (c, name) in enumerate(zip(cs, NAMES)):
        y = r * (th + lab)
        d.text((4, y + 2), f"{name}  (new f{c} = {c / FPS:.2f} s)", fill=(255, 220, 90))
        for i, f in enumerate(range(c - 6, c + 13)):
            x = i * (tw + gap)
            sheet.paste(Image.fromarray(frames[f]), (x, y + lab))
            d.text((x + 3, y + lab + 3), f"{f}<{om[f]}", fill=(255, 90, 90) if f == c else (240, 240, 240))
    dst = PRJ / "reviews/r14/r14j-cuts.png"
    sheet.save(dst)
    return dst


def main():
    v = picture(); print(json.dumps(v, indent=1), flush=True)
    a = audio(); lu = lufs(OUT); lm = lufs(MASTER)
    st = strip()
    pc = SND["pcm_proof"]
    copied_ok = all(s["max_abs_int24"] == 0 for s in SND["copied_spans_vs_r14i_shifted"])
    ok = not v["fails"] and pc["max_abs_diff_before_int24"] == 0 and pc["max_abs_diff_after_shifted_int24"] == 0 \
        and copied_ok and lu["true_peak_dbtp"] < -1.0
    rep = HERE / "SPLICE-r14j-cut.md"
    wins = ", ".join(f"{w['new_s'][0]:.2f}-{w['new_s'][1]:.2f}" for w in SND["new_mix_windows"])
    edges = [e for w in SND["new_mix_windows"] for e in w["edge_new_vs_copied_db"]]
    rep.write_text(f"""# Cut r14j: scenes 5 to 10 trimmed by {REMOVED} frames: {'PASS' if ok else 'FAIL'}

- master `video/r14/darwaza-r14i.mp4` ({v['frames_master']} frames), new `video/r14/darwaza-r14j.mp4` ({v['frames_new']} frames, {v['dur_new']:.3f} s)
- kept r14i frames: {', '.join(f'[{a}, {b if b else "end"})' for a, b in KEEP)}
- picture, stream-copied ranges (r14i {', '.join(f'[{a}, {b if b < 10 ** 8 else "end"})' for a, b in COPIED)}): {v['copied_frames_compared']} frames.
  Video packets not bit-identical: **{v['copied_packets_not_identical']}**; decoded frames that differ: **{v['copied_decoded_differ']}**.
- re-encoded frames: {v['reencoded_frames']} (the 7 GOPs a cut runs through; no frame altered). Codec only, mean / max of
  per-frame mean abs difference to the r14i frame: {v['reencoded_mean_abs_codec']}.
- sound `sound/r14/reel-r14j.wav` (`sound/r14/mix_r14j.py`, `reel-r14j.json`): PCM proof (24-bit ints) before {P0} s
  max abs diff **{pc['max_abs_diff_before_int24']}**, after {P1} s vs r14i shifted by {REMOVED} frames **{pc['max_abs_diff_after_shifted_int24']}**;
  in between, r14i's own samples (shifted) everywhere except {SND['new_mix_seconds']} s of join windows ({wins}):
  copied spans max abs diff {max(s['max_abs_int24'] for s in SND['copied_spans_vs_r14i_shifted'])}; window edges new vs copied
  {max(edges)} dB at worst. The mix chain on the old stems reproduces r14i to {SND['chain_old_vs_r14i_db']} dB over the span
  (one 0.3 s spot at r14i 77.0 s, an r14h blend edge, is the only place it does not; it sits inside a window).
- the r14i stems were 1.9 s late after r14i 112.59 s (r14g's cut never reached them): fixed in mix_r14j.py first.
- AAC (256k): decoded r14j vs decoded r14i, before {P0 - 1:.0f} s: {a['aac_before_vs_r14i_db']}; after {P1 + 1:.1f} s (shifted):
  {a['aac_after_vs_r14i_shifted_db']} dB (codec noise; frames re-aligned by the cut).
- loudness: mp4 {lu['lufs']} LUFS, true peak {lu['true_peak_dbtp']} dBTP, LRA {lu['lra']} LU (r14i mp4 {lm['lufs']} / {lm['true_peak_dbtp']})
- strip: `{st.relative_to(PRJ)}` (one row per new cut, 6 frames before to 12 after; label new<r14i frame)
{chr(10).join('- FAIL: ' + x for x in v['fails'])}
""")
    print(rep.read_text())
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
