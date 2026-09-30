#!/usr/bin/env python3
"""Mix the video's single audio track: voice on top, music ducked under it,
sound effects on the cues the scenes registered.

Reads media/voice/timing.json (beat order and starts), the beat wavs,
video/assets/sfx-cues.json (from scripts/collect_sfx.mjs) and the scene list
from build_video.py. Writes video/assets/audio/mix.wav, which the host plays
as its only audio clip, so voice, music and effects can never drift apart.

Levels: the voice is normalised so the finished mix reads about -14 LUFS,
YouTube's reference. The music is matched to the voice's
loudness, then follows a volume envelope drawn from the word timings: 20 dB
under the voice while anyone speaks, up to 13 dB under in pauses of 2 s or
more, 10 dB under before the first and after the last word. It dips fast
(0.25 s, just before a word) and comes back slowly (0.8 s), as editors ride it
by hand. A scene cue named "music-drop" (optional "d", default 1 s) cuts the
music to silence for a beat, for a reveal. The track is looped with 3 s
crossfades and trimmed from the front, so its real ending lands on the
video's last second.

Usage: python3 scripts/build_mix.py projects/<reel> [--music path.mp3] [--out file.wav] [--stem]
"""
import json
import math
import shutil
import struct
import wave
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_video import load, scene_list  # noqa: E402

SFX_LIB = Path.home() / ".agents/skills/media-use/audio/assets/sfx"
DEFAULT_MUSIC = Path(__file__).parent.parent / "brand/music/wallpaper-kevinmacleod.mp3"

# music level in dB relative to the voice, and the envelope's timing (seconds)
# voice loudness per channel: as a stereo mix it reads 3 LU higher, -14, YouTube's reference
VOICE = -17
# reels: music sits closer under the voice than on YouTube (research: 12 to 14 dB under)
SPEECH, PAUSE, EDGE, DROP = -15, -12, -9, -60
MIN_PAUSE, ATTACK, LEAD, HOLD, RELEASE, XFADE = 2.0, 0.25, 0.1, 0.3, 0.8, 3
ENV_RATE = 1000


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2500:])
    return r


def probe_len(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).stdout)


def loudness(f):
    r = run(["ffmpeg", "-i", str(f), "-af", "ebur128", "-f", "null", "-"])
    return float([l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])


def prepare_music(music, total, work):
    """Loop the track with crossfades until it covers the video, matched to
    the voice's loudness. Returns (wav, seconds to skip so it ends on time)."""
    # most tracks carry a long decay and silence at the ends: it would leave a
    # hole at every loop, so cut where the music is still playing; the final
    # fade makes the ending
    raw = probe_len(music)
    if abs(raw - total) <= 1.0:
        # built to the reel's length (the reel skill's rule): play it once as it is, never trim or
        # loop it (a trim once made reel two's 68.38 s track 67.26 s and the mixer looped it)
        out = work / "music.wav"
        gain = VOICE + 3 - loudness(music)
        run(["ffmpeg", "-v", "error", "-y", "-i", str(music), "-af",
             f"volume={gain:.2f}dB,apad=whole_dur={total:.3f}", "-ar", "48000", "-ac", "2", str(out)])
        return out, max(0.0, probe_len(out) - total)
    trim = "silenceremove=start_periods=1:start_threshold={}dB"
    clean = work / "music-trimmed.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(music), "-af",
         f"{trim.format(-50)},areverse,{trim.format(-28)},areverse",
         "-ar", "48000", "-ac", "2", str(clean)])
    if probe_len(clean) < 4 * XFADE:
        sys.exit(f"{music.name}: under {4 * XFADE} s of music after trimming silence, too short to loop")
    n = max(1, math.ceil((total - XFADE) / (probe_len(clean) - XFADE)))
    ins = sum((["-i", str(clean)] for _ in range(n)), [])
    chain, last = [], "[0:a]"
    for k in range(1, n):
        chain.append(f"{last}[{k}:a]acrossfade=d={XFADE}:c1=qsin:c2=qsin[x{k}]"); last = f"[x{k}]"
    gain = VOICE + 3 - loudness(clean)
    chain.append(f"{last}volume={gain:.2f}dB,aresample=48000[m]")
    out = work / "music.wav"
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(chain), "-map", "[m]", "-ac", "2", str(out)])
    return out, probe_len(out) - total


def music_envelope(timing, drops, total, out):
    """Write the music's volume curve as a 1 kHz wav, from the word timings."""
    words = sorted((b["start"] + w["s"], b["start"] + w["e"]) for b in timing["beats"] for w in b["words"])
    speech = []
    for s, e in words:
        if speech and s - speech[-1][1] < MIN_PAUSE:
            speech[-1][1] = max(speech[-1][1], e)
        else:
            speech.append([s, e])
    pts = [(0.0, EDGE)]
    for i, (s, e) in enumerate(speech):
        pts += [(s - LEAD - ATTACK, pts[-1][1]), (s - LEAD, SPEECH), (e + HOLD, SPEECH),
                (e + HOLD + RELEASE, EDGE if i == len(speech) - 1 else PAUSE)]
    pts.append((total, pts[-1][1]))
    pts = [(max(0.0, t), db) for t, db in pts]
    frames, j = bytearray(), 0
    for i in range(int(total * ENV_RATE) + 1):
        t = i / ENV_RATE
        while j < len(pts) - 2 and pts[j + 1][0] <= t:
            j += 1
        (t0, a), (t1, b) = pts[j], pts[j + 1]
        db = b if t1 <= t0 or t >= t1 else a + (b - a) * (t - t0) / (t1 - t0)
        for dt, d in drops:  # a reveal: silence, snapping out and easing back
            if dt - 0.15 <= t < dt + d + 0.6:
                k = min(1, (t - dt + 0.15) / 0.15, (dt + d + 0.6 - t) / 0.6)
                db += (DROP - db) * max(0.0, k)
        frames += struct.pack("<h", int(32767 * 10 ** (db / 20)))
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(ENV_RATE); w.writeframes(bytes(frames))


