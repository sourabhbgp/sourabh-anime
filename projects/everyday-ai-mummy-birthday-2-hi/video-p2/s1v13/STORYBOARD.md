# Part 2, S1 v13 storyboard: her room, the scold in her head, the crash

Director, 2026-10-07. Script: `../../script-roman.txt`, "STORY v7 THE CRASH" and "S1 v13. THE HOOK". Replaces S1 v12.
P1 = `projects/everyday-ai-mummy-birthday-hi/`, P2 = `projects/everyday-ai-mummy-birthday-2-hi/`. 30 fps, 1080 x 1920.

**Length: 23.00 s** (hook 16.55 s to the freeze, title moment 6.45 s). Every time marked (M) slides with the real
length of the new Mummy take (assumed 1.60 s of speech); re-measure it and shift everything from 16.30 on.

Mode: SAD / quiet until the crash (sine easing only, no pops, no stickers, no comic sounds). Two deliberate exceptions
that are the design: the whole-frame jolt on the clang and the hard music stop. Every shot moves (whole-panel push or
drift, all pushes at or under 1.10x). Pose changes are separately drawn panels swapped hard, never a warp, never a
dissolve between two poses (ghosts). No tears anywhere: glassy eyes only.

## Reuse check (what can and cannot be reused)

- Every existing night panel of her shows a PHONE (s6a-bed-sad, s6a-thumb, s6a-dark, p2s1-sit-dark, p2s1-pillow, all
  talk panels) and the lamp or a warm line under the door. Sourabh: no phone, nothing, all lights off, moonlight. So
  every present-time shot of her is NEW. The room itself is reused as a reference (home-night-sheet bottom right).
- REUSED as is, for the B/W flashback: P1 `media/art/s5r-door.png` (her at his door, over his shoulder: answers the
  old review note "reads as shouting at the game, not at her"), P1 `media/art/s5r-angry-b.png` + its existing mouth set
  P1 `media/art/mouths/s5r-angry/` (fits angry-b, P1 ART-MAP), the P1 hook C kitchen rig: `video/assets/img/v9c/hk-grip.png`,
  `hk-open.png` + `hk-spoon.png` sprite (= `media/art/hk-spoon-cut-alpha.png`) + `hk-open-hand.png` on top
  (`video/compositions/hook-c.html`, the shot 4 poses; hk-open alone shows NO spoon), `hk-floor.png`.
- REUSED look: the S4 flashback grade and the v10/v12 PART 2 title moment (make_s1.py, make_s4.py).

## Audio clock (measured)

| Item | File | Speech in file | Placed at | Speech in scene |
|---|---|---|---|---|
| Scold | P1 `media/voice/s5/f2/media/voice/10-dimaag.wav` (7.34 s) | 0.12 to 2.60 ("Kya hai yaar Mummy!" 0.12 to 1.13, "Subah se dimaag kha rahi ho!" 1.42 to 2.60) | 7.13 | 7.25 to 9.73 |
| Mummy NEW | `media/voice/s1/...` (being recorded) | assume 0.10 to 1.70 | 14.60 | 14.70 to 16.30 (M) |
| Narrator | P2 `media/voice/s1n/approved/narr.wav` (4.907 s) | 0.34 to 4.66 | 16.71 (M) | 17.05 to 21.37 (M) |

**Scold cut: use 10-dimaag.wav from 0.000 to 2.700 only.** "ho!" ends 2.543 (timing.json word end), the signal is
under -40 dB from 2.59 and under -55 dB from 2.60; the next word "Jo" starts 2.95. Cut at 2.70 (inside the 2.60 to
2.95 gap) with a 20 ms fade-out; nothing of "Jo banana hai" may leak. Full approved level, not muffled, so
`scripts/lipflap.py` runs on the slice directly.

## Shot list

Scale = whole-panel `.kb` push, origin on her face (or on the window / door in the empty shots). Safe zones for every
shot: faces and text inside x 60 to 940, y 230 to 1500, nothing important in x > 940 from y 900 to 1500.
Night grade (COOL ~.20, blue) on all present shots; the moonlight is our soft steady screen-blend glow on the drawn
moonlit band (no flicker). Clock ticks run from 0.00 to the crash.

