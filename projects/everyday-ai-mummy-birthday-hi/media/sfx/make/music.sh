#!/bin/sh
# Build ../../music/music-bumbly-gymnopedie-agenda.mp3: exactly T s, one file for build_mix.py --music.
# A = "Bumbly March", B = "Gymnopedie No. 1", C = "Hidden Agenda" (Kevin MacLeod, incompetech.com,
# CC BY 4.0). Expects the three incompetech MP3s in ../../music/src/ (not kept in git; URLs in
# ../../music/CREDITS.md).
#
# A and B each run on their own continuous clock: at reel time t, A plays Bumbly March at t + A0 and
# B plays Gymnopedie at t + B0 (A0, B0 = each track's first note), so every return is the same piece
# coming back, not a restart. Three full-length stems, each with a qsin gain curve, summed.
# Crossfades 0.6 s (qsin, equal power), centred on the storyboard's points (variables below).
# C (from its first note, 0.48 s) lands its first note on the B to C centre, 58.50. The mixer's
# music-drop (53.10 d 5.6) holds everything silent to 58.70 and eases back by 59.30, so C is what
# comes back.
#
# Levels: static gains from measured LUFS over the windows each track is heard in (ebur128):
# A body (19.55 to 51.4) about -16.7, A hook (0 to 13.8) -22.4 (Bumbly's quiet first strain),
# B -19.8 (-18.9 to -18.0 in its windows, so +3.0), C -22.6. A body, B and C to -16 LUFS;
# the hook window to -18 (lifted 4.4 dB, kept 2 dB under the body so "Arre!" opens up). Limiter at -1 dBFS.
# The end: a 1.5 s fade down by 6 dB, NOT to silence (build_mix.py trims a tail below -28 dBFS and
# would then loop a short file); the mixer adds its own fade. The last lines check that trim:
# it comes out 69.779 (the last 3 ms of Hidden Agenda fall below -28 dBFS), and build_mix.py plays
# any file within 1 s of the reel as it is, with no trim, so that 4 ms never matters.
set -e
cd "$(dirname "$0")/../../music"
OUT=music-bumbly-gymnopedie-agenda.mp3
T=69.783
# crossfade centres: A>B her sigh, B>A "Arre!", A>B crayon card, B>A "Aaj phir se", A>B "Jo yaad aaye", B>C freeze
X1=13.50; X2=19.85; X3=27.15; X4=30.30; X5=51.10; X6=58.50
XF=0.6
A0=0.07; B0=0.02; C0=0.48
GA1=4.4; GA=0.7; GB=3.0; GC=6.6

FILTER=$(python3 - <<EOF
T,XF=$T,$XF
X=[$X1,$X2,$X3,$X4,$X5,$X6]
h=XF/2
def r(c): return f"clip((t-{c-h:.3f})/{XF},0,1)"
def fin(c): return f"sin(PI/2*{r(c)})"
def fout(c): return f"cos(PI/2*{r(c)})"
db=lambda g: f"{10**(g/20):.4f}"
A=f"{db($GA1)}*{fout(X[0])}+{db($GA)}*({fin(X[1])}*{fout(X[2])}+{fin(X[3])}*{fout(X[4])})"
B=f"{db($GB)}*({fin(X[0])}*{fout(X[1])}+{fin(X[2])}*{fout(X[3])}+{fin(X[4])}*{fout(X[5])})"
C=f"{db($GC)}*{fin(X[5])}"
cstart=X[5]-h          # C stem starts here, from source C0-h, so its first note sits on X6
tail=f"if(gt(t,{T-1.5:.3f}),pow(10,-0.3*(t-{T-1.5:.3f})/1.5),1)"
print(f"[0:a]atrim=start=$A0,asetpts=PTS-STARTPTS,apad=whole_dur={T},volume='{A}':eval=frame[a];"
      f"[1:a]atrim=start=$B0,asetpts=PTS-STARTPTS,apad=whole_dur={T},volume='{B}':eval=frame[b];"
      f"[2:a]atrim=start={$C0-h:.3f},asetpts=PTS-STARTPTS,adelay={int(cstart*1000)}:all=1,volume='{C}':eval=frame[c];"
      f"[a][b][c]amix=inputs=3:normalize=0:duration=longest,volume='{tail}':eval=frame,"
      f"alimiter=limit=0.89:level=false:attack=1,atrim=0:{T}[m]")
EOF
)
for f in Bumbly_March Gymnopedie_No_1 Hidden_Agenda; do
  ffmpeg -v error -y -i src/$f.mp3 -ar 48000 -ac 2 src/$f.wav
done
ffmpeg -v error -y -i src/Bumbly_March.wav -i src/Gymnopedie_No_1.wav -i src/Hidden_Agenda.wav \
  -filter_complex "$FILTER" -map "[m]" -ar 48000 -ac 2 src/music.wav
ffmpeg -v error -y -i src/music.wav -c:a libmp3lame -b:a 192k -t $T $OUT
for f in src/music.wav $OUT; do echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)"; done
ffmpeg -v error -y -i $OUT -af "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-28dB,areverse" -ar 48000 -ac 2 src/trimcheck.wav
echo "after build_mix's silence trim: $(ffprobe -v error -show_entries format=duration -of csv=p=0 src/trimcheck.wav) (must be $T)"
