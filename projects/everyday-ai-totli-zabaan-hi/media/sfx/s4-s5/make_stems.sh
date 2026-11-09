#!/bin/zsh
# Reel 8, Scenes 4 and 5: cuts every stem from the CC0 sources (rows in src/sources.json, table in SOURCES.md). Run from this folder.
# No stem is looped. Levels are not set here, only trims, mono fold, fixed filters, edge fades.
S=src; S2=../s2-s3/src; H=../hook/src
f() { ffmpeg -v error -y "$@"; }
M="pan=mono|c0=0.5*c0+0.5*c1"
FADE() { echo "afade=t=in:d=$1,areverse,afade=t=in:d=$2,areverse"; }
# night behind the window: SukritSen 482687, 0 to 59.8 s, stops before the far horn at about 60 s. AST finds no dog in it (3 s windows)
f -ss 0 -t 59.8 -i $S2/fs-482687.wav -af "highpass=f=120,$(FADE 1.0 0.5)" -ar 48000 amb-night-s4s5.wav
# the bike leaving at dusk: 3bagbrew 574322, the ride off itself, not the kickstart
f -ss 13.5 -t 8.0 -i $S2/fs-574322.wav -af "$M,highpass=f=70,lowpass=f=1500,$(FADE 0.8 3.5)" -ar 48000 sp-bike-leaving.wav
# call button, dry plastic: rsellick 545527. Press and release cut apart so each lands on its drawn frame. Soft press 6.55, hard press 1.09
f -ss 6.535 -t 0.09 -i $S/fs-545527.wav -af "$M,highpass=f=300,$(FADE 0.002 0.04)" -ar 48000 fx4-click-press-1.wav
f -ss 6.765 -t 0.09 -i $S/fs-545527.wav -af "$M,highpass=f=300,$(FADE 0.002 0.04)" -ar 48000 fx4-click-rel-1.wav
f -ss 1.075 -t 0.09 -i $S/fs-545527.wav -af "$M,highpass=f=300,$(FADE 0.002 0.04)" -ar 48000 fx4-click-press-2.wav
f -ss 1.275 -t 0.09 -i $S/fs-545527.wav -af "$M,highpass=f=300,$(FADE 0.002 0.04)" -ar 48000 fx4-click-rel-2.wav
# the feet: adina.trx 856380, heel drag and a shorter cloth creak from the same bed recording as Scene 2
f -ss 59.35 -t 1.0 -i $H/fs-856380.ogg -af "$M,highpass=f=120,lowpass=f=5000,$(FADE 0.05 0.35)" -ar 48000 fx4-heel-sheet.wav
f -ss 49.40 -t 0.7 -i $H/fs-856380.ogg -af "$M,highpass=f=120,lowpass=f=5000,$(FADE 0.05 0.25)" -ar 48000 fx4-cloth-settle.wav
# Scene 5: club track, CC0, BaDoink 575362 "Techno 120 E" (raw cut; the phone chain is below)
f -ss 8.0 -t 12.0 -i $S/fs-575362.wav -af "$(FADE 0.02 0.02)" -ar 48000 club-raw.wav
# phone-small: mono, nothing under 350 Hz, nothing over 4 kHz, a small speaker's hump at 1.6 kHz, a little clipping, flattened
f -i club-raw.wav -af "$M,highpass=f=350:p=2,highpass=f=350:p=2,lowpass=f=4000:p=2,lowpass=f=4000:p=2,equalizer=f=1600:t=q:w=1.2:g=6,acompressor=threshold=-22dB:ratio=4:attack=5:release=60:makeup=4,asoftclip=type=tanh" -ar 48000 club-phone.wav
# rubber on tile: SpliceSound 170506, single steps, 0.64 s gait. Four steps kept, varied in the mix
for pair in "a 1.60" "b 2.90" "c 4.88" "d 9.36"; do n=${pair% *}; t=${pair#* }
  f -ss $t -t 0.26 -i $S/fs-170506.wav -af "$M,highpass=f=120,lowpass=f=2400,$(FADE 0.004 0.12)" -ar 48000 fx5-step-$n.wav; done
# front door: key and latch from Lightnessko 390328, the swing from jakobhandersen 434770
f -ss 1.84 -t 0.24 -i $S/fs-390328.wav -af "$M,highpass=f=300,lowpass=f=4000,$(FADE 0.005 0.08)" -ar 48000 fx5-key.wav
f -ss 6.89 -t 0.16 -i $S/fs-390328.wav -af "$M,highpass=f=200,lowpass=f=3000,$(FADE 0.003 0.06)" -ar 48000 fx5-latch.wav
f -ss 0.60 -t 1.30 -i $S/fs-434770.wav -af "$M,highpass=f=100,lowpass=f=1800,$(FADE 0.05 0.5)" -ar 48000 fx5-door-swing.wav
# the fall: cloth tug (adina.trx 856380, a sharp pull), dull short body (deleted_user_2104797 346695, onset and body only, tail dropped), phone on tile (MainQND 791870)
f -ss 72.72 -t 0.45 -i $H/fs-856380.ogg -af "$M,highpass=f=150,lowpass=f=3500,$(FADE 0.08 0.2)" -ar 48000 fx5-tug.wav
f -ss 0.60 -t 0.32 -i $S/fs-346695.wav -af "$M,highpass=f=60,lowpass=f=2600,$(FADE 0.002 0.14)" -ar 48000 fx5-thud.wav
f -ss 0.17 -t 0.42 -i $S/fs-791870.wav -af "$M,highpass=f=300,lowpass=f=7000,$(FADE 0.002 0.15)" -ar 48000 fx5-phone-clatter.wav
# the old zip: nathaliacv 391502, a short slow give, low and dull inside the drag
f -ss 2.40 -t 0.75 -i $S/fs-391502.wav -af "$M,highpass=f=300,lowpass=f=5000,$(FADE 0.03 0.2)" -ar 48000 fx5-zip-give.wav
# torch: Rudmer_Rotteveel 502506
f -i $S/fs-502506.wav -af "$M,highpass=f=400,$(FADE 0.001 0.02)" -ar 48000 fx5-torch-click.wav
# camcorder lifted: plastic handling, kyles 454115 (the Scene 1 button source), a different moment
f -ss 11.25 -t 0.30 -i ../hook-v3/src/fs-454115.ogg -af "$M,highpass=f=250,lowpass=f=5000,$(FADE 0.01 0.12)" -ar 48000 fx5-plastic-hand.wav
