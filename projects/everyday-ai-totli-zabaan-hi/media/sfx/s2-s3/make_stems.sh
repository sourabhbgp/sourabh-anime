#!/bin/zsh
# Reel 8, Scenes 2 and 3: cut the foley and bed stems (48 kHz mono or stereo WAV) from CC0 sources.
# Only trims, mono fold, fixed filters, small pitch and edge fades here; levels, rooms and timing are the mix script's job
# (audio-s1-s3/mix_s1s3.py). New sources: src/fs-<id>.mp3/.wav (Freesound HQ previews, licence read off each page by fs.py,
# rows in src/sources.json). Reused sources: ../hook/src (v1) and ../hook-v3/src, src-v3f (Scene 1 v3). Licences: NOTES.md.
set -e
cd "${0:A:h}"
f() { ffmpeg -v error -y "$@"; }
FADE() { echo "afade=t=in:d=$1,areverse,afade=t=in:d=$2,areverse"; }
M="pan=mono|c0=0.5*c0+0.5*c1"
H=../hook/src; V3=../hook-v3/src; VF=../hook-v3/src-v3f; S=src

# ---- beds, longer cuts of the Scene 1 sources (same start, same filters, so Scene 1 reads the same audio; nothing looped)
# street (seventhsamurai 404900) from 24.0 s as in S1, now 58 s long
f -ss 24.0 -t 58 -i $H/fs-404900.ogg -af "highpass=f=50,$(FADE 0.05 0.5)" -ar 48000 amb-street-base-58.wav
# fan (kyles 455671): forward 3.0 to 37.05 s (mix 0.95 to 35.0), then the SAME recording played backwards from 37.05 s
# (broadband air, a reversed stretch reads as the same fan; the source is 42.4 s, the reel needs 54 s, never a loop).
# The pivot is one instant of the same file, so a 0.3 s equal-gain crossfade is seamless.
f -ss 3.0 -t 34.35 -i $H/fs-455671.ogg -af "$M,highpass=f=70,lowpass=f=7000" -ar 48000 _fan-fwd.wav
f -ss 12.0 -t 25.35 -i $H/fs-455671.ogg -af "$M,highpass=f=70,lowpass=f=7000,areverse" -ar 48000 _fan-rev.wav
f -i _fan-fwd.wav -i _fan-rev.wav -filter_complex "[0][1]acrossfade=d=0.3:c1=tri:c2=tri,afade=t=in:d=0.05,areverse,afade=t=in:d=0.5,areverse" -ar 48000 fan-air-s1s3.wav
rm _fan-fwd.wav _fan-rev.wav
# night (SukritSen 482687 "Night time crickets, distant dogs and traffic ambience"), 16 to 40 s (steady insects)
f -ss 16.0 -t 24 -i $S/fs-482687.wav -af "highpass=f=120,$(FADE 0.5 0.5)" -ar 48000 amb-night.wav
# one far dog (SpaceJoe 485961, as v1 sp-dog)
f -ss 0.40 -t 0.65 -i $H/fs-485961.ogg -af "$M,highpass=f=200,$(FADE 0.005 0.2)" -ar 48000 sp-dog-far.wav

# ---- Scene 2: her reach (fabric from adina.trx 856380, bed rail from norehouse1230 627027)
SH=$VF/fs-856380.wav
f -ss 53.0 -t 0.80 -i $SH -af "$M,highpass=f=200,lowpass=f=5000,$(FADE 0.10 0.25)" -ar 48000 fx2-hand-over-edge.wav
f -ss 11.4 -t 2.00 -i $SH -af "$M,highpass=f=200,lowpass=f=5000,$(FADE 0.30 0.50)" -ar 48000 fx2-lean-rustle.wav
f -ss 2.24 -t 0.30 -i $H/fs-627027.ogg -af "$M,highpass=f=300,lowpass=f=4500,$(FADE 0.01 0.12)" -ar 48000 fx2-rail-creak.wav
f -ss 47.6 -t 0.70 -i $SH -af "$M,highpass=f=200,lowpass=f=4000,$(FADE 0.08 0.30)" -ar 48000 fx2-arm-slack.wav
f -ss 74.6 -t 1.00 -i $SH -af "$M,highpass=f=200,lowpass=f=4500,$(FADE 0.15 0.40)" -ar 48000 fx2-hand-to-chest.wav
f -ss 41.0 -t 1.40 -i $SH -af "$M,highpass=f=150,lowpass=f=4000,$(FADE 0.20 0.60)" -ar 48000 fx2-lie-back.wav
# one tablet ticks a few mm on the tile (adafdf 523697 "Pills hit floor", a single small tick)
f -ss 1.32 -t 0.10 -i ../hook-v3/src-pills/fs-523697.wav -af "$M,highpass=f=800,$(FADE 0.002 0.06)" -ar 48000 fx2-tablet-tick.wav

