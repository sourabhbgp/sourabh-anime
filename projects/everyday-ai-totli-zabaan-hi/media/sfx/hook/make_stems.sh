#!/bin/zsh
# Reel 8 hook (S1): cut every sound layer from the CC0 sources into ready stems (48 kHz WAV).
# Only trims, channel choice, small fixed filters, pitch and edge fades here; every time-varying move
# (glass sweep, rides, ducks, distance chains, room IR) belongs to the mix script (see hook-test/SOUND-PLAN.md).
# Sources: src/fs-<id>.ogg (Freesound HQ previews) and kenney-impact/Audio/*.ogg; licences in SOURCES.md.
set -e
cd "${0:A:h}"
S=src; K=kenney-impact/Audio
f() { ffmpeg -v error -y "$@"; }
FADE() { echo "afade=t=in:d=$1,areverse,afade=t=in:d=$2,areverse"; }   # in / out fade, no pops

# ---- beds (each longer than its window, never looped) ----
# street base: Bangalore residential, from 24.0 s (birds, light traffic; first loud caw is 7 s in), 14 s, stereo
f -ss 24.0 -t 14 -i $S/fs-404900.ogg -af "highpass=f=50,$(FADE 0.05 0.5)" -ar 48000 amb-street-base.wav
# far main road: JP Nagar evening, from 192.0 s (motorcycles, fewest horns), 6 s, mono; low-passed later in the mix
f -ss 192.0 -t 6 -i $S/fs-439218.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=40,$(FADE 0.3 1.0)" -ar 48000 amb-mainroad-far.wav
# crows settling (house crows, Kolkata), from 2.93 s so the first caw lands at 0.85 s (her be/ta gap), 6 s, stereo
f -ss 2.93 -t 6 -i $S/fs-249567.ogg -af "highpass=f=200,$(FADE 0.2 1.0)" -ar 48000 amb-crows.wav
# fan air: smooth ceiling fan (kyles), from 3.0 s, 16 s, mono (weak periodicity 0.11: no machine beat)
f -ss 3.0 -t 16 -i $S/fs-455671.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=70,lowpass=f=7000,$(FADE 0.05 0.5)" -ar 48000 fan-air.wav
# fan rattle/tick: real ceiling fan (omardesigner), irregular rattles (env CV 0.72, no steady period), from 1.0 s, 16 s,
# looked at as a quiet "interesting" mono layer under the air; the file is 20 s so no loop is needed
f -ss 1.0 -t 16 -i $S/fs-651321.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=400,$(FADE 0.05 0.5)" -ar 48000 fan-tick.wav

# ---- street specifics ----
# scooter pass (kyles, India), from 21.33 s so the pass peak lands at 0.97 s, 3.2 s, mono
f -ss 21.33 -t 3.2 -i $S/fs-450702.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=80,$(FADE 0.4 0.8)" -ar 48000 sp-scooter.wav
# one far dog bark (SpaceJoe): onset at 0.44 s in the file, cut from 0.40 s so the bark starts at 0.04 s
f -ss 0.40 -t 0.65 -i $S/fs-485961.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,$(FADE 0.01 0.25)" -ar 48000 sp-dog.wav

# ---- room foley (all mono, natural speed; the slow motion is picture only) ----
# the catch: blanket/cloth movement (OwlStorm), 0.30 to 0.70 s, top cut 6 kHz
f -ss 0.30 -t 0.40 -i $S/fs-320144.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,lowpass=f=6000,$(FADE 0.01 0.12)" -ar 48000 fx-catch-cloth.wav
# thumb strokes on his fingers (S1-04): two short skin rubs, 10.35 to 10.62 s and 12.33 to 12.62 s
f -ss 10.35 -t 0.27 -i $S/fs-403602.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,$(FADE 0.03 0.08)" -ar 48000 fx-thumb-1.wav
f -ss 12.33 -t 0.29 -i $S/fs-403602.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,$(FADE 0.03 0.08)" -ar 48000 fx-thumb-2.wav
# the pull: skin on skin slide (LamaMakesMusic), 6.70 to 7.60 s, pitched 1 semitone down (no time stretch)
f -ss 6.70 -t 0.90 -i $S/fs-403602.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,aresample=48000,asetrate=48000*0.9439,aresample=48000,$(FADE 0.05 0.2)" -ar 48000 fx-pull-slide.wav
# coiled cord taps on the metal rail: small metal ticks of a clipper on a bed frame (norehouse1230), dulled
f -ss 6.48 -t 0.12 -i $S/fs-627027.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,lowpass=f=4000,$(FADE 0.002 0.05)" -ar 48000 fx-cord-tap-1.wav
f -ss 11.36 -t 0.12 -i $S/fs-627027.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,lowpass=f=3200,$(FADE 0.002 0.05)" -ar 48000 fx-cord-tap-2.wav
# cord rattle as the button leaves the clip: a cluster of small clinks, 13.70 to 14.15 s, dulled
f -ss 13.70 -t 0.45 -i $S/fs-627027.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,lowpass=f=3500,$(FADE 0.01 0.12)" -ar 48000 fx-cord-rattle.wav
# the button unclipped: plastic clip pull-off (kyles, hair dryer wall mount), 20.62 to 20.85 s, small
f -ss 20.62 -t 0.23 -i $S/fs-454040.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=250,$(FADE 0.003 0.06)" -ar 48000 fx-clip-off.wav
# the CLICK: dry plastic button click (rsellick), 16.46 to 16.62 s (the 1.09 s click clips in the source)
f -ss 16.46 -t 0.16 -i $S/fs-545527.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=150,$(FADE 0.002 0.05)" -ar 48000 fx-click.wav
# its knock on the rail under it: one metal tick (bed frame), 9.34 to 9.46 s, top cut 6 kHz
f -ss 9.34 -t 0.12 -i $S/fs-627027.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,lowpass=f=6000,$(FADE 0.002 0.05)" -ar 48000 fx-click-rail.wav

# ---- alternates (not in the v1 plan) ----
f -ss 0 -t 6 -i $S/fs-536520.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,$(FADE 0.3 1.0)" -ar 48000 alt-cooker-whistle.wav
f -ss 0.5 -t 6 -i $S/fs-271627.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,$(FADE 0.05 1.5)" -ar 48000 alt-temple-bell.wav
f -i $K/impactMetal_light_000.ogg -af "lowpass=f=4000" -ar 48000 alt-rail-tap-kenney.wav
f -ss 0.85 -t 0.75 -i $S/fs-184311.ogg -af "pan=mono|c0=0.5*c0+0.5*c1,lowpass=f=4000,$(FADE 0.01 0.1)" -ar 48000 alt-cord-rattle-vacuum.wav
echo done