def main():
    project = Path(sys.argv[1])
    music = Path(sys.argv[sys.argv.index("--music") + 1]) if "--music" in sys.argv else DEFAULT_MUSIC
    v, timing, splits = load(project)
    total = timing["total"]
    out = v / "assets/audio"; out.mkdir(parents=True, exist_ok=True)
    dest = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else out / "mix.wav"
    work = project / "media/mix"; work.mkdir(parents=True, exist_ok=True)

    # 1. voice: the beats back to back, loudness normalised
    lst = work / "voice.txt"
    lst.write_text("".join(f"file '{(project / 'media/voice' / (b['id'] + '.wav')).resolve()}'\n" for b in timing["beats"]))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-af", f"loudnorm=I={VOICE}:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "1", str(work / "voice.wav")])

    # 2. cues: scene-relative times to absolute
    cues = json.loads((v / "assets/sfx-cues.json").read_text())
    events, drops, prev_graphic = [], [], None
    for sid, b, s, e in scene_list(v, timing, splits):
        start = b["start"] + s
        for c in cues.get(sid, []):
            if c["name"] == "music-drop":
                drops.append((start + c["t"], c.get("d", 1.0)))
            else:
                events.append((start + c["t"], c["name"], c.get("gain", 0.5)))
        # a soft whoosh wherever the picture switches between Console and graphics:
        # a scene with no scenes/<id>.js is a hand-built motion graphic
        g = not (v / "scenes" / f"{sid}.js").exists()
        if prev_graphic is not None and g != prev_graphic:
            events.append((max(0, start - 0.12), "whoosh-short", 0.35))
        prev_graphic = g
    events.sort()
    names = sorted({n for _, n, _ in events})
    sfx_dir = out / "sfx"; sfx_dir.mkdir(exist_ok=True)
    for n in names:
        # the reel's own sounds (media/sfx, with CREDITS.md) first, then the shared library
        own = project / "media/sfx" / f"{n}.mp3"
        shutil.copy(own if own.exists() else SFX_LIB / f"{n}.mp3", sfx_dir / f"{n}.mp3")

    # 3. music: looped to length, ending on time, riding the envelope
    mwav, skip = prepare_music(music, total, work)
    music_envelope(timing, drops, total, work / "envelope.wav")

    # 4. one ffmpeg graph: music + every effect + voice
    inputs = ["-i", str(work / "voice.wav"), "-i", str(mwav), "-i", str(work / "envelope.wav")]
    for n in names:
        inputs += ["-i", str(sfx_dir / f"{n}.mp3")]
    f = [
        # mono to stereo at full level: the default upmix drops each side 3 dB
        "[0:a]pan=stereo|c0=c0|c1=c0[vo]",
        f"[1:a]atrim=start={skip:.3f},asetpts=PTS-STARTPTS,atrim=0:{total}[m0]",
        "[2:a]aresample=48000,pan=stereo|c0=c0|c1=c0[env]",
        f"[m0][env]amultiply,afade=t=in:d=1.5,afade=t=out:st={total - 3}:d=3[mus]",
    ]
    if "--stem" in sys.argv:  # the music alone, to check the envelope by measurement
        f.append("[vo]anullsink"); f += [f"[{k + 3}:a]anullsink" for k in range(len(names))]
        (work / "graph.txt").write_text(";\n".join(f))
        run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", str(work / "graph.txt"),
             "-map", "[mus]", "-ar", "48000", str(dest)])
        return print(f"  music stem {dest}")
    mix = ["[vo]", "[mus]"]
    for k, n in enumerate(names):
        evs = [(t, g) for t, nn, g in events if nn == n]
        f.append(f"[{k + 3}:a]aresample=48000,asplit={len(evs)}" + "".join(f"[s{k}_{i}]" for i in range(len(evs))))
        for i, (t, g) in enumerate(evs):
            ms = int(t * 1000)  # 0.78: the level video two was reviewed at, voice now at full stereo level
            f.append(f"[s{k}_{i}]volume={g * 0.78:.3f},adelay={ms}|{ms}[e{k}_{i}]")
            mix.append(f"[e{k}_{i}]")
    f.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,alimiter=limit=0.84:level=0,"
             f"atrim=0:{total}[out]")
    (work / "graph.txt").write_text(";\n".join(f))
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", str(work / "graph.txt"),
         "-map", "[out]", "-ar", "48000", "-ac", "2", str(dest)])
    r = run(["ffmpeg", "-i", str(dest), "-af", "ebur128", "-f", "null", "-"])
    lufs = [l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1].strip()
    print(f"  {dest.name} {total:.1f}s, {len(events)} effect cues over {len(names)} sounds, "
          f"{len(drops)} music drops, loudness {lufs}")


if __name__ == "__main__":
    main()
