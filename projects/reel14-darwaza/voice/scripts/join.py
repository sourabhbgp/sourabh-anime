"""Join the picked beats into the whole reel's dialogue track, on the layout's times.

Usage: <voice-venv python> join.py [picks.json [out-name]]   (run from projects/reel14-darwaza/voice)
With an out-name (an alternate version, e.g. dialogue-full-B) only <out-name>.wav and <out-name>.json are written;
the pipeline files in ../media/voice are left alone.
picks.json: {"s01": "s01-a", ..., "_beats": {"10-mummy-itna-sa": "s10-b"}} (a beat override takes that beat from
another take of the same scene). Each beat is levelled to its layout 'lufs' (default -19 LUFS), peaks kept under
-1 dBFS. Writes dialogue-full.wav (48 kHz mono), dialogue-full.json (where every beat sits, for the page), and the pipeline's
../media/voice/<beat>.wav + ../media/voice/timing.json (absolute beat starts; the speaker; the source take).
"""
import json, re, subprocess, sys
from pathlib import Path

import numpy as np

RATE = 48000
here = Path(__file__).resolve().parents[1]


def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "apad=pad_dur=0.5,ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
    return float(m[-1]) if m and float(m[-1]) > -70 else None


def save(y, p):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-",
                    "-c:a", "pcm_s16le", str(p)], input=y.astype(np.float32).tobytes(), check=True)


def main():
    picks = json.loads((here / (sys.argv[1] if len(sys.argv) > 1 else "picks.json")).read_text())
    name = sys.argv[2] if len(sys.argv) > 2 else None
    alt = name is not None
    name = name or "dialogue-full"
    layout = json.loads((here / "layout.json").read_text())
    media = here.parent / "media" / "voice"
    media.mkdir(parents=True, exist_ok=True)
    placed, t, scenes = [], 0.0, []
    def src_of(sc, b):
        take = picks.get("_beats", {}).get(b["id"], picks[sc["id"]])
        return take, here / "beats" / take / f"{b['id']}.wav"

    for sc in layout["scenes"]:
        s0 = max(sc["start"], t)
        t = s0
        # fit: written holds and speech are fixed; action gaps shrink (floor 0.25 s) toward the planned length
        speech = sum(len(load(src_of(sc, b)[1])) / RATE for b in sc["beats"])
        fixed = sum(b.get("gap_w", 0) + b.get("hold_w", 0) + (b.get("gap", 0) if b.get("fixed") else 0)
                    for b in sc["beats"])
        flex = [b.get(k, 0) for b in sc["beats"] for k in ("gap", "hold_a") if not (k == "gap" and b.get("fixed"))]
        room = sc["planned"] - speech - fixed
        scale = 1.0
        if sum(flex) > room:
            lo, hi = 0.0, 1.0
            for _ in range(40):
                mid = (lo + hi) / 2
                if sum(max(0.25, f * mid) if f else 0 for f in flex) > room:
                    hi = mid
                else:
                    lo = mid
            scale = lo
        fx = lambda v: (max(0.25, v * scale) if v else 0)  # noqa: E731
        for b in sc["beats"]:
            t += b.get("gap_w", 0) + (b.get("gap", 0) if b.get("fixed") else fx(b.get("gap", 0)))
            take, src = src_of(sc, b)
            y = load(src)
            target = b.get("lufs", -19)
            lv = lufs(src)
            gain = (target - lv) if lv is not None else 0.0
            y = y * 10 ** (gain / 20)
            pk = np.abs(y).max()
            if pk > 0.89:
                y = y * (0.89 / pk)
            heard = json.loads((here / "beats" / take / "heard.json").read_text())
            h = next(x for x in heard if x["id"] == b["id"])
            placed.append({"id": b["id"], "scene": sc["id"], "take": take, "start": round(t, 3),
                           "duration": round(len(y) / RATE, 3), "speaker": h["who"], "text": h["text"],
                           "heard": h["heard"], "match": h["match"], "gain_db": round(gain, 1),
                           "phone": b.get("phone", False), "y": y})
            if not alt:
                save(y, media / f"{b['id']}.wav")
            t += len(y) / RATE + fx(b.get("hold_a", 0)) + b.get("hold_w", 0)
        scenes.append({"id": sc["id"], "start": round(s0, 2), "end": round(t, 2), "planned_start": sc["start"],
                       "planned": sc["planned"], "length": round(t - s0, 2),
                       "speech": round(speech, 2), "written_holds": round(fixed, 2), "action_scale": round(scale, 2)})
    total = t
    full = np.zeros(int(total * RATE) + RATE // 10, dtype=np.float32)
    for p in placed:
        i = int(p["start"] * RATE)
        full[i:i + len(p["y"])] += p["y"]
    save(full, here / f"{name}.wav")
    for p in placed:
        p.pop("y")
    (here / f"{name}.json").write_text(json.dumps({"total": round(total, 2), "scenes": scenes, "beats": placed},
                                               ensure_ascii=False, indent=1))
    if not alt:
        (media / "timing.json").write_text(json.dumps(
            {"voice": "elevenlabs dialogue takes, voice/picks.json", "total": round(total, 3),
             "beats": [{"id": p["id"], "start": p["start"], "duration": p["duration"], "speaker": p["speaker"],
                        "scene": p["scene"], "take": p["take"], "phone": p["phone"]} for p in placed], "chapters": []},
            ensure_ascii=False, indent=1))
    for s in scenes:
        print(f"{s['id']} {s['start']:7.2f} to {s['end']:7.2f}  length {s['length']:5.2f} (planned {s['planned']}) "
              f"speech {s['speech']:5.2f} holds {s['written_holds']:4.1f} action x{s['action_scale']}")
    print(f"total {total:.2f} s ({int(total // 60)}:{total % 60:04.1f})")


if __name__ == "__main__":
    main()
