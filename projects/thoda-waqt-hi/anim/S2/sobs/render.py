"""Sobs pilot: his crying shoulders in S2-16c from the video model's drawings, re-timed to the catches, under v8's
own camera push; then a side by side with v8.

  python render.py --plan runs/plan-t1.json [--tag t1] [--no-video]
    -> work/<tag>-schedule.json   which model drawing shows on which frame, the travel asked for and delivered
       work/<tag>-right.mp4       24.0 s to the end with the shoulders (no audio); work/<tag>-keep.npy its frames
       S2-16c-compare.mp4         left v8, right the shoulders, full size (2160x1920), 3 passes, v8's sound
       S2-16c-compare-phone.mp4   the same at phone size (2 x 405x720)

Method: every model frame is a whole drawing of his body (no warps). For each model frame the travel of his shoulder
line against the plate is measured (lib.travel). The plan cuts the shot into parts (catch 1, catch 2, breathing),
each with its clip and the frames it may use. For every output frame the drawing whose travel is nearest the spec
curve (spec.lift) is shown, chosen over a whole part at once (dynamic programme: stay near the curve, do not jump
far along the clip). The snatch and the trembling hold play on ones, the sink on twos, the slow breathing on threes,
so steps are even. Outside the soft mask (masks.py) every pixel is the plate's: the frame is v8's own there.
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

A = sys.argv[1:]
sys.argv = sys.argv[:1]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import lib, spec                                       # noqa: E402
import build_slideshow_v8 as B                         # noqa: E402  (the scene exactly as v8 builds it)


def opt(name, default):
    return A[A.index(name) + 1] if name in A else default


TAG = opt("--tag", "t1")
PLAN = json.loads((HERE / opt("--plan", "runs/plan-t1.json")).read_text())
WIN = (24.0, B.SCENE_END)               # the compare window
T_ON = 25.0                             # S2-16c is fully in (the b to c swap ends 25.00)
FPS = 24
SHOT = B.SHOTS[-1]
GAIN = float(PLAN.get("gain", 1.0))     # scales the spec (1.0 = spec.py's px)
LAM = float(PLAN.get("jump_cost", 0.3))


def screen_scale(t):
    return 1080 / 941 * 100 / B.box_at(SHOT, t)[2]     # screen px per plate px under the push


def hold_of(t):
    """How many frames one drawing is held at scene time t: 1 in a catch's snatch and trembling hold, 2 in its
    sink, 3 in the slow breathing."""
    for t0, _ in spec.CATCH:
        if t0 - 1 / FPS <= t < t0 + spec.RISE + spec.HOLD:
            return 1
        if t0 + spec.RISE + spec.HOLD <= t < t0 + spec.RISE + spec.HOLD + spec.SINK:
            return 2
    return 3


def allowed(kind, trav):
    n = len(trav)
    pk = int(np.argmax(trav))
    if kind == "all":
        return set(range(n))
    if kind == "fall":                                   # only the drawings from the clip's peak to its end (rest)
        return set(range(pk, n))
    if kind == "rise":
        return set(range(0, pk + 1))
    return {int(v) for v in kind}


def schedule(clips):
    """One dynamic programme per clip stretch. A stretch may hold several beats, each with the frames it may use.
    The clip is a loop (first frame = last frame = the plate), so distance along it is circular. A jump along the
    clip costs little when the travel changes a lot (the move hides it) and much when it barely changes (so rest
    and holds stay on ONE drawing instead of hopping between look-alikes, which would boil)."""
    rows = []
    for part in PLAN["parts"]:
        C = clips[part["clip"]]
        n = len(C.frames)
        tv = C.trav
        k0, k1 = round(max(part["t0"], T_ON) * FPS), round(min(part["t1"], WIN[1]) * FPS)
        ks = list(range(k0, k1))
        beats = part.get("beats", [dict(until=part["t1"], frames=part.get("frames", "all"))])
        want, ok = [], []
        for k in ks:                                     # the moment each drawing is chosen for (block centres)
            h = hold_of(k / FPS)
            kb = k // h * h
            want.append(spec.lift((kb + (h - 1) / 2) / FPS) * GAIN * part.get("gain", 1.0))
            kind = next(b_["frames"] for b_ in beats if k / FPS < b_["until"] - 1e-6)
            ok.append(allowed(kind, tv[:, 2]))
        want = np.array(want)
        idx = np.arange(n)
        circ = np.abs(idx[:, None] - idx[None, :]); circ = np.minimum(circ, n - 1 - circ).astype(float)
        D = np.zeros((len(ks), n)); P = np.zeros((len(ks), n), int)
        for j, k in enumerate(ks):
            sc = screen_scale(k / FPS)
            got = tv[:, 2] * sc
            cost = (got - want[j]) ** 2
            cost[[i for i in range(n) if i not in ok[j]]] = 1e9
            if j == 0:
                D[0] = cost
                continue
            masked = np.abs(got[:, None] - got[None, :]) > 2.0          # a real move between the two drawings
            jump = LAM * circ * np.where(masked, 0.1, 1.0)
            tot = D[j - 1][:, None] + jump
            P[j] = np.argmin(tot, 0)
            D[j] = tot[P[j], idx] + cost
        path = [int(np.argmin(D[-1]))]
        for j in range(len(ks) - 1, 0, -1):
            path.append(int(P[j][path[-1]]))
        path = path[::-1]
        # the tremble: in each catch's hold every third frame dips to the nearest drawing 1.5 to 4 px lower
        for t0, _ in spec.CATCH:
            hold = [j for j, k in enumerate(ks) if t0 + spec.RISE - 1e-6 <= k / FPS < t0 + spec.RISE + spec.HOLD - 1e-6]
            for c, j in enumerate(hold):
                sc = screen_scale(ks[j] / FPS)
                p = path[j]
                if c % 3 != 2 or j + 1 >= len(ks):
                    # the held frames walk through the clip's own peak drawings (same height within 0.7 px, each a
                    # slightly different drawing), so the hold shivers instead of freezing on one drawing
                    same = sorted(i for i in ok[j] if abs(tv[i, 2] - tv[p, 2]) * sc <= 0.7 and abs(i - p) <= 4)
                    path[j] = same[min(c - c // 3, len(same) - 1)] if len(same) > 1 else p
                    continue
                cand = [i for i in ok[j] if 1.5 <= (tv[p, 2] - tv[i, 2]) * sc <= 4.0]
                if cand:
                    path[j] = min(cand, key=lambda i: (min(abs(i - p), n - 1 - abs(i - p)),
                                                       abs((tv[p, 2] - tv[i, 2]) * sc - spec.TREMOR[0])))
        for j, k in enumerate(ks):
            i = path[j]
            sc = screen_scale(k / FPS)
            rows.append(dict(frame=k, t=round(k / FPS, 3), part=part["name"], clip=part["clip"], model_frame=i,
                             want_px=round(float(want[j]), 1), got_px=round(float(tv[i, 2] * sc), 1),
                             up_px=round(float(tv[i, 0] * sc), 1), side_px=round(float(tv[i, 1] * sc), 1)))
    return rows


def load_clips():
    clips = {}
    for part in PLAN["parts"]:
        if part["clip"] not in clips:
            C = lib.Clip(HERE / part["clip"])
            C.trav = np.array([lib.travel(C, i) if i else (0.0, 0.0, 0.0) for i in range(len(C.frames))])
            clips[part["clip"]] = C
    return clips


def main():
    clips = load_clips()
    rows = schedule(clips)
    by_frame = {r["frame"]: (r["clip"], r["model_frame"]) for r in rows}
    for k in range(round(24.75 * FPS), rows[0]["frame"]):     # S2-16c appears in the b to c swap (24.83 to 25.00):
        by_frame[k] = (rows[0]["clip"], rows[0]["model_frame"])   # the model's rest drawing from its first frame
    (HERE / "work" / f"{TAG}-schedule.json").write_text(json.dumps(dict(
        plan=PLAN, lead_part=lib.LEAD,
        model_travel_plate_px={c: [[round(float(v), 2) for v in r] for r in C.trav] for c, C in clips.items()},
        unsharp_k={c: C.ks for c, C in clips.items()}, rows=rows), indent=0))
    err = [abs(r["want_px"] - r["got_px"]) for r in rows]
    print("drawings used", len(set(by_frame.values())), "| travel error mean", round(float(np.mean(err)), 2), "max",
          round(max(err), 2), "screen px")
    for r in rows:
        if r["t"] < 27.0 or r["frame"] % 3 == 0:
            print(f"{r['t']:7.3f} {r['part']:8s} f{r['model_frame']:02d} want {r['want_px']:5.1f} got {r['got_px']:5.1f} "
                  f"(up {r['up_px']:5.1f} side {r['side_px']:5.1f}) " + "#" * round(r["got_px"] * 2))
    if "--no-video" in A:
        return
    base = B.plate("S2-16c")
    cache = {}

    def frame(nf):
        key = by_frame.get(nf)
        if key:
            if key not in cache:
                cache[key] = Image.fromarray(np.clip(clips[key[0]].on_plate(key[1]) + 0.5, 0, 255).astype(np.uint8))
            B._cache["S2-16c"] = (cache[key], *base[1:])
        try:
            return B.frame(nf / FPS)
        finally:
            B._cache["S2-16c"] = base

    n0, n1 = round(WIN[0] * FPS), round(WIN[1] * FPS)
    right = HERE / "work" / f"{TAG}-right.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                            f"{B.W}x{B.H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf",
                            "14", "-pix_fmt", "yuv420p", str(right)], stdin=subprocess.PIPE)
    keep = {}
    for nf in range(n0, n1):
        fr = frame(nf)
        keep[nf] = fr
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait()
    np.save(HERE / "work" / f"{TAG}-keep.npy", np.stack([keep[k] for k in range(round(25.0 * FPS), n1)]))

    # ---- side by side: left v8 as is (cut from the v8 file), right the shoulders; 3 passes, v8's audio
    v8 = HERE.parent / "S2-slideshow-v8.mp4"
    a, d = WIN[0], (n1 - n0) / FPS
    for out, ph in ((HERE / "S2-16c-compare.mp4", 1920), (HERE / "S2-16c-compare-phone.mp4", 720)):
        pw = ph * 9 // 16 // 2 * 2
        lab = Image.new("RGBA", (pw * 2, ph), (0, 0, 0, 0))
        dr = ImageDraw.Draw(lab)
        try:
            from PIL import ImageFont
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", ph // 42)
        except Exception:
            font = None
        for x, txt in ((16, "v8 as is"), (pw + 16, "video model: his shoulders")):
            bb = dr.textbbox((x, 14), txt, font=font)
            dr.rectangle((bb[0] - 8, bb[1] - 6, bb[2] + 8, bb[3] + 6), fill=(0, 0, 0, 150))
            dr.text((x, 14), txt, fill=(255, 255, 255, 255), font=font)
        lp = HERE / "work" / f"label-{ph}.png"
        lab.save(lp)
        fc = (f"[0:v]trim={a}:{a + d},setpts=PTS-STARTPTS,scale={pw}:{ph}:flags=lanczos[l];"
              f"[1:v]scale={pw}:{ph}:flags=lanczos[r];[l][r]hstack=inputs=2[s];[s][2:v]overlay=0:0,"
              f"loop=loop=2:size={n1 - n0}:start=0[v];"
              f"[0:a]atrim={a}:{a + d},asetpts=PTS-STARTPTS,aloop=loop=2:size={int(d * 48000)}[au]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(v8), "-i", str(right), "-i", str(lp),
                        "-filter_complex", fc, "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "slow",
                        "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-r", str(FPS),
                        "-movflags", "+faststart", str(out)], check=True)
    print("ok", right)


if __name__ == "__main__":
    main()
