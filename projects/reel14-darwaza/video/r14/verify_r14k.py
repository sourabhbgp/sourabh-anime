#!/usr/bin/env python3
"""Verify r14k (CUT-R14K-BRIEF.md) against r14j (everything but the echo) and r14i (the echo); draw the join strip.

Picture: r14k [0, 1635) = r14j [0, 1635); [1635, 1720) = r14i [1664, 1749); [1720, end) = r14j [1635, end).
Video packets must be bit-identical (by display index) and decoded frames pixel-identical everywhere except r14i
[1725, 1749) (the re-encoded tail GOP of the echo: codec noise only, vs its r14i frame).
Sound: sound/r14/reel-r14k.json (PCM proof), decoded AAC of r14k vs r14j before the join window and after it (shifted).
Strip: reviews/r14/r14k-cuts.png, the two joins, every frame from 6 before to 12 after.
Run (from projects/reel14-darwaza): ../../.venv-parler/bin/python video/r14/verify_r14k.py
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
from cut_r14k import BASE, DONOR, OUT, AT, ECHO, ADDED, DONOR_ENC, W, H  # noqa: E402

FPS, SR = 30, 48000
SND = json.load(open(PRJ / "sound/r14/reel-r14k.json"))


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def src(n):
    if n < AT:
        return "j", n
    if n < AT + ADDED:
        return "i", ECHO[0] + n - AT
    return "j", n - ADDED


def picture():
    jp, ip, kp = S.vpackets(BASE), S.vpackets(DONOR), S.vpackets(OUT)
    step = int(S.info(BASE)["tb"].split("/")[1]) // FPS
    pk = {"j": {p[0] // step: p[3:] for p in jp}, "i": {p[0] // step: p[3:] for p in ip}}
    kk = {p[0] // step: p[3:] for p in kp}
    nk = len(kp)
    fails = []
    if nk != len(jp) + ADDED:
        fails.append(f"frame count {nk}, expected {len(jp) + ADDED}")
    enc = lambda n: src(n)[0] == "i" and DONOR_ENC[0] <= src(n)[1] < DONOR_ENC[1]   # noqa: E731
    pk_bad = [n for n in range(nk) if not enc(n) and kk.get(n) != pk[src(n)[0]].get(src(n)[1])]
    if pk_bad:
        fails.append(f"{len(pk_bad)} copied packets differ: {pk_bad[:20]}")
    dj, di, dk = S.decoder(BASE, W, H), S.decoder(DONOR, W, H), S.decoder(OUT, W, H)
    pos, cur = {"j": -1, "i": -1}, {}
    decs = {"j": dj, "i": di}
    bad, codec = [], []
    for n in range(nk):
        y = S.read(dk, W, H)
        s, f = src(n)
        if s == "i" and f >= ECHO[1]:
            continue
        while pos[s] < f:
            cur[s] = S.read(decs[s], W, H); pos[s] += 1
        if y is None:
            fails.append(f"r14k ends early at {n}"); break
        if enc(n):
            codec.append(float(np.abs(np.frombuffer(y, np.uint8).astype(np.int16) - np.frombuffer(cur[s], np.uint8)).mean()))
        elif y != cur[s]:
            bad.append(n)
    if S.read(dk, W, H) is not None:
        fails.append("r14k has extra frames")
    for d in (dj, di, dk):
        d.kill()
    if bad:
        fails.append(f"{len(bad)} decoded frames differ outside the re-encoded GOP: {bad[:20]}")
    if max(codec) > 4.0:
        fails.append(f"a re-encoded frame differs by more than codec noise: {max(codec)}")
    return dict(frames_r14j=len(jp), frames_r14k=nk, packets_not_identical=len(pk_bad), decoded_differ=len(bad),
                frames_from_r14j=nk - ADDED, frames_from_r14i=ADDED, reencoded=len(codec),
                reencoded_mean_abs_codec=[round(float(np.mean(codec)), 2), round(float(np.max(codec)), 2)],
                dur=float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT]).strip()),
                fails=fails)


def dec_audio(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-f", "f32le", "-ac", "2", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def rel(x, y):
    e = float(np.sqrt(np.mean((x - y) ** 2)))
    return "identical" if e == 0 else round(float(20 * np.log10(e / np.sqrt(np.mean(y ** 2)))), 1)


def audio():
    j, i, k = dec_audio(BASE), dec_audio(DONOR), dec_audio(OUT)
    sh = ADDED * SR // FPS
    wa, wb = SND["window_new_s"]
    pre = rel(k[SR:int((wa - 1) * SR)], j[SR:int((wa - 1) * SR)])
    a0 = int((SND["copied"]["r14j_vs_r14k_identical_after_s"] + 1) * SR); n = min(len(j) + sh, len(k)) - SR
    post = rel(k[a0:n], j[a0 - sh:n - sh])
    s29 = 29 * SR // FPS
    e0, e1 = int((wb + 0.5) * SR), int((AT + ADDED) / FPS * SR + SR)
    echo = rel(k[e0:e1], i[e0 + s29:e1 + s29])
    return dict(aac_before_vs_r14j_db=pre, aac_after_vs_r14j_shifted_db=post, aac_echo_vs_r14i_shifted_db=echo)


def lufs(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null",
                        "-"], capture_output=True, text=True).stderr
    t = r[r.rfind("Summary:"):]
    return dict(lufs=float(t.split("I:")[1].split("LUFS")[0]), true_peak_dbtp=float(t.split("Peak:")[1].split("dBFS")[0]),
                lra=float(t.split("LRA:")[1].split("LU")[0]))


JOINS = [(AT, "J1 S5 wide (age 68) > the hook echo (r14i's own cut; ring pre-laps 2 f)"),
         (AT + ADDED, "J2 the echo (her fall, her cry) > the boys outside (r14i's own cut, its thud)")]


def strip():
    tw, th = 135, 240
    picks = sorted({f for c, _ in JOINS for f in range(c - 6, c + 13)})
    sel = "+".join(f"eq(n\\,{f})" for f in picks)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT), "-vf", f"select='{sel}',scale={tw}:{th}",
                          "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    frames = dict(zip(picks, np.frombuffer(raw, np.uint8).reshape(-1, th, tw, 3)))
    gap, lab = 3, 30
    sheet = Image.new("RGB", (19 * (tw + gap), len(JOINS) * (th + lab)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for r, (c, name) in enumerate(JOINS):
        y = r * (th + lab)
        d.text((4, y + 2), f"{name}  (r14k f{c} = {c / FPS:.2f} s)", fill=(255, 220, 90))
        for q, f in enumerate(range(c - 6, c + 13)):
            x = q * (tw + gap)
            sheet.paste(Image.fromarray(frames[f]), (x, y + lab))
            s, o = src(f)
            d.text((x + 3, y + lab + 3), f"{f}<{s}{o}", fill=(255, 90, 90) if f == c else (240, 240, 240))
    dst = PRJ / "reviews/r14/r14k-cuts.png"
    sheet.save(dst)
    return dst


def main():
    v = picture(); print(json.dumps(v, indent=1), flush=True)
    a = audio(); print(a, flush=True)
    lu, lj = lufs(OUT), lufs(BASE)
    st = strip()
    pc = SND["pcm_proof"]
    ok = (not v["fails"] and pc["before_window_vs_r14j_int24"] == 0 and pc["after_vs_r14j_shifted_int24"] == 0
          and pc["restored_vs_r14i_shifted_int24"] == 0 and pc["switch_K2_seamless"] and lu["true_peak_dbtp"] < -1.0)
    wa, wb = SND["window_new_s"]
    rep = HERE / "SPLICE-r14k-echo.md"
    rep.write_text(f"""# Splice r14k: scene 6 hook echo restored (r14i frames {ECHO[0]}-{ECHO[1] - 1}, {ADDED} frames): {'PASS' if ok else 'FAIL'}