# ---- Scene 3: the glass and the water (steel tumbler on the plastic over-bed tray, water onto the blanket)
# the glass lifts off the tray: a small steel scrape (MeanRaccoon 844755 "steel plate dragging", 1.00 s, as S1's scrape but
# only its first 0.25 s and brighter: a tumbler, not a plate). 528898's slide was tried: it reads Gasp/Snort (too near her breath)
f -ss 1.00 -t 0.25 -i $V3/fs-844755.ogg -af "$M,highpass=f=400,lowpass=f=6000,$(FADE 0.02 0.10)" -ar 48000 fx3-glass-lift.wav
# water slops over the rim while her hand shakes (buzbe20 389754 at 5.60 s; 319418's first slop read Crack/Crunch)
f -ss 5.60 -t 0.35 -i $VF/fs-389754.wav -af "$M,highpass=f=200,lowpass=f=5000,$(FADE 0.05 0.15)" -ar 48000 fx3-water-slop.wav
# the spill onto the blanket: pour (buzbe20 389754, 4.70 s) darkened for cloth
f -ss 4.70 -t 0.90 -i $VF/fs-389754.wav -af "$M,highpass=f=150,lowpass=f=3200,$(FADE 0.03 0.40)" -ar 48000 fx3-spill-cloth.wav
# the steel glass knocks the tray rim once, soft (AlecCorday 181115, as S1's fx-glass-knock but a touch brighter)
f -ss 0.19 -t 0.16 -i $VF/fs-181115.wav -af "highpass=f=150,lowpass=f=4000,$(FADE 0.002 0.08)" -ar 48000 fx3-glass-rim.wav
# his towel: two quick dabs on the wet blanket (Ryding 97170, rub on a mat) and the towel dropped on the tray
f -ss 0.55 -t 0.28 -i $S/fs-97170.wav -af "$M,highpass=f=250,lowpass=f=4000,$(FADE 0.02 0.10)" -ar 48000 fx3-dab-1.wav
f -ss 1.00 -t 0.26 -i $S/fs-97170.wav -af "$M,highpass=f=250,lowpass=f=3600,$(FADE 0.02 0.10)" -ar 48000 fx3-dab-2.wav
f -ss 10.58 -t 0.22 -i $V3/fs-660851.ogg -af "$M,lowpass=f=1600,$(FADE 0.004 0.12)" -ar 48000 fx3-towel-drop.wav
# the empty glass set down on the tray: a hollow steel tap (lmryan3 619960 "MetalCup", the 1.61 s hit, ring cut short)
f -ss 1.60 -t 0.30 -i $S/fs-619960.wav -af "$M,highpass=f=200,lowpass=f=6000,$(FADE 0.002 0.18)" -ar 48000 fx3-glass-down.wav
# the door: he pushes the open door, it bumps the wall (Foxfire- 702169 "Door Closing", the knock, dulled)
f -ss 0.24 -t 0.40 -i $S/fs-702169.wav -af "$M,highpass=f=80,lowpass=f=2500,$(FADE 0.003 0.20)" -ar 48000 fx3-door-bump.wav
# his clothes as he comes in and rushes out (856380 fabric)
f -ss 67.6 -t 0.60 -i $SH -af "$M,highpass=f=250,lowpass=f=5000,$(FADE 0.08 0.25)" -ar 48000 fx3-clothes-in.wav
f -ss 49.4 -t 0.60 -i $SH -af "$M,highpass=f=250,lowpass=f=5000,$(FADE 0.05 0.30)" -ar 48000 fx3-clothes-out.wav
# the plug: pulled out of the socket (_MC5_ 594300), dropped on the tile (CAT-FOX_ALEX 866986, a cable drop),
# his charger in (Charisma_Vigoureux_241085 764806, the 0.88 s click)
f -ss 0.10 -t 0.30 -i $S/fs-594300.wav -af "$M,highpass=f=200,$(FADE 0.003 0.12)" -ar 48000 fx3-plug-out.wav
f -ss 0.00 -t 0.30 -i $S/fs-866986.wav -af "$M,highpass=f=300,lowpass=f=6000,$(FADE 0.002 0.12)" -ar 48000 fx3-plug-floor.wav
f -ss 0.84 -t 0.20 -i $S/fs-764806.wav -af "$M,highpass=f=200,$(FADE 0.003 0.08)" -ar 48000 fx3-charger-in.wav
# the time cut: one short deodorant hiss in the hall (BeneGe 453176 "single-deo-spray")
f -ss 0.12 -t 0.55 -i $S/fs-453176.wav -af "$M,highpass=f=300,$(FADE 0.03 0.15)" -ar 48000 fx3-deo.wav
# the phone pulled off the cable (a small plastic click: greatsoundstube 631538 "Unplug plug from socket", 0.57 s)
f -ss 0.54 -t 0.22 -i $S/fs-631538.wav -af "$M,highpass=f=400,$(FADE 0.003 0.10)" -ar 48000 fx3-cable-off.wav
# the cable taps the wall as it drops (Maajora 432906 "Unplug", the 2.23 s tap)
f -ss 2.20 -t 0.20 -i $S/fs-432906.wav -af "$M,highpass=f=300,lowpass=f=5000,$(FADE 0.003 0.10)" -ar 48000 fx3-cable-tap.wav
# light switch off (ChrisTutorials 440499 "Light Switch Turn Off Sound")
f -ss 0.08 -t 0.25 -i $S/fs-440499.wav -af "$M,highpass=f=150,$(FADE 0.002 0.10)" -ar 48000 fx3-switch.wav
# the front door shuts far off, through two walls (IanStarGem 478076 "door close distant 1", the 1.76 s close)
f -ss 1.70 -t 1.30 -i $S/fs-478076.wav -af "$M,highpass=f=60,lowpass=f=1200,$(FADE 0.01 0.50)" -ar 48000 fx3-front-door.wav
# his bike starts outside and pulls away (3bagbrew 574322 "Honda 125 Kickstart & ride off": engine catch at 11.5 s, ride off)
f -ss 11.40 -t 6.0 -i $S/fs-574322.wav -af "$M,highpass=f=60,lowpass=f=1500,$(FADE 0.05 2.5)" -ar 48000 sp-bike-start.wav
echo done

