"""Ep 02: lay the free fallback music onto the no-music cut.

Hard drop: the first piano note of "Heartbreaking" (source 1.30 s) lands on music_in (the first brush stroke on the
barber's arm, from final/timing.json). Music plays to the end and fades out over the last FADE_OUT s (the reel loops
to S1-01a). The room bed + foley from the no-music cut stay as they are, ducked BED_DUCK dB under the music (it never
disappears). Then two-pass linear loudnorm to TARGET LUFS, true peak TP.

Run: .venv-voice/bin/python final/mix_music.py   (from the repo root or anywhere)
Out: final/out/final-v1-music.mp4 (video stream copied), final/out/music-mix.wav, final/out/music-stem.wav
"""
import json, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parent
NOMUSIC = D / "out/final-v1-nomusic.mp4"
MUSIC = D / "music/heartbreaking-kevinmacleod.mp3"
OUT = D / "out/final-v1-music.mp4"
WAV = D / "out/music-mix.wav"
STEM = D / "out/music-stem.wav"

NOTE_SRC = 1.38      # first piano note attack in the source (measured at 10 ms)
PRE = 0.03           # start reading this much before the note, so its attack is whole
MUSIC_GAIN_DB = float(sys.argv[1]) if len(sys.argv) > 1 else 16.0  # source piano is quiet (about -35 dB RMS); 16 puts it over the bed in 300 Hz-4 kHz
BED_DUCK = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
FADE_OUT = 1.2
TARGET, TP = -15.0, -2.0


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).stdout)


t = json.loads((D / "timing.json").read_text())
fps = t.get("fps", 30)
mi = t["music_in"]
t_in = mi / fps if isinstance(mi, int) or float(mi) > 60 else float(mi)   # frame number or seconds
T = dur(NOMUSIC)
t0 = t_in - PRE
mlen = T - t0
print(f"music_in {t_in:.3f} s, reel {T:.3f} s, music {mlen:.2f} s")

# Phrase 2 (source 7.60) should enter on the wet-eyes cut (shot 08r1): cut that much of phrase 1's decay tail
# (source 5.6 on, quiet ringing) with a 0.25 s crossfade, so the piano never drops out under the ending.
P2_SRC = 7.65
wet = next(s["start"] for s in t["shots"] if s["id"] == "08r1") - 0.05
CUT_A = 5.6
cut = max(0.0, (t_in + P2_SRC - NOTE_SRC) - wet)
CUT_B = CUT_A + cut
XF = 0.25
print(f"phrase 2 lands {t_in + P2_SRC - NOTE_SRC - cut:.3f} s (cut {cut:.2f} s of decay)")
s0 = NOTE_SRC - PRE
fc_m = (f"[1:a]asplit[ma][mb];[ma]atrim=start={s0}:end={CUT_A + XF / 2},asetpts=PTS-STARTPTS[pa];"
        f"[mb]atrim=start={CUT_B - XF / 2},asetpts=PTS-STARTPTS[pb];[pa][pb]acrossfade=d={XF}:c1=qsin:c2=qsin,"
        f"atrim=duration={mlen},aresample=48000,"
        f"aformat=channel_layouts=stereo,volume={MUSIC_GAIN_DB}dB,afade=t=in:d=0.015,"
        f"afade=t=out:st={mlen - FADE_OUT}:d={FADE_OUT}:curve=qsin,adelay={int(round(t0 * 1000))}:all=1,"
        f"apad=whole_dur={T}[m]")
# bed: glides down BED_DUCK dB across 0.4 s from the drop
duck = f"volume='if(lt(t,{t0}),1,if(lt(t,{t0 + 0.4}),1-(1-pow(10,-{BED_DUCK}/20))*(t-{t0})/0.4,pow(10,-{BED_DUCK}/20)))':eval=frame"
fc_b = f"[0:a]aresample=48000,aformat=channel_layouts=stereo,{duck}[b]"
run(["ffmpeg", "-v", "error", "-y", "-i", str(NOMUSIC), "-i", str(MUSIC), "-filter_complex",
     fc_m + ";" + fc_b + ";[m]asplit[m1][m2];[b][m1]amix=inputs=2:normalize=0:duration=first[pre]",
     "-map", "[pre]", "-t", str(T), "-c:a", "pcm_s24le", str(WAV) + ".pre.wav",
     "-map", "[m2]", "-t", str(T), "-c:a", "pcm_s24le", str(STEM)])

# two-pass linear loudnorm
m = run(["ffmpeg", "-hide_banner", "-i", str(WAV) + ".pre.wav", "-af",
         f"loudnorm=I={TARGET}:TP={TP}:LRA=11:print_format=json", "-f", "null", "-"]).stderr
j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
ln = (f"loudnorm=I={TARGET}:TP={TP}:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
      f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
run(["ffmpeg", "-v", "error", "-y", "-i", str(WAV) + ".pre.wav", "-af", ln + ",aresample=192000,alimiter=limit=0.708:attack=1:release=150:level=false,aresample=48000",
     "-c:a", "pcm_s24le", str(WAV)])
Path(str(WAV) + ".pre.wav").unlink()

run(["ffmpeg", "-v", "error", "-y", "-i", str(NOMUSIC), "-i", str(WAV), "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(OUT)])
print("wrote", OUT)
