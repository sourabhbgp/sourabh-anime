#!/bin/zsh
# Reel 8 hook v3 (Scene 1 v3): cut the NEW foley stems from CC0 sources (48 kHz mono WAV).
# Beds (street, crows, scooter, fan) are reused as they are from ../hook/ (see ../hook/SOURCES.md).
# Only trims, mono fold, fixed filters, small pitch and edge fades here; all levels, rooms and timing are the
# mix script's job (hook-test/audio-v3/mix_v3.py). Sources: src/fs-<id>.ogg (Freesound HQ previews), licences in
# hook-test/audio-v3/NOTES.md.
set -e
cd "${0:A:h}"
S=src
f() { ffmpeg -v error -y "$@"; }
FADE() { echo "afade=t=in:d=$1,areverse,afade=t=in:d=$2,areverse"; }
M="pan=mono|c0=0.5*c0+0.5*c1"

# the weak push: a steel plate dragged a few cm (MeanRaccoon 844755, "steel plate dragging"), 1.01 s, short and dulled
# (a plastic tray is softer than his wooden floor). 389425 was tried first: its quiet scrape reads Gasp on AST, too near a breath.
f -ss 1.00 -t 0.55 -i $S/fs-844755.ogg -af "$M,highpass=f=250,lowpass=f=5000,$(FADE 0.05 0.18)" -ar 48000 fx-plate-scrape.wav
# THE HIT: pot lid clatter (noisymichael 737401), the 5.70 s cluster: first strike, two bounces, short ring.
# Ring cut to about 0.85 s (a thali landing on a plastic tray rings short; the tray damps it)
f -ss 5.70 -t 0.95 -i $S/fs-737401.ogg -af "$M,highpass=f=90,$(FADE 0.002 0.30)" -ar 48000 fx-plate-clatter.wav
# the plastic tray under the plate: a dull low knock (Kenney impactPlank_medium_002 pitched down 3 st, top cut 1.2 kHz)
f -i ../hook/kenney-impact/Audio/impactPlank_medium_002.ogg -af "$M,aresample=48000,asetrate=48000*0.8409,aresample=48000,lowpass=f=1200,$(FADE 0.002 0.08)" -ar 48000 fx-tray-thud.wav
# the call button pressed into her palm: a small plastic handling knock (kyles 454115, 8.75 s), soft
f -ss 8.78 -t 0.30 -i $S/fs-454115.ogg -af "$M,highpass=f=250,lowpass=f=5000,$(FADE 0.004 0.10)" -ar 48000 fx-button-palm.wav
# his exit: the bedroom door creaks open (CapsLok 181259, 8.50 s creak), no close, no slam
f -ss 8.48 -t 0.95 -i $S/fs-181259.ogg -af "$M,highpass=f=120,lowpass=f=7000,$(FADE 0.03 0.30)" -ar 48000 fx-door-creak.wav
# her hand patting the bed: soft fabric pats (hemogobblin 660851), three different pats, muffled (mattress, sheet)
f -ss 6.32 -t 0.30 -i $S/fs-660851.ogg -af "$M,lowpass=f=3000,$(FADE 0.004 0.12)" -ar 48000 fx-pat-1.wav
f -ss 7.32 -t 0.26 -i $S/fs-660851.ogg -af "$M,lowpass=f=3000,$(FADE 0.004 0.10)" -ar 48000 fx-pat-2.wav
f -ss 5.33 -t 0.26 -i $S/fs-660851.ogg -af "$M,lowpass=f=2600,$(FADE 0.004 0.10)" -ar 48000 fx-pat-3.wav
echo done

# ---- longer cuts of the v1 beds (same sources, same filters as ../hook/make_stems.sh; this hook runs about 20 s, the
# v1 stems were 14 to 16 s and nothing is ever looped)
H=../hook/src
f -ss 24.0 -t 22 -i $H/fs-404900.ogg -af "highpass=f=50,$(FADE 0.05 0.5)" -ar 48000 amb-street-base-long.wav
f -ss 3.0 -t 22 -i $H/fs-455671.ogg -af "$M,highpass=f=70,lowpass=f=7000,$(FADE 0.05 0.5)" -ar 48000 fan-air-long.wav
f -ss 0.5 -t 19.6 -i $H/fs-651321.ogg -af "$M,highpass=f=400,$(FADE 0.05 0.5)" -ar 48000 fan-tick-long.wav
echo done long