| # | Time | Panel | Size | Expression / action | Move | Sound / music / text |
|---|---|---|---|---|---|---|
| 1 | 0.00 to 1.80 | NEW `p2s1v13-room-wide` | WIDE, the whole room, she is small (about a quarter) in the moonlight band on the bed | FRAME 0: the moonlit band across the dark room lands on her face; eyes open, still. Strong silhouette shapes: window bright right, door dark back, bed lower left | 1.00 to 1.04 toward her face; a slow 15 percent dim of the moon glow 0.8 to 1.8 (a cloud, our overlay only) | Sad Trio from 0.00 (no fade-in: it is already playing), low. Clock. TEXT: "Part 2" pill ON at frame 0 (v4 spec: Baloo 2 800, 58 px, #FFF4E6 on rgba(58,34,70,.82), left 80 top 250, box about x 80 to 330, y 250 to 340: must not sit on her face or the window), out 1.40 to 1.80, opacity only |
| 2 | 1.80 to 3.20 | NEW `p2s1v13-window` | ENVIRONMENT: the open window from inside, moon outside, light on the bedside table and pillow edge | Nobody in shot. The night is still; the light is the only thing alive | drift 18 px left plus 1.02 to 1.05 | two or three sparse cricket chirps through the window (2.0, 2.7) |
| 3 | 3.20 to 4.60 | NEW `p2s1v13-bed-foot` | LOW from the foot of the bed, blanket stretching away, she is small at the far end on the pillow | Eyes open, staring at nothing | 1.00 to 1.05 along the blanket toward her face (the "coming to her face" move) | clock |
| 4 | 4.60 to 6.60 | NEW `p2s1v13-bed-side` + EDITS E1, E2 (hard swaps) | MEDIUM-WIDE, she lies facing us, about half the frame, door shut in the background RIGHT | Very sad: brows up in the middle, lips pressed, glassy eyes. Slow blink: open 4.60, half (E1) 5.30, closed (E2) 5.42, half 5.80, open 5.92. Then she lets them close: half 6.25, closed 6.37, held | ONE push 1.02 to 1.08 across all poses (same origin) | clock; music unchanged |
| 5 | 6.60 to 7.20 | REUSE P1 `s5r-door` | MEDIUM-WIDE, his room over his shoulder, her at his door | B/W memory: her hopeful small smile at his door (mouth as drawn, no flap) | 1.03 to 1.06 | grey dip in 6.45 to 6.60, cut at its peak, out 6.60 to 6.80 (S4 recipe). Clock OFF in the memory |
| 6 | 7.20 to 9.85 | REUSE P1 `s5r-angry-b` (+ his monitor composite as part 1 S5) | MEDIUM-WIDE | B/W: he turns on her and shouts | 1.04 to 1.08 on his face | SCOLD at 7.13 (speech 7.25 to 9.73), lip flap `mouths/s5r-angry/`; Sad Trio ducks 6 dB 7.10 to 9.90 |
| 7 | 9.85 to 10.20 | REUSE P1 `hk-grip` | INSERT (part 1's), kitchen | B/W: her hand on the spoon in the kheer pot | 1.00 to 1.02 | music back up |
| 8 | 10.20 to 10.70 | REUSE P1 hook C rig (hk-open + hk-spoon sprite + hk-open-hand) | INSERT | B/W: her fingers open, the spoon slips at 10.30 and falls out of frame by 10.62 (real speed) | 1.00 to 1.02 | silence on the fall |
| 9 | 10.70 to 11.25 | REUSE P1 `hk-floor` | INSERT | B/W: the spoon on the tiles | 1.00 to 1.03 | soft MUFFLED spoon tink at 10.72 (the echo the crash answers). Grey dip in 11.10 to 11.25, cut at its peak, out 11.25 to 11.45 |
| 10 | 11.25 to 13.10 | EDIT E3 `p2s1v13-bed-wet` | MEDIUM-WIDE, same camera as 4 | Back in colour: eyes open, wet-shining (no tears), her hands pull the blanket a little closer under her chin. The HOLD | 1.05 to 1.08 (continues shot 4's origin) | rustle 11.30; clock back on; music on, very low |
| 11 | 13.10 to 13.90 | EDIT E4 `p2s1v13-bed-startle` | MEDIUM-WIDE, same camera | HARD SWAP on the clang: eyes snap wide toward the door (screen right), brows up, lips parted | whole-frame jolt 3 frames (8 px down, back), then held at 1.08 with a 0.01 creep | CRASH at 13.10, loudest so far. Sad Trio STOPS DEAD on that frame (10 ms declick, no fade). Clock OFF. The lid rattles and settles to about 14.00 |
| 12 | 13.90 to 14.50 | NEW `p2s1v13-door-dark` | ENVIRONMENT, her POV: the shut door in the dark | Nobody. The door, the silence: what was that? | 1.00 to 1.03 toward the handle | TRUE SILENCE from about 14.00 (no clock, no music, nothing) |
| 13 | 14.50 to 16.55 (M) | NEW `p2s1v13-sit-talk` + lip flap | MEDIUM-WIDE, she has sat up, turned to the door (screen right), about half the frame, face in the upper third | Worry wipes the sadness off: brows up, eyes wide on the door. TALK | 1.00 to 1.04 on her face | sharp blanket rustle 14.50; MUMMY "Beta? Kya hua? Theek ho?" 14.70 to 16.30 (M); mouth0 after |
| 14 | 16.55 to 23.00 (M) | FREEZE on shot 13's last frame | same | Half up, eyes on the door, mouth closed | slow creep 1.04 to 1.08 over the whole freeze (never fully still under the narrator) | see Title moment |

Lines per panel: s5r-angry-b 2.5 s (scold), sit-talk 1.6 s. Longest single panel: bed-side chain 2.0 s, freeze 6.45 s
(the approved title device). Every hard cut sits in silence or on the clang.

## Title moment (the approved v10/v12 look, plus one line)

- 16.55 (M) FREEZE: 1-frame flash (brightness 1.18), then grade to brightness .85 saturate .4 contrast 1.06 over 0.10 s
  (colour drains), freeze vignette in over 0.3 s. Silence.
- 16.55 letterbox bars slide in (211 px each, 0.6 s, sine.inOut).
- 16.75 "PART 2" (Baloo 2 800, 190 px, #FFF4E6) fades up 0.7 s from scale 1.04 to 1.00, letter spacing 2 to 14 px over
  2.2 s; 17.05 the amber rule (#FFC46B, 6 px) opens to 360 px; 17.15 "Mummy ka birthday" fades up. Soft dark scrim
  behind the block. Block: PART 2 top 1000, rule about 1210, subtitle about 1240 to 1310.
- 16.71 narr.wav, -5 dB as v12 (speech 17.05 to 21.37), no lip flap.
- 21.65 "Ek ghanta pehle" fades up (0.5 s, rise 8 px) UNDER the subtitle at top 1350: Baloo 2 800, 72 px, amber #FFC46B
  (the time-card amber), text shadow 0 3px 14px rgba(0,0,0,.5). Inside x 60 to 940, above y 1500 and the bottom bar
  (1709).
- HOLD to 23.00, then a hard cut into S1b (his room). Title and bars cut with the shot (S1b decides its own entry).
- Her face on the freeze must sit above y 900 (the sit-talk prompt asks for the face in the upper third); check it on
  the safe-zone sheet with the title on.

## ART LIST (NEW only)

Two grids of four DISTINCT camera setups, then EDITS. **Grid A and Grid B are independent: run them in PARALLEL in
two fresh ChatGPT image chats (two tabs).** The edits hang off Grid A's `bed-side` and run after it is cropped and
upscaled, one after another, each from the ORIGINAL `p2s1v13-bed-side-hd` (never edit-of-edit), ART-MAP Version B
method (square crop, edit, `edits/fitpaste.py`, feathered face ellipse, rest pixel-identical). Then
`scripts/crop_grid.py`, `scripts/upscale_art.sh`, contact sheet, framing checker (every panel at most about half),
anatomy check at full size (eyes, hands, five fingers, NO phone, no tears or cheek dots). Record all in ART-MAP.md.

**Upload with BOTH grids:** `brand/characters/home-night-sheet.png` (her bedroom at night, bottom right panel),
P1 `media/art/s6a-bed-sad-hd.png` (her lying in this bed, nightie, braid), P2 `media/art/p2s1-c-talk2-hd.png` (her face
and outfit), `brand/characters/mummy-beta-sheet.png` (her face). Grid B also: P2 `media/art/p2s1-sit-dark-hd.png`
(her sitting in this bed).

### Grid A (Tab 1): lying awake. Slots: TL room-wide, TR window, BL bed-foot, BR bed-side

> Use the uploaded images as the reference for the cartoon style, for MUMMY and for her bedroom. Keep the exact
> illustration style of the uploaded panels (clean line art, soft painted shading, warm Indian family cartoon). MUMMY
> exactly as in the uploaded bed panel: Indian woman in her early 50s, pale lavender cotton nightie, long black braid
> over one shoulder, small bindi, thin gold bangles. Her bedroom exactly as the night bedroom on the home sheet:
> wooden bed with the floral sheet and the maroon checked blanket, framed floral pictures, grey wardrobe with a plant
> on top, the wooden door in the back wall, the window with the floral curtain on the right wall, the bedside lamp.
> It is late at night and ALL LIGHTS ARE OFF: the lamp is OFF, there is NO light under the door, no screens, and NO
> PHONE anywhere in any panel (ignore the phone in the reference). The window is OPEN, both panes swung open, curtain
> drawn aside, and cool pale-blue moonlight pours in: one soft moonlit band across the floor and the bed and onto her
> face; the rest of the room in deep blue shadow but still readable. Her face is very sad and quiet: brows tilted up
> in the middle, lips pressed together, eyes glassy. NO tears, no streaks, no drops, no shine dots on the cheeks.
> Mummy is never bigger than about half the panel and the room always shows around her; no close-ups, no waist-up.
> Make a clean 2x2 grid of four EQUAL vertical 9:16 panels, thin white gutters, no text or numbers anywhere.
> Panel 1 (top left), WIDE from the far corner, like the night bedroom on the home sheet: the whole room, the bed in
> the lower left with Mummy lying on her side under the blanket, small (about a quarter of the panel), her face in the
> moonlit band, eyes open; the open window on the right with the blue light streaming in; the door shut and dark in
> the back wall.
> Panel 2 (top right), the open window seen from inside near the head of the bed: both panes open, the curtain drawn
> aside, a round moon high in a dark blue sky behind tree branches, moonlight falling across the bedside table (lamp
> off) and the edge of the pillow and blanket. Nobody in this panel.
> Panel 3 (bottom left), LOW from the foot of the bed: the blanket and floral sheet stretch away in the moonlit
> foreground; at the far end Mummy lies on her side on the pillow facing us, small (about a third of the panel
> width), eyes open, staring at nothing; headboard, framed pictures and wardrobe behind her.
> Panel 4 (bottom right), MEDIUM-WIDE from the window side at mattress height: Mummy lies on her side facing us, her
> head on the floral pillow on the LEFT of the panel, her body under the blanket stretching to the right, the braid
> over her shoulder, the blanket up to her shoulder, both hands resting near her chin on the blanket edge (five
> fingers each, bangles visible). Moonlight on her face, her face in the upper middle of the panel, eyes open looking
> down at nothing, lips CLOSED and pressed. She fills about half the panel width; behind her the dark room, the
> wardrobe, and the shut wooden door on the RIGHT side of the panel.

### Grid B (Tab 2): the sit-up and the door. Slots: TL sit-talk (TALKING), TR sit-front (alternate), BL door-dark, BR sit-wide (spare)

> Use the uploaded images as the reference for the cartoon style, for MUMMY and for her bedroom. Keep the exact
> illustration style of the uploaded panels (clean line art, soft painted shading, warm Indian family cartoon). MUMMY
> exactly as in the uploaded bed panel: Indian woman in her early 50s, pale lavender cotton nightie, long black braid
> over one shoulder, small bindi, thin gold bangles. Her bedroom exactly as the night bedroom on the home sheet:
> wooden bed with the floral sheet and the maroon checked blanket, framed floral pictures, grey wardrobe with a plant
> on top, the wooden door in the back wall, the window with the floral curtain on the right wall, the bedside lamp.
> It is late at night and ALL LIGHTS ARE OFF: the lamp is OFF, there is NO light under the door, no screens, and NO
> PHONE anywhere in any panel (ignore the phone in the references). The window is OPEN, both panes swung open, curtain
> drawn aside, and cool pale-blue moonlight pours in: one soft moonlit band across the floor and the bed and onto her
> face; the rest of the room in deep blue shadow but still readable. Her face is WORRIED and alert: brows raised, eyes
> wide, mouth closed with the lips relaxed together. NO tears, no streaks, no drops, no shine dots on the cheeks.
> Mummy is never bigger than about half the panel and the room always shows around her; no close-ups, no waist-up.
> Make a clean 2x2 grid of four EQUAL vertical 9:16 panels, thin white gutters, no text or numbers anywhere.
> Panel 1 (top left), MEDIUM-WIDE from the window side, moonlight on her face: she has just SAT UP fast in bed, one
> hand pressed on the mattress, the blanket slid down to her lap, the braid swinging over her shoulder, her body and
> face turned toward the shut door on the RIGHT side of the panel, three-quarter view so we see her whole face. Her
> face sits in the upper third of the panel; the lower third is blanket and bed. She is about half the panel height
> (head to lap), the room visible on both sides.
> Panel 2 (top right), the same moment from the foot of the bed, more frontal: she sits up turned toward the door at
> the right edge, same worried face, mouth closed, about 45 percent of the panel height, face in the upper third.
> Panel 3 (bottom left), her view from the bed: the shut wooden door of her bedroom in the dark, its handle, a patch of
> moonlight on the floor tiles in front of it, the corner of the bed and the blanket in the near foreground at the
> bottom. NO light under the door. Nobody in this panel.
> Panel 4 (bottom right), WIDE: the room in the moonlight, the shut door in the right third, Mummy sitting up in the
> bed on the left, small (about a third of the panel height), turned toward the door.

**Lip flap:** `p2s1v13-sit-talk` (or `sit-front` if picked) needs a mouth set: `scripts/align_mouths.py crop` on her
face, upload `face-1024.png` in Tab 2 for the 2x2 mouth grid (closed, slightly open, open, wide; worried eyes and brows
kept in every state), `align_mouths.py cut` (600 s timeout), check `check.png`. States: `scripts/lipflap.py` on the new
take. If the drawn mouth is open in the panel, edit it closed first (face edit) before the mouth set.

### EDITS (Tab 1, after Grid A; each from the original `p2s1v13-bed-side-hd`, face crop about 600 px square)

| Id | File | Region | Prompt (upload the face crop) |
|---|---|---|---|
| E1 | `p2s1v13-bed-half-hd` | face ellipse | "Change only her eyes: the upper lids half lowered, a slow tired blink. Brows, mouth, hair, pillow, light: identical." |
| E2 | `p2s1v13-bed-closed-hd` | face ellipse | "Change only her eyes: fully closed, soft lids, brows still tilted up in sorrow, lips pressed. Nothing else changes." |
| E3 | `p2s1v13-bed-wet-hd` | face ellipse + hands polygon (crop must include the hands) | "Her eyes open and glassy, a wet shine inside the eyes only (no tears, no streaks, no drops, no cheek dots); her hands pull the blanket edge a little closer up under her chin, five fingers each, bangles. Hair, pillow, light: identical." |
| E4 | `p2s1v13-bed-startle-hd` | face ellipse | "Her eyes snap wide open, irises turned toward the right of the picture, brows shot up, lips slightly parted in alarm. Nothing else changes." |

Check each edit against the base at full size (blend test: only the pasted region may ghost).

## SOUND LIST

| Cue | Time | Source | Notes |
|---|---|---|---|
| Sad Trio (Kevin MacLeod, CC BY 4.0) | 0.00 to 13.10 | part 1's file (as P2 `video-p2/s1/music.py`) | from a passage with notes in it (not a phrase end), LOW: about -28 LUFS short-term; ducks 6 dB under the scold; keeps playing through the B/W; HARD STOP on the clang frame (10 ms declick only). Credit already in the caption |
| Clock ticks | 0.00 to 6.60, 11.25 to 13.10 | existing S1 clock (`video-p2/s1/sfx/`) | one a second, quiet; off in the memory, off for good at the crash. No fan, no room tone, no breeze loop (no hum beds) |
| Crickets | 2.00, 2.70 | Wikimedia Commons CC0/PD | two short real chirps, very low, the window shot only |
| Scold | 7.13 | P1 10-dimaag.wav 0.000 to 2.700 | part 1 level, unfiltered, it is the context line |
| Spoon tink | 10.72 | Commons CC0 or Kenney CC0 (small metal) | muffled (low-pass 2 kHz), about 14 dB under the crash: the small sound the crash answers |
| Blanket rustle | 11.30 soft, 14.50 sharp | Commons / Kenney CC0 cloth | the sit-up rustle is quick and loud enough to read |
| CRASH: steel lid on tiles | 13.10 | Kenney CC0 "Impact Sounds" metal plate hit + a synthesized spin-wobble tail (numpy), or a Commons CC0 lid/pot drop | strike, wobbling spin, settle: 1.0 to 1.5 s total, the LOUDEST moment so far, true peak under -1 dBTP. Heard through her door: low-pass about 6 kHz and a short hall reflection. The SAME file is S6's crash (there unfiltered, beside him). Files in `media/sfx/` with CREDITS.md |
| True silence | about 14.00 to 14.50 | | digital zero except the rustle at 14.50 |
| Mummy NEW | 14.60 (M) | the new take | at S1's dialogue loudness: measure `video-p2/s1/her-only.wav` (ebur128) and match it |
| Narrator | 16.71 (M) | narr.wav | -5 dB (about -27 LUFS) as v12; silence around it, no whoosh, no music under the title |

## Notes for the builder

- New `make_s1v13.py` from `video-p2/s1/make_s1.py` (title block, freeze grade, bars, times.json) and `make_s4.py`
  (`.shot.grey` grayscale(.9) brightness(.78) contrast(.88), `.mem` vignette, the grey dip). No night grade on memory
  shots. `check_framing.py` must pass (max scale 1.08 here).
- S1b (his room, "he has just heard it") follows the hard cut at 23.00; S6's crash reuses this crash file and this
  Mummy take.
