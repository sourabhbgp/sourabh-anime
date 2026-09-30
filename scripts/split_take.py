#!/usr/bin/env python3
"""One whole-script voice take -> per-beat wavs and timing.json.

ElevenLabs v3 reads the whole scene in one request (scripts/eleven_dialogue.py) so the
delivery flows line to line. This script takes that single file and produces what
build_voice.py would have: media/voice/<beat>.wav and media/voice/timing.json in the same
shape (words relative to their beat's start), so make_specs.py and build_video.py work as is.

Word times come from Whisper (large-v3-turbo, language hi) on the whole take, aligned back
onto the script's own words, so captions show the script's spelling. Beats are cut halfway
through the silence between lines, and no pause is longer than MAX_GAP. Each line's Whisper match is printed as the
pronunciation gate (>= 0.8, like check_hi.py).

A comment line "# HOLD 0.8" after a script line adds that much silence after its beat (a pause
for the laugh). Script lines are "[mood, pace] text" or, for a dialogue take (scripts/eleven_dialogue.py),
"[SPEAKER, mood, pace] text", one per beat, in order; other lines are ignored.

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
# Sourabh 2026-09-29: the whole-take delivery was too fast; slow calm lines, keep angry ones fast.
# v3 Text to Dialogue ignores the speed setting, so pace is applied here with ffmpeg atempo.
TEMPO = {"fast": 1.0, "normal": 0.95, "slow": 0.92}  # 0.9/0.85 was too slow (Sourabh)


def bare(t):
    """Keep letters, digits and Devanagari vowel signs; drop punctuation and spaces."""
    return "".join(c for c in t.lower() if unicodedata.category(c)[0] not in "PSZ")


def silences(take, d=0.2):
    """(start, end) of every real pause in the take, from ffmpeg silencedetect."""
    out = subprocess.run(["ffmpeg", "-i", str(take), "-af", f"silencedetect=n=-35dB:d={d}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)],
                    [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]))


def snap(t, quiet, reach=0.4):
    """Move a cut to the middle of the nearest real pause (Whisper word ends can be 0.2 s off,
    which cut a word in half); unchanged if no pause is within reach."""
    near = [q for q in quiet if q[0] - reach <= t <= q[1] + reach]
    if not near:
        return t  # always the middle of the pause: a cut 20 ms into it still clipped the word's tail
    a, b = min(near, key=lambda q: abs((q[0] + q[1]) / 2 - t))
    return (a + b) / 2


def transcribe(take, max_chunk=5.0):
    """Whisper word times for the whole take. Whisper can silently drop whole stretches of a
    long file (a 35 s dialogue take lost its first 8 s, and a 9 s chunk of it too), so cut the take at pauses into chunks
    of at most max_chunk seconds, transcribe each, and offset the times."""
    import mlx_whisper
    pauses = [(a + b) / 2 for a, b in silences(take, 0.25)]
    total, cuts, last = dur(take), [0.0], 0.0
    for i, p in enumerate(pauses):
        nxt = pauses[i + 1] if i + 1 < len(pauses) else total
        if nxt - last > max_chunk and p > last:
            cuts.append(p)
            last = p
    cuts.append(total)
    heard, tmp = [], take.parent / "_chunk.wav"
    for a, b in zip(cuts, cuts[1:]):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(take), "-ss", str(a), "-to", str(b), str(tmp)], check=True)
        tr = mlx_whisper.transcribe(str(tmp), language="hi", word_timestamps=True,
                                    path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
        heard += [{"w": w["word"].strip(), "s": a + float(w["start"]), "e": a + float(w["end"])}
                  for sg in tr["segments"] for w in sg.get("words", [])]
    tmp.unlink(missing_ok=True)
    return heard


def main():
    project, take, script, ids = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4:]
    parsed, holds, paces = [], {}, []
    for raw in script.read_text().splitlines():
        if m := re.match(r"\[(?:([A-Z]+), )?\w+, (\w+)\] (.+)", raw.strip()):
            # inline v3 audio tags ([sighs], [laughs]...) are performance cues, not words
            parsed.append((m.group(1), re.sub(r"\[[^\]]*\]\s*", "", m.group(3)).strip()))
            paces.append(m.group(2))
        elif h := re.match(r"#\s*(?:HOLD|LEAD)\s+([\d.]+)", raw.strip()):
            # after a line: silence after that beat; before the first line: extra lead-in
            # silence at the very start (an establishing shot before anyone speaks)
            holds[len(parsed) - 1] = float(h.group(1))
    speakers, lines = [p[0] for p in parsed], [p[1] for p in parsed]
    if len(lines) != len(ids):
        sys.exit(f"{len(lines)} script lines but {len(ids)} beat ids")

    heard = transcribe(take)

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
    quiet = silences(take, 0.1)
    spans, start = [], 0.0
    for k in range(len(lines)):
        if k + 1 < len(lines):
            e, s2 = per_line[k][-1]["e"], per_line[k + 1][0]["s"]
            gap = s2 - e
            end, nxt = (e + gap / 2, e + gap / 2) if gap <= MAX_GAP else (e + MAX_GAP / 2, s2 - MAX_GAP / 2)
            if gap <= MAX_GAP:
                end = nxt = snap(end, quiet)
            else:
                # long pause: trust the real silence over Whisper's word ends (which ran early
                # and clipped the tail of "doshi")
                q = [q for q in quiet if q[1] > e and e - 0.3 <= q[0] < s2]
                if q:
                    a, b = q[0]
                    end, nxt = a + min(MAX_GAP / 2, (b - a) / 2), b - min(MAX_GAP / 2, (b - a) / 2)
        else:
            e = per_line[k][-1]["e"]
            tail = [a for a, b in quiet if a >= e - 0.3]
            end, nxt = (min(total, tail[0] + 0.3) if tail else total), None  # through the last real sound
        spans.append((round(start, 3), round(end, 3)))
        start = nxt
    vdir = project / "media" / "voice"
    vdir.mkdir(parents=True, exist_ok=True)
    beats, t = [], 0.0
    for k, bid in enumerate(ids):
        s, e = spans[k]
        # the pace tag also sets playback speed (pitch kept): angry lines stay fast, calm ones slow
        tempo = TEMPO.get(paces[k], 1.0)
        lead = 0.15 + holds.get(-1, 0.0) if k == 0 else 0.0  # a breath before the first word, plus any LEAD
        fade = f"afade=t=in:d=0.02,afade=t=out:st={max(0, e - s - 0.03):.3f}:d=0.03"
        pad = ["-af", fade + (f",atempo={tempo}" if tempo != 1.0 else "") + (f",adelay={int(lead * 1000)}" if lead else "") + (f",apad=pad_dur={holds[k]}" if k in holds else "")]
        # seek on the input so filter times (the fade) start at 0 for this beat; an output-side
        # -ss kept the take's own clock and the fade silenced every beat after the first
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s), "-to", str(e), "-i", str(take),
                        *pad, "-ac", "1", "-ar", str(RATE), str(vdir / f"{bid}.wav")], check=True)
        d = round(dur(vdir / f"{bid}.wav"), 3)
        beats.append({"id": bid, "start": round(t, 3), "duration": d, **({"speaker": speakers[k]} if speakers[k] else {}),
                      "words": [{"w": w["w"], "s": round((w["s"] - s) / tempo + lead, 3), "e": round((w["e"] - s) / tempo + lead, 3), "seg": 0}
                                for w in per_line[k]]})
        print(f"  {bid:12} {d:6.2f}s  starts {t:6.2f}  (take {s:.2f} to {e:.2f})")
        t += d
    total = t
    (vdir / "timing.json").write_text(json.dumps(
        {"voice": f"elevenlabs:{take.name}", "total": round(total, 3), "beats": beats, "chapters": []},
        ensure_ascii=False, indent=1))
    print(f"\nTotal {total:.1f}s, {len(beats)} beats")


if __name__ == "__main__":
    main()
