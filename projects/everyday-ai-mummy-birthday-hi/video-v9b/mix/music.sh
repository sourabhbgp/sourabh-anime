#!/bin/zsh
# VERSION B FINAL (2026-10-03, copied from video-v8/mix/music.sh): one continuous bed for B -> video-v9b/mix/music-full.wav.
#   No hook (Sourabh dropped it): the light cue starts at 0 exactly as in A. B differs from A only in its timeline (short S2:
#   S3 onward 6.72 s earlier), read from video-v9b/voice/assembly-b.json, and in the LIGHT_FILL windows (light-cue time = B time).
# A notes follow (reel times in them are A times).
# One continuous music bed for the whole of part 1 -> video-v8/mix/music-full.wav (ducked under the voice).
#   LIGHT (Touching Moments Two - Higher; was hand-trolley.mp3) from reel 0, fades out (qsin) HT_OUT_S..HT_OUT_E;
#   SAD (from SAD_OFF s into the track) fades in (qsin) from SAD_IN for SAD_FADE s, OVERLAPPING the Hand Trolley fade
#   (equal-power crossfade, no dead air), and runs on through S5 to S7 under the ducking;
#   at S8 start crossfades (qsin, XF_D s) into END. If END == SAD no restart happens: the cue just keeps running (END_TRIM dB lift).
# Levelling (2026-10-02): Sad Trio's own dynamics are uneven (a 3 s silent intro, single piano notes that bloom and decay,
#   phrase ends near silence). The sad cue goes through LEV (two slow compressors) with a PRE s pre-roll so the leveller has
#   settled before the cue starts, then is set to SAD_LUFS integrated. Result: short-term loudness within about +-3 dB.
#   SAD_OFF=35.6 starts on the soft tail of a note under the Hand Trolley fade; its first full note lands on the S4 cut (reel 49.0),
#   still half faded in (chosen by measuring momentary loudness across the join for offsets 34.5, 35.2, 35.6).
# Ducking: duck_expr.py on voice-full.wav (GAP dB in gaps, SP dB under speech before S4, SP_SAD after, 0.5 s ramps; pauses of
#   0.25 to 1.2 s inside speech lift partly to GAP-4 dB with 0.3 s ramps) plus SILENT_UP dB extra in the silent
# sad scenes S4 and S6 (windows read from assembly.json; the music carries them).
# Targets (dialogue short-term about -19 LUFS before loudnorm): silent S4/S6 about 6 dB under, gaps about 8 under, speech 15 to 18 under.
set -e
cd ${0:A:h}/../..
M=media/music
W=video-v9b/mix
LIGHT=${LIGHT:-$M/touching-moments-two.mp3}   # Sourabh 2026-10-02: Touching Moments Two - Higher instead of Hand Trolley
SAD=${SAD:-$M/sad-trio.mp3}   # Sourabh 2026-10-02: Sad Trio instead of Heartbreaking
END=${END:-$SAD}
VOICE=video-v9b/voice/voice-full-b.wav
# the light cue is levelled to -22.5 LUFS (Hand Trolley's level, which the ducking was tuned on)
# LIGHT_OFF (2026-10-02): the light cue starts 0.8 s into Touching Moments Two. From 0 its quietest stretch (track 20.8 to 22.8,
#   -45 to -57 LUFS momentary, a rest between phrases) landed on her 0.57 s laugh pause in S2 (reel 21.8 to 22.37) and the mix
#   fell to about -57 dB. At 0.8 that pause gets the next phrase (-26 to -30) and S1's silent beat (reel 12 to 14.6) gains too;
#   the cost is a softer last 0.7 s before the S2 join (offsets 0 to 6 s compared on every voice pause up to reel 46).
LIGHT_OFF=${LIGHT_OFF:-0.8}
ffmpeg -y -hide_banner -loglevel error -ss $LIGHT_OFF -i $LIGHT -af "loudnorm=I=-22.5:TP=-2,aresample=48000,afade=t=in:d=0.3" -ac 2 $W/light-lev.wav
# LIGHT_FILL (2026-10-02, full review of part 1): the piano has a rest between phrases about every 6 to 8 s. Where one lands on
#   a gap, a scene join or long ducked speech the music fell to -40 to -49 LUFS momentary in this stem (reel 5.5 to 6.4 S1 hold,
#   19.1 S1/S2 join, 40.0 S2/S3 join, 10.7 to 12.2 and 33.9 to 34.7 under speech). light_fill.py crossfades in a soft wash of the
#   same cue (long dark reverb, gain-ridden to FILL_DB RMS with a 0.25 s look-ahead so note onsets are never boosted) over each
#   window (reel time, 0.45 s qsin ramps; "@dB" sets one window's own level: the S1 hold gap is short, so it sits higher). No offset search fixed them all (0 to 15 s tried; the best worst case was -39).
#   The S3/S4 turn rest (reel 47.9 to 49.3) stays: the dip into S4 is intended.
# B windows (B time = light-cue time): S1's three are A's; then measured on the B stem: 24.4-26.4 (S2: her question to Ask
#   Maps, the 0.4 s gap at 24.98), 29.0-31.0 (under Ask Maps), 33.3-34.9 (the S2/S3 join at 33.41; the same rest A filled),
#   38.7-40.5 (S3 "baad mein" at 39.01).
LIGHT_FILL=${LIGHT_FILL:-3.6-6.6@-24,10.4-12.4,18.4-22.0,24.4-26.4,29.0-31.0,33.3-34.9,38.7-40.5}; FILL_DB=${FILL_DB:--28}
[[ -n "$LIGHT_FILL" ]] && { /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-v9b/mix/light_fill.py $W/light-lev.wav $W/light-fill.wav "$LIGHT_FILL" $FILL_DB 30 && mv $W/light-fill.wav $W/light-lev.wav; }
TOTAL=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $VOICE)
# scene starts from assembly.json: S4 S5 S6 S7 S8
read S4 S5 S6 S7 S8 <<< $(python3 - <<'PY'
import json
a = json.load(open("video-v9b/voice/assembly-b.json"))
sc = {x["scene"].split()[0]: x["t"] for x in reversed(a) if x["scene"][:1] == "S" and x["scene"][1:2].isdigit()}
print(*(sc[k] for k in ("S4", "S5", "S6", "S7", "S8")))
PY
)
HT_OUT_E=${HT_OUT_E:-$(python3 -c "print(round($S4+0.5,3))")}; HT_OUT_S=${HT_OUT_S:-$(python3 -c "print(round($HT_OUT_E-3.0,3))")}
SAD_IN=${SAD_IN:-$(python3 -c "print(round($S4-1.2,3))")}; SAD_FADE=${SAD_FADE:-3}; SAD_OFF=${SAD_OFF:-35.6}
XF_MID=${XF_MID:-$S8}; XF_D=${XF_D:-3}; END_OFF=${END_OFF:-0}
GAP=${GAP:--3.5}; SP=${SP:--13.5}; SP_SAD=${SP_SAD:--12}; SILENT_UP=${SILENT_UP:-1}
HT_G=${HT_G:-2.5}; SAD_LUFS=${SAD_LUFS:--22.5}; END_LUFS=${END_LUFS:--22.5}; END_TRIM=${END_TRIM:-0}
LEV=${LEV:-acompressor=threshold=-44dB:ratio=5:attack=600:release=3000:makeup=8:knee=8,acompressor=threshold=-26dB:ratio=3:attack=1500:release=5000:knee=6}
PRE=10
ST="aformat=sample_rates=48000:channel_layouts=stereo"
lufs() { ffmpeg -hide_banner -i "$1" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
# levelled cue: <src> <offset> <out>, PRE s of pre-roll for the leveller, then trimmed off; long enough to reach the reel end
lev() { local p=$(python3 -c "print(min($PRE,$2))"); local s=$(python3 -c "print($2-$p)"); local d=$(python3 -c "print($TOTAL-$SAD_IN+$p+2)")
  ffmpeg -y -v error -ss $s -t $d -i $1 -af "$ST,$LEV,atrim=start=$p,asetpts=PTS-STARTPTS" -ar 48000 $3; }
lev $SAD $SAD_OFF $W/sad-lev.wav
SAD_G=$(python3 -c "print(round($SAD_LUFS-($(lufs $W/sad-lev.wav)),2))")
XS=$(python3 -c "print(round($XF_MID-$XF_D/2,3))"); XE=$(python3 -c "print(round($XF_MID+$XF_D/2,3))")
# light part (to S4) ducks SP under speech; the sad part SP_SAD (the levelled piano is sparser, so it sits a little higher)
E="if(lt(t,$S4),$(python3 video-v9b/mix/duck_expr.py $VOICE $GAP $SP 2>/dev/null),$(python3 video-v9b/mix/duck_expr.py $VOICE $GAP $SP_SAD 2>/dev/null))"
# extra lift in the silent sad scenes S4 and S6, 0.6 s ramps inside each window
BUMP="max(min(clip((t-$S4)/0.6,0,1),clip(($S5-t)/0.6,0,1)),min(clip((t-$S6)/0.6,0,1),clip(($S7-t)/0.6,0,1)))"
# S5 true silence (2026-10-02, S5 builder): after his scold (end of beat 10-dimaag) the music drops out in 0.15 s, stays out
# HOLE_HOLD s, then comes back over HOLE_IN s ("music enters after the hurt lands"). HOLE_HOLD=0 turns it off.
read H0 <<< $(python3 -c "import json;a=json.load(open('video-v9b/voice/assembly-b.json'));b=[x for x in a if x['beat']=='10-dimaag'][0];print(round(b['t']+b['dur'],3))")
HOLE_HOLD=${HOLE_HOLD:-1.0}; HOLE_IN=${HOLE_IN:-3.0}   # 2026-10-02: return over 3 s (was 2.0)
# DIP: the silent beats after the scold sit DIP_DB lower (reviewer: the return swelled to -14.7 LUFS momentary near speech level;
#   target about -24 short-term, never above about -20 momentary). Held from H0 to her line (V0 = S5 + 15.98), 0.6 s in, 0.8 s out.
DIP_DB=${DIP_DB:-7}
V0=$(python3 -c "print(round($S5+15.98,3))")
H1=$(python3 -c "print(round($H0+0.15+$HOLE_HOLD+$HOLE_IN,3))")
HOLE="(1-0.98*min(clip((t-$H0)/0.15,0,1),clip(($H1-t)/$HOLE_IN,0,1)))"
[[ "$HOLE_HOLD" == "0" ]] && HOLE=1
DIP="pow(10,-($DIP_DB*min(clip((t-$H0)/0.6,0,1),clip(($V0+0.6-t)/0.8,0,1)))/20)"
# S7 silent face (marker "S7 silent face" to S8, 2026-10-02): the hold read -18 LUFS short-term; target about -24, so the music
#   sits S7_DIP dB lower (1 s ramp in at the marker, held to S8, 1 s ramp back up after S8 starts).
S7F=$(python3 -c "import json;a=json.load(open('video-v9b/voice/assembly-b.json'));print([x['t'] for x in a if x['scene']=='S7 silent face'][0])")
S7_DIP=${S7_DIP:-5}
S7DIP="pow(10,-($S7_DIP*min(clip((t-$S7F)/1,0,1),clip(($S8+1-t)/1,0,1)))/20)"
EF="($E)*pow(10,($SILENT_UP*($BUMP))/20)*$HOLE*$DIP*$S7DIP"
SD=$(python3 -c "print(int($SAD_IN*1000))")
HT="[0:a]$ST,atrim=0:$HT_OUT_E,asetpts=PTS-STARTPTS,volume=${HT_G}dB,afade=t=out:st=$HT_OUT_S:d=$(python3 -c "print($HT_OUT_E-$HT_OUT_S)"):curve=qsin,apad=whole_dur=${TOTAL}[ht]"   # apad: amix dropped the sad cue at random when [ht] ended early (found 2026-10-02)
if [[ "$END" == "$SAD" ]]; then
  GRAPH="$HT;[1:a]$ST,volume=${SAD_G}dB,afade=t=in:st=0:d=${SAD_FADE}:curve=qsin,adelay=$SD|$SD,volume='pow(10,(${END_TRIM}*clip((t-$XS)/$XF_D,0,1))/20)':eval=frame[sad];[ht][sad]amix=inputs=2:normalize=0:duration=longest"
  IN=(-i $W/light-lev.wav -i $W/sad-lev.wav)
  echo "levels: SAD $SAD_LUFS LUFS (gain ${SAD_G} dB on the levelled cue), lift ${END_TRIM} dB from $XS"
else
  lev $END $END_OFF $W/end-lev.wav
  END_G=$(python3 -c "print(round($END_LUFS-($(lufs $W/end-lev.wav)),2))")
  ED=$(python3 -c "print(int($XS*1000))")
  GRAPH="$HT;[1:a]$ST,volume=${SAD_G}dB,afade=t=in:st=0:d=${SAD_FADE}:curve=qsin,atrim=0:$(python3 -c "print($XE-$SAD_IN)"),afade=t=out:st=$(python3 -c "print($XS-$SAD_IN)"):d=${XF_D}:curve=qsin,adelay=$SD|$SD[sad];
[2:a]$ST,volume=${END_G}dB,afade=t=in:st=0:d=${XF_D}:curve=qsin,adelay=$ED|$ED[end];
[ht][sad][end]amix=inputs=3:normalize=0:duration=longest"
  IN=(-i $W/light-lev.wav -i $W/sad-lev.wav -i $W/end-lev.wav)
  echo "levels: SAD $SAD_LUFS LUFS (gain ${SAD_G} dB), END $END_LUFS LUFS (gain ${END_G} dB)"
fi
ffmpeg -y -v error ${IN[@]} -filter_complex "$GRAPH,volume='$EF':eval=frame,apad,atrim=0:${TOTAL}[o]" -map "[o]" -ar 48000 $W/music-full.wav
rm -f $W/sad-lev.wav $W/end-lev.wav
echo "music-full.wav $(ffprobe -v error -show_entries format=duration -of csv=p=0 $W/music-full.wav) s; HT out $HT_OUT_S-$HT_OUT_E, SAD (from ${SAD_OFF} s) in $SAD_IN-$(python3 -c "print($SAD_IN+$SAD_FADE)"), silent lift S4 $S4-$S5 and S6 $S6-$S7, S8 $XS-$XE"