# ---- 2026-11-04, Scenes 1 to 3 version C (render/s1-s3-C.mp4 is 72 s): longer cuts, same starts and filters, so the first
# 58 s (street) and 34.35 s (fan, all of Scene 1) are the same samples as above; nothing looped
f -ss 24.0 -t 80 -i $H/fs-404900.ogg -af "highpass=f=50,$(FADE 0.05 0.5)" -ar 48000 amb-street-base-80.wav
# fan: forward 3.0 to 42.0 s, then the same recording backwards from 42.0 to 3.0 s (0.3 s pivot): 77.7 s
f -ss 3.0 -t 39.0 -i $H/fs-455671.ogg -af "$M,highpass=f=70,lowpass=f=7000" -ar 48000 _fan-fwd.wav
f -ss 3.0 -t 39.0 -i $H/fs-455671.ogg -af "$M,highpass=f=70,lowpass=f=7000,areverse" -ar 48000 _fan-rev.wav
f -i _fan-fwd.wav -i _fan-rev.wav -filter_complex "[0][1]acrossfade=d=0.3:c1=tri:c2=tri,afade=t=in:d=0.05,areverse,afade=t=in:d=0.5,areverse" -ar 48000 fan-air-s1s3-long.wav
rm _fan-fwd.wav _fan-rev.wav