- base `video/r14/darwaza-r14j.mp4` ({v['frames_r14j']} frames), donor `video/r14/darwaza-r14i.mp4`, new
  `video/r14/darwaza-r14k.mp4` ({v['frames_r14k']} frames, {v['dur']:.3f} s)
- r14k [0, {AT}) = r14j [0, {AT}); [{AT}, {AT + ADDED}) = r14i [{ECHO[0]}, {ECHO[1]}); [{AT + ADDED}, end) = r14j [{AT}, end)
- picture: video packets not bit-identical to their source frame: **{v['packets_not_identical']}**; decoded frames that
  differ: **{v['decoded_differ']}** (all {v['frames_from_r14j']} r14j frames, and r14i {ECHO[0]}-{DONOR_ENC[0] - 1}).
  Re-encoded: {v['reencoded']} frames (r14i {DONOR_ENC[0]}-{DONOR_ENC[1] - 1}, the echo's tail GOP, no frame altered),
  mean / max per-frame mean abs difference to r14i: {v['reencoded_mean_abs_codec']}.
- sound `sound/r14/reel-r14k.wav` (`sound/r14/mix_r14k.py`, `reel-r14k.json`), 24-bit PCM: before {wa} s vs r14j max abs
  diff **{pc['before_window_vs_r14j_int24']}**; from {SND['copied']['r14j_vs_r14k_identical_after_s']} s vs r14j shifted
  {ADDED} frames **{pc['after_vs_r14j_shifted_int24']}**; {wb}-{SND['copied']['r14j_vs_r14k_identical_after_s']} s (the echo
  from 1 s past its first ring, the boys' thud, scene 6 to r14j's copied span) vs r14i shifted 29 frames
  **{pc['restored_vs_r14i_shifted_int24']}**. New mix: only {wa}-{wb} s (the join 12 ms before the ring onset, at
  {SND['join_new_s']} s), r14j's chain on the new stems: edges vs copied {SND['window_edges_new_vs_copied_db']} dB; the chain
  on r14i's stems reproduces r14i to {SND['chain_on_r14i_stems_vs_r14i_db']} dB there.
- r14j's substitute thud (0.1 s into the boys' shot) is gone: the fall is heard once, r14i's.
- AAC (256k) decoded: r14k vs r14j before {wa - 1:.1f} s: {a['aac_before_vs_r14j_db']}; after (shifted): {a['aac_after_vs_r14j_shifted_db']} dB;
  echo vs r14i (shifted 29 f): {a['aac_echo_vs_r14i_shifted_db']} dB (codec noise: AAC frames land differently).
- loudness: mp4 {lu['lufs']} LUFS, true peak {lu['true_peak_dbtp']} dBTP, LRA {lu['lra']} LU (r14j mp4 {lj['lufs']} / {lj['true_peak_dbtp']})
- strip: `{st.relative_to(PRJ)}` (the two joins, 6 frames before to 12 after; label new<source frame, j = r14j, i = r14i)
{chr(10).join('- FAIL: ' + x for x in v['fails'])}
""")
    print(rep.read_text())
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
