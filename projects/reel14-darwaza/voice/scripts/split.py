"""Split scene takes into beats on the API's voice_segments, then Whisper each beat (heard check).

Usage: .venv-voice/bin/python split.py <take-stem> ...   (e.g. takes/s01-a)
Writes beats/<take>/<beat-id>.wav (48 kHz mono, faded edges, pace tempo as scripts/split_take.py: normal 0.95,
slow 0.92) and beats/<take>/heard.json (per beat: script text, Whisper words romanized, skeleton match 0..1).
Cuts: each handoff is moved to the middle of the nearest real pause (within 0.35 s), then the beat is trimmed to
its own sound with 0.10 s before the onset and 0.20 s after the last sound (breath tails kept).
"""
import difflib, json, re, subprocess, sys
from pathlib import Path

import numpy as np

TEMPO = {"fast": 1.0, "normal": 0.95, "slow": 0.92}
RATE = 48000

DEV = {"क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "n", "च": "ch", "छ": "chh", "ज": "j", "झ": "jh", "ञ": "n",
       "ट": "t", "ठ": "th", "ड": "d", "ढ": "dh", "ण": "n", "त": "t", "थ": "th", "द": "d", "ध": "dh", "न": "n",
       "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m", "य": "y", "र": "r", "ल": "l", "व": "v", "श": "sh",
       "ष": "sh", "स": "s", "ह": "h", "ळ": "l", "क़": "k", "ख़": "kh", "ग़": "g", "ज़": "z", "ड़": "r", "ढ़": "rh",
       "फ़": "f", "य़": "y"}
VOW = {"अ": "a", "आ": "aa", "इ": "i", "ई": "ee", "उ": "u", "ऊ": "oo", "ए": "e", "ऐ": "ai", "ओ": "o", "औ": "au",
       "ऋ": "ri", "ऑ": "o"}
MAT = {"ा": "aa", "ि": "i", "ी": "ee", "ु": "u", "ू": "oo", "े": "e", "ै": "ai", "ो": "o", "ौ": "au", "ृ": "ri",
       "ॉ": "o", "ं": "n", "ँ": "n", "ः": "h"}


def roman(t):
    """Readable romanization of Whisper's Devanagari (inherent a between consonants, none at word end)."""
    out = []
    for w in t.split():
        s, i = "", 0
        w = w.replace("़", "")  # nukta
        chars = list(w)
        while i < len(chars):
            c = chars[i]
            if c in DEV:
                s += DEV[c]
                nxt = chars[i + 1] if i + 1 < len(chars) else ""
                if nxt == "्":
                    i += 1
                elif nxt in MAT:
                    pass
                elif nxt and (nxt in DEV or nxt in VOW):
                    s += "a"
            elif c in VOW:
                s += VOW[c]
            elif c in MAT:
                s += MAT[c]
            elif c.isascii():
                s += c.lower()
            i += 1
        out.append(s)
    return " ".join(out)


def skel(t):
    t = t.lower().replace("w", "v").replace("z", "j").replace("f", "ph").replace("q", "k").replace("x", "ks")
    t = re.sub(r"[^a-z]", "", t)
    return re.sub(r"[aeiouy]", "", t).replace("hh", "h")


def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def frames_db(y, hop=480):
    n = len(y) // hop
    f = y[: n * hop].reshape(n, hop)
    return 20 * np.log10(np.sqrt((f ** 2).mean(1)) + 1e-9)


def snap(t, db, hop_s, reach=0.35, floor=-45):
    """Middle of the quietest stretch near t (frames under floor dB), else the quietest frame."""
    a, b = int(max(0, (t - reach) / hop_s)), int(min(len(db), (t + reach) / hop_s))
    if b <= a:
        return t
    seg = db[a:b]
    q = seg < floor
    if q.any():
        runs, start = [], None
        for i, v in enumerate(q):
            if v and start is None:
                start = i
            if (not v or i == len(q) - 1) and start is not None:
                end = i if not v else i + 1
                runs.append((start, end))
                start = None
        runs = [r for r in runs if r[1] - r[0] >= 8]  # >= 80 ms: a pause, not a stop closure inside a word ("Ach-ha")
        if runs:
            best = min(runs, key=lambda r: abs((a + (r[0] + r[1]) / 2) * hop_s - t))
            return (a + (best[0] + best[1]) / 2) * hop_s
    return (a + int(np.argmin(seg))) * hop_s


def main():
    import mlx_whisper
    for stem in sys.argv[1:]:
        stem = Path(stem)
        meta = json.loads(stem.with_suffix(".json").read_text())
        y = load(stem.with_suffix(".mp3"))
        hop = 480
        hop_s = hop / RATE
        db = frames_db(y, hop)
        segs = sorted(meta["voice_segments"], key=lambda s: s["start_time_seconds"])
        rows = meta["rows"]
        # one span per input (merge segments of the same input)
        span = {}
        for s in segs:
            k = s["dialogue_input_index"]
            a, b = s["start_time_seconds"], s["end_time_seconds"]
            span[k] = (min(a, span.get(k, (a, b))[0]), max(b, span.get(k, (a, b))[1]))
        cuts = {}
        for k in range(1, len(rows)):
            if k in span:
                cuts[k] = snap(span[k][0], db, hop_s)
        out = stem.parent.parent / "beats" / stem.name
        out.mkdir(parents=True, exist_ok=True)
        heard = []
        total = len(y) / RATE
        for k, r in enumerate(rows):
            if r["id"] == "guard":
                continue
            a = cuts.get(k, 0.0)
            b = cuts.get(k + 1, total)
            fa, fb = int(a / hop_s), int(b / hop_s)
            seg = db[fa:fb]
            act = np.where(seg > max(seg.max() - 40, -60))[0]
            if len(act):
                a2 = max(a, (fa + act[0]) * hop_s - 0.10)
                b2 = min(b, (fa + act[-1] + 1) * hop_s + 0.20)
            else:
                a2, b2 = a, b
            tempo = TEMPO.get(r["pace"], 1.0)
            wav = out / f"{r['id']}.wav"
            af = f"afade=t=in:d=0.02,afade=t=out:st={max(0, b2 - a2 - 0.04):.3f}:d=0.04"
            if tempo != 1.0:
                af += f",atempo={tempo}"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a2:.3f}", "-to", f"{b2:.3f}",
                            "-i", str(stem.with_suffix(".mp3")), "-af", af, "-ac", "1", "-ar", str(RATE), str(wav)],
                           check=True)
            pad = out / "_pad.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", "adelay=400,apad=pad_dur=0.4",
                            str(pad)], check=True)
            tr = mlx_whisper.transcribe(str(pad), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
            pad.unlink()
            text_said = re.sub(r"\[[^\]]*\]\s*", "", r["text"]).strip()
            got = roman(tr["text"].strip())
            ratio = difflib.SequenceMatcher(None, skel(text_said), skel(got)).ratio() if text_said else None
            heard.append({"id": r["id"], "who": r["who"], "mood": r["mood"], "pace": r["pace"], "text": r["text"],
                          "take_from": round(a2, 3), "take_to": round(b2, 3), "dur": round((b2 - a2) / tempo, 3),
                          "heard": got, "heard_dev": tr["text"].strip(), "match": None if ratio is None else round(ratio, 2)})
            flag = "" if ratio is None or ratio >= 0.75 else "  CHECK"
            print(f"{stem.name} {r['id']:22} {heard[-1]['dur']:5.2f}s match {ratio if ratio is None else round(ratio, 2)}{flag} | {got}")
        (out / "heard.json").write_text(json.dumps(heard, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
