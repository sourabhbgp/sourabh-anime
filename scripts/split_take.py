#!/usr/bin/env python3
"""One whole-script voice take -> per-beat wavs and timing.json.

ElevenLabs v3 reads the whole script in one request (hindi-audio-test/eleven_hi.py) so the
delivery flows line to line. This script takes that single file and produces what
build_voice.py would have: media/voice/<beat>.wav and media/voice/timing.json in the same
shape (words relative to their beat's start), so make_specs.py and build_video.py work as is.

Word times come from Whisper (large-v3-turbo, language hi) on the whole take, aligned back
onto the script's own words, so captions show the script's spelling. Beats are cut halfway
through the silence between lines, and no pause is longer than MAX_GAP. Each line's Whisper match is printed as the
pronunciation gate (>= 0.8, like check_hi.py).

Script lines are "[mood, pace] text", one per beat, in order; other lines are ignored.

Usage:
    .venv-voice/bin/python scripts/split_take.py projects/<reel> <take.mp3> <script.txt> <beat-id> ...
"""
import difflib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_voice import RATE, align, dur  # noqa: E402

MAX_GAP = 0.6


def bare(t):
    """Keep letters, digits and Devanagari vowel signs; drop punctuation and spaces."""
    return "".join(c for c in t.lower() if unicodedata.category(c)[0] not in "PSZ")


def main():
    project, take, script, ids = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4:]
    lines = [m.group(1) for raw in script.read_text().splitlines()
             if (m := re.match(r"\[\w+, \w+\] (.+)", raw.strip()))]
    if len(lines) != len(ids):
        sys.exit(f"{len(lines)} script lines but {len(ids)} beat ids")

    import mlx_whisper
    tr = mlx_whisper.transcribe(str(take), language="hi", word_timestamps=True,
                                path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
    heard = [{"w": w["word"].strip(), "s": float(w["start"]), "e": float(w["end"])}
             for sg in tr["segments"] for w in sg.get("words", [])]

    # align() matches with build_voice.bare, which drops vowel signs; swap in ours
    import build_voice
    build_voice.bare = bare
    toks = [(i, t) for i, line in enumerate(lines) for t in line.split()]
    words = align(" ".join(t for _, t in toks), heard)
    per_line = [[w for (i, _), w in zip(toks, words) if i == k] for k in range(len(lines))]

    # gate: how well each line's heard words match the script
    for k, ws in enumerate(per_line):
        got = [h["w"] for h in heard if ws[0]["s"] - 0.05 <= h["s"] <= ws[-1]["e"] + 0.05]
        r = difflib.SequenceMatcher(None, bare(lines[k]), bare(" ".join(got))).ratio()
        print(f"  line {k + 1:2d} {ids[k]:12} match {r:.2f}{'  CHECK' if r < 0.8 else ''}")

    # beats: cut halfway through the silence between lines; a silence longer than MAX_GAP
    # loses its middle, so every pause in the finished voice is at most MAX_GAP long
    total = dur(take)
    spans, start = [], 0.0
    for k in range(len(lines)):
        if k + 1 < len(lines):
            e, s2 = per_line[k][-1]["e"], per_line[k + 1][0]["s"]
            gap = s2 - e
            end, nxt = (e + gap / 2, e + gap / 2) if gap <= MAX_GAP else (e + MAX_GAP / 2, s2 - MAX_GAP / 2)
        else:
            end, nxt = min(total, per_line[k][-1]["e"] + 0.5), None
        spans.append((round(start, 3), round(end, 3)))
        start = nxt
    vdir = project / "media" / "voice"
    vdir.mkdir(parents=True, exist_ok=True)
    beats, t = [], 0.0
    for k, bid in enumerate(ids):
        s, e = spans[k]
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(take), "-ss", str(s), "-to", str(e),
                        "-ac", "1", "-ar", str(RATE), str(vdir / f"{bid}.wav")], check=True)
        d = round(dur(vdir / f"{bid}.wav"), 3)
        beats.append({"id": bid, "start": round(t, 3), "duration": d,
                      "words": [{"w": w["w"], "s": round(w["s"] - s, 3), "e": round(w["e"] - s, 3), "seg": 0}
                                for w in per_line[k]]})
        print(f"  {bid:12} {d:6.2f}s  starts {t:6.2f}")
        t += d
    total = t
    (vdir / "timing.json").write_text(json.dumps(
        {"voice": f"elevenlabs:{take.name}", "total": round(total, 3), "beats": beats, "chapters": []},
        ensure_ascii=False, indent=1))
    print(f"\nTotal {total:.1f}s, {len(beats)} beats")


if __name__ == "__main__":
    main()
