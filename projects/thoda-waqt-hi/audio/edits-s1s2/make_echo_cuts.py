"""Scene 1 song echo auditions (worker echo1, 2026-11-18, AUDIO-BRIEF-S1-ECHO.md + Sourabh's note: the extra time goes
to the CRY face, never the morning). Our S1+S2 master cut with the S1 > S2 cut moved late enough that the song's echo
(the C landing repeated two beats later, -10 dB, in Edits) rings and settles on his face before the morning.
  D1 = cut 39.367 (frame 1181): the next downbeat after the landing (37.0 + one bar 2.36), 0.27 s after the echo ends.
  D2 = cut 39.667 (frame 1190): S1 v13's last frame, 0.57 s after the echo ends.
Picture: S1 v13 frames 0 .. cut, then the v2 master cut from Scene 2's frame 0 (1110) to its end: Scene 2 keeps its
length and only moves by (cut - 37.0).
Sound: Scene 1 rebuilt as join_s1_s5.scene1_nomusic(new=cut), except the main rain (stem ends 36.67) carries on past
39.17 (where hold57's single splice runs out) with a second splice from 7.0 s earlier (source 32.15 on, steady -53.7 dB,
no event; 7 s back so nothing heard in the extension repeats), and the stems are padded with silence past 39.67 (voice
ends 34.0, fx 33.4). Then make_end_cuts' path: FULL bus, 30 ms tail over the cut, v2 cut's sound from 37.0 at the cut.
Check: this builder at cut 37.6 vs join_s1_s5.scene1_nomusic(new=37.6) (must be identical up to 39.1).
Run: .venv-parler/bin/python projects/thoda-waqt-hi/audio/edits-s1s2/make_echo_cuts.py
Out: S1S2-master-cut-endD{1,2}-30fps.mp4, echo-cuts.json.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
sys.argv = [sys.argv[0], "--fps", "30"]
sys.path.insert(0, str(PROJ / "anim/JOIN"))
sys.path.insert(0, str(HERE))
import join_s1_s5 as J  # noqa: E402
import make_end_cuts as E  # noqa: E402

SR, FPS = J.SR, 30
CUTS = {"D1": 39.367, "D2": 39.667}
PAD = 41.0


def scene1(NEW):
    """join_s1_s5.scene1_nomusic(new=NEW) with the longer rain extension (see the docstring)."""
    s1 = J.AU / "S1"
    gain = json.loads((s1 / "timing.json").read_text())["master_gain_db"]
    sd = s1 / "stems-S1-FINAL-space-v12"
    N = int(PAD * SR)

    def pad(x):
        y = np.zeros((N, 2), np.float32)
        y[:len(x)] = x[:N]
        return y

    S = {k: pad(J.load(sd / f"{k}.wav")) for k in ["voice", "rain", "fx"]}
    n0 = len(J.load(sd / "voice.wav"))
    OLD, G, X = 34.67, 0.80, 0.3
    m = J.load(s1 / "stems" / "rain-v12.wav")
    main = pad(m * G)
    t = np.arange(N) / SR

    def ramp(a, b):
        return (np.clip((t - a) / (b - a), 0, 1) ** 0.5).astype(np.float32)

    L = len(m) / SR
    main_x = main
    for k, (DS, end) in enumerate([(2.5, L - 0.02), (7.0, L + 2.5 - 0.05)]):
        if k == 1 and NEW - 0.1 + X < L + 2.5 - 0.05:
            break                       # cut early enough: hold57's single splice, unchanged
        XF = 0.3
        ext = np.zeros((N, 2), np.float32)
        ds = int(round(DS * SR))
        ext[ds:] = main[:N - ds]
        u = np.clip((t - (end - XF)) / XF, 0, 1).astype(np.float32)
        main_x = main_x * np.cos(u * np.pi / 2)[:, None] + ext * np.sin(u * np.pi / 2)[:, None]
    assert NEW - 0.1 + X < L + 7.0 - 0.05
    tail = np.zeros((N, 2), np.float32)
    d = int(round((NEW - OLD) * SR))
    tail[d:] = S["rain"][:N - d]
    w_in, w_out = ramp(OLD - X - 0.1, OLD - 0.1), ramp(NEW - 0.1, NEW - 0.1 + X)
    rain = S["rain"] * (1 - w_in)[:, None] + main_x * (w_in * (1 - w_out))[:, None] + tail * (w_in * w_out)[:, None]
    x = (S["voice"] + rain + S["fx"]).astype(np.float32)
    x[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
    if NEW + 0.1 < n0 / SR:             # same end fade as join_s1_s5 when the stems are long enough
        x = x[:n0]
    x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    return J.master(x, gain, "s1echo")


def main():
    rep = {"bus_gain_db": E.BUS}
    ref, _ = J.scene1_nomusic(new=37.6)
    mine = scene1(37.6)
    n = int(39.1 * SR)
    r = J.resid_db(mine[int(1 * SR):n], ref[int(1 * SR):n])
    rep["builder_vs_scene1_nomusic_at_37.6_residual_db"] = round(float(r), 1)
    print("builder vs scene1_nomusic(37.6):", r, flush=True)
    v2 = E.V2
    rest = J.load(v2)[int(round(37.0 * SR)):]
    nv2 = J.nframes(v2)
    xf = int(0.03 * SR)
    for k, cut in CUTS.items():
        s1 = E.bus(scene1(cut), k)
        c = int(round(cut * SR))
        a = s1[:c + xf].copy()
        a[c:] *= J.fade(xf, "qsin")[::-1, None]
        mix = np.zeros((c + len(rest), 2), np.float32)
        mix[:len(a)] += a
        mix[c:] += rest
        wav = E.WORK / f"end{k}.wav"
        J.write(wav, mix)
        n1 = int(round(cut * FPS))
        out = HERE / f"S1S2-master-cut-end{k}-30fps.mp4"
        fc = (f"[0:v]trim=end_frame={n1},setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=1110,setpts=PTS-STARTPTS[b];"
              "[a][b]concat=n=2:v=1:a=0,fps=30[v]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(E.S1V), "-i", str(v2), "-i", str(wav),
                        "-filter_complex", fc, "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "slow",
                        "-crf", "14", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                        "-movflags", "+faststart", "-shortest", str(out)], check=True)
        nf = J.nframes(out)
        rain = s1[int((cut - 0.6) * SR):c].mean(1)
        rep[k] = {"cut": cut, "cut_frame": n1, "frames": nf, "expected_frames": n1 + nv2 - 1110,
                  "seconds": round(nf / FPS, 3), "rain_last_0.6s_dbfs": round(float(20 * np.log10(
                      np.sqrt(np.mean(rain ** 2)) + 1e-12)), 1), "file": out.name}
        print(k, rep[k], flush=True)
    (HERE / "echo-cuts.json").write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