# ALTERNATE hit (not in mix v3d): only the first strike plus a short ring, 0.30 s, 0.15 s fade. AST Breaking drops
# from 0.23 to 0.03 (Hammer 0.11, Chink 0.06, Dishes, pots and pans 0.04). For Sourabh's ear on listen.html.
f -i fx-plate-clatter.wav -af "atrim=0:0.30,afade=t=out:st=0.15:d=0.15" -ar 48000 fx-plate-clatter-strike.wav
echo done alt

# ---- v3c (hook grew to 23.6 s): the beds cut longer again from the same sources (never looped), and THE HIT as one strike
# with its own ring and settle (737401's first hit, 0.02 to 1.20 s; no bounce cluster)
f -ss 24.0 -t 26 -i $H/fs-404900.ogg -af "highpass=f=50,$(FADE 0.05 0.5)" -ar 48000 amb-street-base-long2.wav
f -ss 3.0 -t 26 -i $H/fs-455671.ogg -af "$M,highpass=f=70,lowpass=f=7000,$(FADE 0.05 0.5)" -ar 48000 fan-air-long2.wav
f -ss 0.02 -t 1.18 -i $S/fs-737401.ogg -af "$M,highpass=f=90,afade=t=in:d=0.002,afade=t=out:st=0.93:d=0.25" -ar 48000 fx-plate-ring.wav
echo done v3c

# ---- v3f (story change: no plate; her weak hand knocks over her full STEEL tumbler onto the plastic over-bed tray).
# Sources in src-v3f/ (Freesound HQ previews, all CC0, licence read on each page; decoded to 48 kHz mono wav there).
# hand knock: AlecCorday "Metal Cup Drop" 181115, first contact only (0.19 s, 0.14 s long), top cut to a dull tok
f -ss 0.19 -t 0.14 -i src-v3f/fs-181115.wav -af "highpass=f=150,lowpass=f=3000,$(FADE 0.002 0.08)" -ar 48000 fx-glass-knock.wav
# the tumbler lands on its side and rocks: EntoClash "Stainless steel clatter.wav" 569286 (strike, rocks at +0.15, +0.24, +0.48, +0.54)
f -ss 0.0 -t 0.80 -i src-v3f/fs-569286.wav -af "highpass=f=120,$(FADE 0.002 0.20)" -ar 48000 fx-glass-clang.wav
# the water: Braleven "Small Water Spill" 319418 (splash), then buzbe20 "Water spilling .wav" 389754 (the spread, 7.45 s)
f -ss 0.24 -t 0.62 -i src-v3f/fs-319418.wav -af "highpass=f=150,$(FADE 0.01 0.15)" -ar 48000 fx-water-splash.wav
f -ss 7.45 -t 1.00 -i src-v3f/fs-389754.wav -af "highpass=f=200,lowpass=f=6000,$(FADE 0.10 0.40)" -ar 48000 fx-water-spread.wav
# her trembling reach: adina.trx "Bed sheets and blanket rustling, body turning over, fabric friction" 856380 (2.6 s), sheet and sleeve
# (IENBA 850705 and zazz 435290 were tried: their rustles read Whoosh / Whip on AST)
f -ss 2.60 -t 0.50 -i src-v3f/fs-856380.wav -af "highpass=f=200,lowpass=f=5000,$(FADE 0.12 0.15)" -ar 48000 fx-reach-rustle.wav
# Beta's tired exhale before line 3: his own voice (Chinku, request media/voice/hook-v3/req/beta-E1.txt, second line
# "[tired sigh, quiet]"), the unvoiced exhale at 2.90 s of takes-v3f/E1-1.wav (cut AST Sigh 0.68, Gasp 0.31; shorter cuts lean Gasp). C2's [sighs] read Gasp, not used.
f -ss 2.90 -t 0.75 -i ../../voice/hook-v3/takes-v3f/E1-1.wav -af "highpass=f=100,lowpass=f=6000,$(FADE 0.08 0.30)" -ar 48000 vx-beta-exhale.wav
echo done v3f

