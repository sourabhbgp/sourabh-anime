#!/usr/bin/env python3
"""Narration audio and word timings, one file per beat.

Reads <project>/narration.json: beats, each a list of segments with the pause
that follows it. Every segment is synthesized separately with Edge TTS, which
returns word boundaries alongside the audio, so captions and on-screen cues
come from the same call that makes the voice. Written pauses (the silence after
"Will these land in spam?") are real silence between segments, not hoped-for
TTS phrasing.

Writes media/voice/<beat>.wav, and media/voice/timing.json with each beat's
start, duration, and every word's absolute time, with punctuation restored.
That file is the single clock the composition builder and captions read.

Swapping in a human voice later: replace the wavs, re-derive word times with a
forced aligner, keep timing.json's shape.

Two engines, chosen by "engine" in narration.json:
  edge     (default) Edge TTS, word boundaries from the same call. Video two.
  voxcpm2  the channel voice: VoxCPM2 cloning brand/voice/reference.flac, word
           times from mlx-whisper aligned back onto the script's own words. Each
           segment may carry a "tone" (how to say it); "tempo" (e.g. 0.93) sets the
           pace for the whole narration. Write one phrase per segment and let the
           pauses follow the meaning: that is what makes it sound human.
           Respellings in brand/voice/pronunciations.json change what is spoken,
           never the captions.

Usage:
    .venv/bin/python scripts/build_voice.py projects/<reel> [--only 05-dont]        # edge
    .venv-voice/bin/python scripts/build_voice.py projects/<reel> [--only 05-dont]  # voxcpm2
"""
import argparse
import asyncio
import difflib
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HNS = 1e7
RATE = 48000


async def synth(text, voice, rate, out):
    import edge_tts
    comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words = []
    with open(out, "wb") as f:
        async for ch in comm.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / HNS
                words.append({"w": ch["text"], "s": round(s, 3), "e": round(s + ch["duration"] / HNS, 3)})
    return words


ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "brand" / "voice" / "reference.flac"
PRON = ROOT / "brand" / "voice" / "pronunciations.json"
_vox = {}


def bare(t):
    return "".join(c for c in t.lower() if c.isalnum())


