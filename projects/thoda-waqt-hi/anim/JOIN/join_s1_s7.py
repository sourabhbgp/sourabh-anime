"""Thoda Waqt: the FULL FILM, Scenes 1 to 7 (worker "join7", 2026-11-17; ANIM-BRIEF-JOIN-S1-S7.md).

FINAL (worker final, 2026-11-18, FINAL-BRIEF-EDITS-FULL.md): Scene 1 = v14-steps + the approved E3 ending (cut 40.300 at
30 fps / 40.292 at 24 fps; extra Scene 1 frames from its own renderer, rain run on: join_s1_s5 S1_CUT, worker_s1,
scene1_long). The pre-final film is thoda-waqt-FULL-pre-final(-30fps).mp4, its JSONs and docs in work/pre-final/.

Scenes 1 to 5 and their four joins are join_s1_s5.py's, unchanged: this script imports it (its plan, live join frames
in work/live<fps>/, the no-music rebuilds of Scenes 1 and 2, the master chain) and only replaces Scene 5's end with:

  S6+S7 FINAL  anim/S6-S7/S6S7-v3.mp4 (+30fps)       audio: audio/S6-S7/S6S7-v5-E1.wav (Simple Duet to its true final C)
  (v3, build67b: its head rebuilt with Scene 5 v5's stems; Scene 5 = v5, so S5 > S6 is drawn from build_s5_v5.frame)
  5. S5 > S6  0.7 s DISSOLVE, centred on Scene 6's 0 = Scene 5's t 12.0 (its file time 12.35). Scene 6's own file starts
     at its -0.35 (= Scene 5's t 11.65, file time 12.0, a whole frame at 24 and 30 fps: 288 / 360) and already carries
     the whole dissolve, drawn from Scene 5 v2's OWN out-handle frames (build_s6s7.s5_frame = build_s5_v2.frame(t + 12),
     its pull back still running) at the same fps. So the reel is Scene 5's file to its frame before file time 12.0,
     then Scene 6's file from its frame 0. No re-render: Scene 5's frames under the dissolve are the same builder's
     frames at the same times (checked below: Scene 6 file frame 0 against Scene 5 file frame 288 / 360).
     Sound (audio/S6-S7/timing.json join_in): S5-FINAL-music.wav to its file time 12.0, then a 0.2 s equal-gain
     (linear) crossfade into S6S7-FINAL-music.wav from its start; the first 0.7 s of that file carry Scene 5's stems
     sample-exact (identical signal under the crossfade: one track, no jump).
     30 fps: Scene 5's picture sits 1/60 s before its sound (join 4); Scene 6 follows Scene 5's picture, so the same
     17 ms holds for Scenes 6 and 7 (sound late; far inside lip sync).
  End: Scene 7's file to its last frame (v3: its t 19.40, the final C chord at 16.82 rung out; v1/v2: 20.99): the film ends on the picture with
     Simple Duet's chord ringing. The scene's own 6-frame sound fade ending on the last frame is kept; nothing added
     except a 10 ms tail fade (the wav is 7 ms longer than the last frame; no click on the truncation). No black.

Run (one render at a time on the 16 GB Mac):
  .venv-parler/bin/python projects/thoda-waqt-hi/anim/JOIN/join_s1_s7.py [--fps 24|30]
  --s6 PATH        another S6+S7 picture file (the join-code test used work/S6S7-prep.mp4, silent, PLAN clock)
  --tail SECONDS   render only the reel's last SECONDS (the audio is built whole, then sliced: same gain) -> work/
  --audio-only     only the audio and the loudness report
Out: thoda-waqt-FULL.mp4 (24 fps) / thoda-waqt-FULL-30fps.mp4, plan-s7-<fps>.json, audio-s7-<fps>.json.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import join_s1_s5 as J5   # noqa: E402  (reads --fps from argv: same FPS, LIVE, SRC here)

ANIM, PROJ, AU, SR, W, H = J5.ANIM, J5.PROJ, J5.AU, J5.SR, J5.W, J5.H
FPS = J5.FPS
arg = J5.arg

S6_VER = arg("--s6ver", "v6")   # build6 2026-11-18: v6 = v5 + kitchen shoulder2 (same audio v7). join8: v5 (walkcut 2026-11-18 00:0x: walk cut on the gate touch; audio v7 E1walk)
# the approved Scene 6+7 render (v1, v2, then v3 FINAL 2026-11-17 23:xx: E1 audio)
S6_SRC = Path(arg("--s6", str(ANIM / (f"S6-S7/S6S7-{S6_VER}.mp4" if FPS == 24 else f"S6-S7/S6S7-{S6_VER}-{FPS}fps.mp4"))))
if not S6_SRC.is_absolute():
    S6_SRC = (Path.cwd() / S6_SRC).resolve()
S6_AUDIO = AU / {"v6": "S6-S7/S6S7-v7-E1walk.wav", "v5": "S6-S7/S6S7-v7-E1walk.wav", "v4": "S6-S7/S6S7-v6-E1short.wav", "v3": "S6-S7/S6S7-v5-E1.wav"}.get(S6_VER, "S6-S7/S6S7-FINAL-music.wav")
S6_AT = 12.0            # Scene 6's file start (its t -0.35) on Scene 5's FILE clock (S5 t 11.65; timing.json join_in)
S6_XF = 0.2             # the audio handover, equal-gain linear
TAIL_FADE = 0.01
TAIL = float(arg("--tail", 0)) or None
TEST = "--s6" in sys.argv or TAIL is not None
TAG = f"s7-{FPS}" + ("-test" if TEST else "")
OUT = HERE / ("thoda-waqt-FULL.mp4" if FPS == 24 else f"thoda-waqt-FULL-{FPS}fps.mp4")
if TEST:
    OUT = HERE / "work" / f"test-s7-{FPS}{'-tail' + str(int(TAIL)) if TAIL else ''}.mp4"
J5.TAG = TAG            # J5's helpers name their work files by TAG


def plan():
    P = J5.plan()       # Scenes 1 to 5 exactly as join_s1_s5 (its pieces, live frames, shifts)
    f = FPS
    kind, a, b = P["pieces"][-1]
    assert kind == "s5" and b == P["frames_in_files"]["s5"], P["pieces"][-1]
    s6_at = S6_AT * f
    assert abs(s6_at - round(s6_at)) < 1e-9, "Scene 6 must start on a whole Scene 5 frame"
    s6_at = int(round(s6_at))
    n6 = J5.nframes(S6_SRC)
    P["pieces"] = P["pieces"][:-1] + [("s5", a, s6_at), ("s6", 0, n6)]
    P["files"]["s6"] = str(S6_SRC.relative_to(PROJ))
    P["frames_in_files"]["s6"] = n6
    P["total_frames"] = sum(e - s for _, s, e in P["pieces"])
    P["seconds"] = P["total_frames"] / f
    P["reel_starts"]["s6"] = P["reel_starts"]["s5"] + s6_at / f
    P["s6_audio_at"] = P["s5_audio_at"] + S6_AT
    P["s6_at_s5_file_frame"] = s6_at
    P["shift_vs_design"]["s6_picture_on_s5"] = 0.0
    P["shift_vs_design"]["s6_picture_vs_sound"] = round(P["reel_starts"]["s6"] - P["s6_audio_at"], 4)
    P["joins"] = dict(j1_s1_s2=P["reel_starts"]["s2"], j2_s2_s3_centre=P["reel_starts"]["s3"],
                      j3_s3_s4_centre=P["reel_starts"]["s4"] + 0.35, j4_s4_s5_centre=P["reel_starts"]["s5"] + 0.35,
                      j5_s5_s6_centre=P["reel_starts"]["s6"] + 0.35, end=P["seconds"])
    return P


def check_handover(P):
    """Scene 6 file frame 0 against Scene 5 file frame s6_at (same builder, same time) and s6_at - 1 (continuity)."""
    def grab(p, j):
        o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"select=eq(n\\,{j})", "-vsync", "0",
                            "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        return np.frombuffer(o, np.uint8).reshape(H, W, 3).astype(np.float32)
    j = P["s6_at_s5_file_frame"]
    a6 = grab(S6_SRC, 0)
    same = float(np.abs(a6 - grab(J5.SRC["s5"], j)).mean())
    prev = float(np.abs(a6 - grab(J5.SRC["s5"], j - 1)).mean())
    print(f"S6 file frame 0 vs S5 file frame {j} (same moment): {same:.3f}; vs frame {j - 1} (one step): {prev:.3f}")
    return dict(s6_f0_vs_s5_same=round(same, 3), s6_f0_vs_s5_prev=round(prev, 3))


def build_audio(P):
    r = P["reel_starts"]
    s1, res1 = J5.scene1_nomusic()
    s2, res2 = J5.scene2_nomusic()
    s3 = J5.load(AU / "S3/S3-FINAL-music.wav")
    s4 = J5.load(AU / "S4/S4-v3-FINAL-music.wav")
    s5 = J5.load(AU / "S5/S5-FINAL-music.wav")
    s6 = J5.load(S6_AUDIO)
    total = int(round(P["seconds"] * SR))
    mix = np.zeros((total + 2 * SR, 2), np.float32)
    at = {k: int(round(v * SR)) for k, v in r.items()}
    c5 = int(round(J5.S5_AT * SR))
    at["s5a"] = at["s4"] + c5
    c6 = int(round(S6_AT * SR))
    at["s6a"] = at["s5a"] + c6
    fade = J5.fade

    # 1. S1 > S2 (join_s1_s5)
    xf = int(0.03 * SR)
    a = s1[:at["s2"] + xf].copy()
    a[at["s2"]:] *= fade(xf, "qsin")[::-1, None]
    mix[:len(a)] += a
    # 2. S2 > S3
    b = s2.copy()
    nf = int(round(J5.XIN / 2 * SR))
    b[-nf:] *= fade(nf, "qsin")[::-1, None]
    mix[at["s2"]:at["s2"] + len(b)] += b
    # 3. S3 > S4
    cut3 = at["s4"] - at["s3"]
    x2 = int(0.2 * SR)
    c = s3[:cut3 + x2].copy()
    c[cut3:] *= fade(x2, "tri")[::-1, None]
    mix[at["s3"]:at["s3"] + len(c)] += c
    # 4. S4 > S5
    x5 = int(round(J5.S5_XF * SR))
    d = s4[:c5 + x5].copy()
    d[:x2] *= fade(x2, "tri")[:, None]
    d[c5:] *= fade(x5, "tri")[::-1, None]
    mix[at["s4"]:at["s4"] + len(d)] += d
    # 5. S5 > S6: Scene 5 to its file time 12.0, then 0.2 s equal-gain (linear) into Scene 6+7 from its start
    x6 = int(round(S6_XF * SR))
    assert len(s5) >= c6 + x6, (len(s5), c6 + x6)
    e = s5[:c6 + x6].copy()
    e[:x5] *= fade(x5, "tri")[:, None]
    e[c6:] *= fade(x6, "tri")[::-1, None]
    mix[at["s5a"]:at["s5a"] + len(e)] += e
    g = s6.copy()
    g[:x6] *= fade(x6, "tri")[:, None]
    mix[at["s6a"]:at["s6a"] + len(g)] += g
    assert at["s6a"] + len(g) >= total - int(0.02 * SR), ("Scene 6+7 audio shorter than its picture", at["s6a"] + len(g), total)
    # the handover: the two files under the 0.2 s crossfade (S6S7's head carries Scene 5's stems; after 0.2 s it adds
    # its own sounds and fades Scene 5's out by 0.35, so only the crossfade window should match; lag 0 checked)
    hand = J5.resid_db(s6[:x6], s5[c6:c6 + x6])
    print(f"S5 > S6 handover: S6S7 file vs S5 file under the crossfade: residual {hand:.1f} dB")
    mix = mix[:total]
    tf = int(TAIL_FADE * SR)
    mix[-tf:] *= np.linspace(1, 0, tf, dtype=np.float32)[:, None]

    pre = HERE / "work" / f"reel-{TAG}-scenelevel.wav"
    J5.write(pre, mix)
    i0, lra0, tp0 = J5.lufs(pre)
    print(f"joined at the scenes' level: I {i0:.1f} LUFS, LRA {lra0:.1f}, TP {tp0:.1f}")
    # one reel gain + the bus limiter, the join_s1_s5 rule: pre-limiter peak at most 3 dB over the ceiling
    out = HERE / "work" / f"reel-{TAG}.wav"
    pk = float(np.abs(mix).max())
    ceil_db, over_db = -2.0, 3.0
    gain = ceil_db + over_db - 20 * np.log10(pk)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={gain:.2f}dB,aresample=192000,alimiter=limit={10 ** (ceil_db / 20):.4f}:attack=1:"
                    "release=150:asc=1:level=0,aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
    i1, lra1, tp1 = J5.lufs(out)
    print(f"reel master: gain {gain:+.2f} dB -> I {i1:.1f} LUFS, LRA {lra1:.1f}, TP {tp1:.1f}")
    scen = {}
    for k, y in [("s1", s1[:at["s2"]]), ("s2", s2), ("s3", s3), ("s4", s4[:c5]), ("s5", s5[:c6]), ("s6s7", s6)]:
        p = HERE / "work" / f"_lv_{k}.wav"
        J5.write(p, y)
        scen[k] = J5.lufs(p)
        p.unlink()
    rep = dict(fps=FPS, s1_residual_db=round(float(res1), 1), s2_residual_db=round(float(res2), 1),
               s5_s6_handover_residual_db=round(float(hand), 1),
               scene_lufs={k: dict(I=v[0], LRA=v[1], TP=v[2]) for k, v in scen.items()},
               joined_scene_level=dict(I=i0, LRA=lra0, TP=tp0), master_gain_db=round(float(gain), 2),
               limiter_ceiling_dbfs=ceil_db, prelimiter_peak_over_ceiling_db=over_db,
               reel_wav=dict(I=i1, LRA=lra1, TP=tp1))
    json.dump(rep, open(HERE / f"audio-{TAG}.json", "w"), indent=1)
    return out


def frames(P, start=0):
    """join_s1_s5.frames with the s6 piece; pieces wholly before `start` (reel frame) are not read."""
    R = {k: J5.Reader(v) for k, v in J5.SRC.items()}
    R["s6"] = J5.Reader(S6_SRC)
    n = P["frames_in_files"]
    k = 0
    for kind, a, b in P["pieces"]:
        if k + (b - a) <= start:
            k += b - a
            continue
        for j in range(a, b):
            if k < start:
                if kind in R:          # keep the reader in step; blended frames are skipped outright
                    R[kind].get(j)
                k += 1
                continue
            k += 1
            if kind in R:
                yield R[kind].get(j)
            elif kind == "s1x":
                yield J5.png(J5.LIVE / f"s1x_{j:05d}.png")
            elif kind == "d3":
                yield J5.png(J5.LIVE / f"s5head_{P['d3'][j]['i']:03d}.png")
            elif kind == "d1":
                r = P["d1"][j]
                s2f = R["s2"].get(r["s2"]) if r["s2"] < n["s2"] else J5.png(J5.LIVE / f"s2_{r['s2']:05d}.png")
                s3f = J5.png(J5.LIVE / f"s3head_{r['k'] + 50:03d}.png")
                w = r["w3"]
                yield np.clip(s2f.astype(np.float32) * (1 - w) + s3f.astype(np.float32) * w + 0.5, 0, 255).astype(np.uint8)
            else:
                r = P["d2"][j]
                s3f = R["s3"].get(r["s3"]) if r["s3"] < n["s3"] else J5.png(J5.LIVE / f"s3tail_{r['s3']:05d}.png")
                s4f = R["s4"].get(r["i"])
                w = r["w4"]
                yield np.clip(s3f.astype(np.float32) * (1 - w) + s4f.astype(np.float32) * w + 0.5, 0, 255).astype(np.uint8)
    for x in R.values():
        x.close()


def main():
    P = plan()
    if "--worker" in sys.argv:
        {"s1": J5.worker_s1, "s2": J5.worker_s2, "s3": J5.worker_s3, "s5": J5.worker_s5}[arg("--worker", "")](P)
        return
    P["handover_check"] = check_handover(P)
    json.dump(P, open(HERE / f"plan-{TAG}.json", "w"), indent=1)
    print(json.dumps({k: P[k] for k in ("pieces", "total_frames", "seconds", "reel_starts", "shift_vs_design", "joins")}))
    if "--audio-only" not in sys.argv:
        py = sys.executable
        LIVE = J5.LIVE
        need_s2 = not all((LIVE / f"s2_{j:05d}.png").exists() for j in P["live_s2"])
        need_s3 = not (all((LIVE / f"s3head_{r['k'] + 50:03d}.png").exists() for r in P["d1"]) and
                       all((LIVE / f"s3tail_{j:05d}.png").exists() for j in P["live_s3_tail"]))
        need_s5 = bool(P["d3"]) and not all((LIVE / f"s5head_{r['i']:03d}.png").exists() for r in P["d3"])
        need_s1 = bool(P["live_s1"]) and not all((LIVE / f"s1x_{j:05d}.png").exists() for j in P["live_s1"])
        for w, need in (("s1", need_s1), ("s2", need_s2), ("s3", need_s3), ("s5", need_s5)):
            if need or ("--fresh" in sys.argv and (w not in ("s5", "s1") or (P["d3"] if w == "s5" else P["live_s1"]))):
                subprocess.run([py, __file__, "--worker", w, "--fps", str(FPS)], check=True)
    wav = build_audio(P)
    if "--audio-only" in sys.argv:
        return
    start = 0
    if TAIL:
        start = max(0, P["total_frames"] - int(round(TAIL * FPS)))
        x = J5.load(wav)[int(round(start / FPS * SR)):]
        wav = HERE / "work" / f"reel-{TAG}-tail.wav"
        J5.write(wav, x)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-movflags", "+faststart", str(OUT)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    k = 0
    for im in frames(P, start):
        assert im is not None, f"missing frame at reel frame {start + k}"
        enc.stdin.write(np.ascontiguousarray(im).tobytes())
        k += 1
        if k % 240 == 0:
            print("frame", start + k, flush=True)
    enc.stdin.close()
    enc.wait()
    assert start + k == P["total_frames"], (start + k, P["total_frames"])
    print("frames", k, f"(reel frames {start} to {start + k - 1}) ->", OUT)
    i, lra, tp = J5.lufs(OUT)
    rep = json.load(open(HERE / f"audio-{TAG}.json"))
    rep["mp4" if not TAIL else "mp4_tail"] = dict(I=i, LRA=lra, TP=tp)
    if TAIL:
        rep["tail_starts_at_reel_s"] = round(start / FPS, 4)
    json.dump(rep, open(HERE / f"audio-{TAG}.json", "w"), indent=1)
    print(f"mp4 loudness: I {i:.1f} LUFS, LRA {lra:.1f}, TP {tp:.1f}")


if __name__ == "__main__":
    main()