# ---- OPTION, not in any mix (2026-11-03, on hold): a plastic medicine bottle knocked off the tray onto the tiled floor, the cap pops,
# small tablets scatter and skitter. Sources src-pills/ (Freesound HQ previews, all CC0, licence read on each page).
# bottle hits the floor and spills: FOSSarts "small bottle of pills drops and spills - 2" 762395 (impact 0.28 s, spill to about 1.2 s)
f -ss 0.20 -t 1.80 -i src-pills/fs-762395.wav -af "highpass=f=100,$(FADE 0.005 0.40)" -ar 48000 opt-pills-bottle-drop.wav
# the cap: FOSSarts "opening pill bottle, cap falls - 1" 762392 (the pop at 0.03 s and the cap's first bounces)
f -ss 0.00 -t 0.55 -i src-pills/fs-762392.wav -af "highpass=f=150,$(FADE 0.003 0.20)" -ar 48000 opt-pills-cap.wav
# extra skitter of tablets on a hard floor: adafdf "Pills hit floor_adams.wav" 523697 (0.35 to 1.6 s)
f -ss 0.35 -t 1.25 -i src-pills/fs-523697.wav -af "highpass=f=200,$(FADE 0.01 0.40)" -ar 48000 opt-pills-scatter.wav
# layered preview (bottle 0, cap +0.05 s at -6 dB, skitter +0.12 s at -8 dB), for listening only
f -i opt-pills-bottle-drop.wav -i opt-pills-cap.wav -i opt-pills-scatter.wav -filter_complex "[1]adelay=50,volume=-6dB[c];[2]adelay=120,volume=-8dB[s];[0][c][s]amix=inputs=3:normalize=0,alimiter=limit=0.7" -ar 48000 opt-pills-preview.wav
echo done pills option

# ---- v3f FINAL story (replaces the glass layers above, which stay cut but unused): Mummy's hand knocks her weekly PILL ORGANIZER
# (long plastic 7-day box, flip lids) off the tray; it hits the tiled floor, lids snap open, tablets scatter. Sources src-pills/
# (Freesound HQ previews, all CC0, licence read on each page). No metal, no glass, no water.
# her hand on the plastic: Lemato "hollow plastic box, dropped (2)" 697091, first hit only (AST Knock 0.38), top cut
f -ss 0.00 -t 0.12 -i src-pills/fs-697091.wav -af "highpass=f=150,lowpass=f=3500,$(FADE 0.002 0.06)" -ar 48000 fx-pillbox-knock.wav
# THE HIT: the box lands on the tile, hollow plastic clack plus two small bounces: Lemato "hollow plastic box, dropped" 697092
# (+5 dB at 2.5 kHz: the plastic snap of the clack, so it carries on a phone speaker; without it the phone sim read A-11)
f -i src-pills/fs-697092.wav -af "highpass=f=90,equalizer=f=2500:t=q:w=1:g=5,$(FADE 0.002 0.12)" -ar 48000 fx-pillbox-clack.wav
# the flip lids snapping open: three real snaps from Nado "Weekly Pill Organizer Sounds" 844671 (106.39, 301.94, 336.83 s; AST
# Finger snapping 0.25 to 0.47), 0.12 s each, laid at 0, 35 and 80 ms
f -ss 106.36 -t 0.12 -i src-pills/fs-844671.wav -ss 301.91 -t 0.12 -i src-pills/fs-844671.wav -ss 336.80 -t 0.12 -i src-pills/fs-844671.wav \
  -filter_complex "[0]afade=t=out:st=0.06:d=0.06[a];[1]afade=t=out:st=0.06:d=0.06,adelay=35[b];[2]afade=t=out:st=0.06:d=0.06,adelay=80[c];[a][b][c]amix=inputs=3:normalize=0,highpass=f=300" -ar 48000 fx-pillbox-lids.wav
# the tablets scatter and skitter over the tiles, dying away: adafdf "Pills hit floor_adams.wav" 523697 (0.35 to 1.6 s) and the spill part
# of FOSSarts "small bottle of pills drops and spills - 2" 762395 (0.40 to 1.60 s, after its own bottle impact)
f -ss 0.35 -t 1.25 -i src-pills/fs-523697.wav -af "highpass=f=250,$(FADE 0.005 0.50)" -ar 48000 fx-pills-skitter.wav
f -ss 0.40 -t 1.20 -i src-pills/fs-762395.wav -af "highpass=f=250,$(FADE 0.01 0.50)" -ar 48000 fx-pills-spill.wav
echo done pillbox
# 2026-11-04, Scene 1 C2: a clearer, shorter push for the 04a to 04b cut (same MeanRaccoon 844755 recording, CC0): the
# drag's attack and first steady scrape, 0.36 s, less dulled (Sourabh: the push must read)
f -ss 6.12 -t 0.36 -i $S/fs-844755.ogg -af "$M,highpass=f=200,lowpass=f=6500,$(FADE 0.015 0.10)" -ar 48000 fx-plate-scrape-c2.wav
# 2026-11-04, Scene 1 C3: the box tipping off the tray edge: a short rattle of tablets inside the plastic box, the first
# 0.26 s of adafdf 523697 (CC0), thinned (HP 400, LP 6 kHz)
f -ss 0.30 -t 0.26 -i src-pills/fs-523697.wav -af "$M,highpass=f=400,lowpass=f=6000,$(FADE 0.005 0.10)" -ar 48000 fx-pillbox-rattle.wav