def respell(text):
    """Synthesis-only respellings, whole words, case kept loose."""
    if not PRON.exists():
        return text
    table = {k.lower(): v for k, v in json.loads(PRON.read_text()).items()}
    out = []
    for tok in text.split():
        core = tok.strip(".,:;!?\"'()")
        rep = table.get(core.lower())
        out.append(tok.replace(core, rep) if rep else tok)
    return " ".join(out)


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def num_words(n):
    """1234 -> ['one', 'thousand', 'two', 'hundred', 'thirty', 'four'] (no 'and')."""
    if n < 20:
        return [ONES[n]]
    if n < 100:
        return [TENS[n // 10]] + (num_words(n % 10) if n % 10 else [])
    if n < 1000:
        return [ONES[n // 100], "hundred"] + (num_words(n % 100) if n % 100 else [])
    return num_words(n // 1000) + ["thousand"] + (num_words(n % 1000) if n % 1000 else [])


def spell_numbers(heard):
    """Whisper writes "500" where the script says "five hundred": expand digit
    tokens into words, sharing the token's time span, so matching and timing
    work on the same words the script has."""
    out = []
    for h in heard:
        core = bare(h["w"])
        if core.isdigit() and len(core) < 7:
            ws = num_words(int(core))
            step = (h["e"] - h["s"]) / len(ws)
            out += [{"w": w, "s": h["s"] + k * step, "e": h["s"] + (k + 1) * step} for k, w in enumerate(ws)]
        else:
            out.append(h)
    return out


def align(script, heard):
    """Put Whisper's times onto the script's own tokens. Unheard tokens are
    interpolated between their neighbours, so every script word gets a time."""
    toks = script.split()
    a = [bare(t) for t in toks]
    b = [bare(h["w"]) for h in heard]
    times = [None] * len(toks)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            h = heard[blk.b + k]
            times[blk.a + k] = (h["s"], h["e"])
    end = heard[-1]["e"] if heard else 0.0
    for i in range(len(toks)):
        if times[i] is None:
            prev = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0)
            nxt = next((times[j][0] for j in range(i + 1, len(toks)) if times[j]), end)
            gap = [j for j in range(i, len(toks)) if times[j] is None]
            run = len(gap) if gap == list(range(i, i + len(gap))) else 1
            step = max(nxt - prev, 0.0) / (run + 1)
            times[i] = (prev + step * 0.5, prev + step)
    return [{"w": t, "s": round(s, 3), "e": round(e, 3)} for t, (s, e) in zip(toks, times)]


def synth_vox(text, out, tone=None, tempo=1.0):
    """Clone the channel voice for one segment, in the tone asked for ("tone" in
    narration.json, VoxCPM2's controllable cloning), trimmed to the speech, slowed
    or sped by `tempo` (pitch kept), then timed by Whisper. Regenerate (up to 3
    takes) when the transcript drops or repeats words; cut stray sounds the model
    sometimes adds after the last word."""
    import numpy as np
    import soundfile as sf
    import mlx_whisper
    if "m" not in _vox:
        from mlx_audio.tts.utils import load
        _vox["m"] = load("mlx-community/VoxCPM2-8bit")
    m = _vox["m"]
    sr = m.sample_rate
    spoken = respell(text)
    best = None
    for take in range(3):
        res = list(m.generate(text=spoken, ref_audio=str(REF), instruct=tone, inference_timesteps=20))
        audio = np.concatenate([np.array(r.audio) for r in res]).astype(np.float32)
        idx = np.where(np.abs(audio) > 0.01)[0]
        if len(idx):
            audio = audio[max(0, idx[0] - int(0.03 * sr)):idx[-1] + int(0.08 * sr)]
        raw = str(out) + ".raw.wav"
        sf.write(raw, audio, sr)
        if abs(tempo - 1.0) > 1e-3:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"atempo={tempo}", "-ar", str(sr),
                            str(out)], check=True)
        else:
            Path(raw).replace(out)
        Path(raw).unlink(missing_ok=True)
        tr = mlx_whisper.transcribe(str(out), path_or_hf_repo="mlx-community/whisper-small-mlx",
                                    word_timestamps=True, language="en")
        heard = [{"w": w["word"].strip(), "s": float(w["start"]), "e": float(w["end"])}
                 for sg in tr["segments"] for w in sg.get("words", [])]
        heard = spell_numbers(heard)
        sm = difflib.SequenceMatcher(None, [bare(t) for t in spoken.split()],
                                     [bare(h["w"]) for h in heard], autojunk=False)
        ratio = sm.ratio()
        # stray sounds after the script's last word: cut them off
        blocks = [b for b in sm.get_matching_blocks() if b.size]
        # only when the script's own last word was heard; a misheard last word ("Appify") is not a stray
        if blocks and blocks[-1].a + blocks[-1].size == len(spoken.split()):
            last = blocks[-1].b + blocks[-1].size - 1
            if last < len(heard) - 1:
                a, _ = sf.read(str(out), dtype="float32")
                cut = int((heard[last]["e"] + 0.12) * sr)
                if cut < len(a):
                    fade = min(int(0.06 * sr), cut)
                    a = a[:cut].copy()
                    a[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
                    sf.write(str(out), a, sr)
                heard = heard[:last + 1]
                ratio = difflib.SequenceMatcher(None, [bare(t) for t in spoken.split()],
                                                [bare(h["w"]) for h in heard], autojunk=False).ratio()
        a, _ = sf.read(str(out), dtype="float32")
        if best is None or ratio > best[0]:
            best = (ratio, a, heard)
        if ratio >= 0.9:
            break
        print(f"    retake {take + 1}: transcript match {ratio:.2f}")
    ratio, audio, heard = best
    sf.write(str(out), audio, sr)
    if ratio < 0.9:
        print(f"    WARNING: best take matches the script at {ratio:.2f}; listen to {Path(out).name}")
    return align(text, heard)


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", str(p)], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def repunctuate(words, text):
    """Edge reports bare words. Copy the source tokens back on, so captions keep
    their full stops. Falls back to bare words if the two ever disagree."""
    toks = text.split()
    bare = lambda t: "".join(c for c in t.lower() if c.isalnum())
    if len(toks) == len(words) and all(bare(t) == bare(w["w"]) for t, w in zip(toks, words)):
        return [dict(w, w=t) for t, w in zip(toks, words)]
    # Edge sometimes splits or merges tokens ("twenty six"); align greedily.
    out, j = [], 0
    for w in words:
        while j < len(toks) and not bare(toks[j]):
            j += 1
        if j < len(toks) and bare(toks[j]).startswith(bare(w["w"])) and bare(w["w"]):
            out.append(dict(w, w=toks[j] if bare(toks[j]) == bare(w["w"]) else w["w"]))
            if bare(toks[j]) == bare(w["w"]):
                j += 1
        else:
            out.append(w)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", type=Path)
    ap.add_argument("--only")
    a = ap.parse_args()
    spec = json.loads((a.project / "narration.json").read_text())
    engine = spec.get("engine", "edge")
    voice, rate = spec.get("voice", "voxcpm2:reference.flac"), spec.get("rate", "+0%")
    key = "edge"
    if engine != "edge":
        pron = hashlib.sha1(PRON.read_bytes()).hexdigest()[:8] if PRON.exists() else "none"
        key = f"{engine}:{hashlib.sha1(REF.read_bytes()).hexdigest()[:12]}:{pron}:t{spec.get('tempo', 1.0)}"
    vdir = a.project / "media" / "voice"
    seg_dir = vdir / "segments"
    seg_dir.mkdir(parents=True, exist_ok=True)

    beats, t = [], 0.0
    for b in spec["beats"]:
        parts, words, off = [], [], 0.0
        for i, sg in enumerate(b["segments"]):
            mp3 = seg_dir / f"{b['id']}-{i}.{'mp3' if engine == 'edge' else 'wav'}"
            wj = seg_dir / f"{b['id']}-{i}.json"
            meta = json.loads(wj.read_text()) if wj.exists() else {}
            cached = (meta.get("text") == sg["text"] and meta.get("key", "edge") == key
                      and meta.get("tone") == sg.get("tone") and mp3.exists())
            if (a.only in (None, b["id"])) and not cached:
                if engine == "edge":
                    ws = asyncio.run(synth(sg["text"], voice, rate, mp3))
                else:
                    ws = synth_vox(sg["text"], mp3, sg.get("tone"), spec.get("tempo", 1.0))
                wj.write_text(json.dumps({"text": sg["text"], "key": key, "tone": sg.get("tone"), "words": ws}))
            ws = json.loads(wj.read_text())["words"]
            d = dur(mp3)
            for w in (repunctuate(ws, sg["text"]) if engine == "edge" else ws):
                words.append({"w": w["w"], "s": round(off + w["s"], 3), "e": round(off + w["e"], 3), "seg": i})
            parts.append((mp3, sg.get("pause", 0.3)))
            off += d + sg.get("pause", 0.3)
        # one wav per beat: segments with their pauses as true silence
        inputs, filt = [], []
        for k, (mp3, pause) in enumerate(parts):
            inputs += ["-i", str(mp3)]
            filt.append(f"[{k}:a]aresample={RATE},apad=pad_dur={pause}[p{k}]")
        filt.append("".join(f"[p{k}]" for k in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1[out]")
        wav = vdir / f"{b['id']}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt),
                        "-map", "[out]", "-ac", "1", "-ar", str(RATE), str(wav)], check=True)
        d = round(dur(wav), 3)
        beats.append({"id": b["id"], "start": round(t, 3), "duration": d,
                      "words": [dict(w, s=round(w["s"], 3), e=round(w["e"], 3)) for w in words]})
        print(f"  {b['id']:12} {d:6.2f}s  starts {int(t)//60}:{int(t)%60:02d}  {len(words)} words")
        t += d

    starts = {b["id"]: b["start"] for b in beats}
    chapters = [{"title": c["title"], "at": starts[c["at"]]} for c in spec.get("chapters", []) if isinstance(c, dict)]
    (vdir / "timing.json").write_text(json.dumps({"voice": voice, "total": round(t, 3),
                                                   "beats": beats, "chapters": chapters}, indent=1))
    print(f"\nTotal {int(t)//60}:{int(t)%60:02d} ({t:.1f}s). Chapters:")
    for c in chapters:
        print(f"  {int(c['at'])//60}:{int(c['at'])%60:02d}  {c['title']}")


if __name__ == "__main__":
    sys.exit(main())
