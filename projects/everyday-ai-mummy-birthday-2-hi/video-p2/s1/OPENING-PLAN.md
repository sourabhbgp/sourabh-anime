# S1 opening plan v5: the ring, the freeze, the question (scene 0.00 to 11.90)

Director, 2026-10-05. Replaces the v4 opening (0.00 to 7.40 of `render/s1-v4.mp4`). Answers Sourabh's v4 verdict ("I
still can't feel it") and his four asks plus his later four (shock hit, freeze with PART 2 sliding over it, narrator
question over the freeze, unfreeze into Neha). Everything after Neha's first word is unchanged, only shifted.

## 0. The clock moved: new LEAD = 11.40

- Neha's first word lands at **11.90** (voice time 0.50 + LEAD 11.40). The opening is now about 11.9 s, not 7.4.
- What the LEAD drags (builder): `make_s1.py` LEAD 6.90 to 11.40 and DUR 37.20 to 41.70; every cue in `foley.txt`
  after the opening block (they are voice time + 6.90: add 4.50); `mix.sh` LEAD_MS 6900 to 11400, DUR, the shout boost
  window (+11.40); `music.py` LEAD argument (DIPS, MEMORY and the lie-line entry follow it), plus the new opening layers
  below. The black title shot "t" and the v4 pill and time card are deleted.
- The narrator line is NEW and not yet recorded. All narrator times below assume Claude's line runs about 5.5 s
  spoken (two phrases, 3.5 s and 1.5 s, with a natural pause). Record it (Yatin, calm take, stability 0.5), Sourabh
  approves the take, then re-measure it and slide every time marked (N) by the difference. Nothing is built before the
  take is approved (audio is final before video).
- Script edit needed in `script-roman.txt` / `script-hi.txt` S1 (Sourabh approves): the narrator line
  "Gyarah baj chuke the... aur tabhi, Mummy ka phone baja. Kahin Sourabh toh nahi?" and the new SEE lines.

## 1. What was wrong in v4 (measured)

| Moment | v4 | Part 1 reference | Fix |
|---|---|---|---|
| 0 to 3.4 s music | -26.9 LUFS integrated (RMS -31 to -38 per 0.5 s); Sad Trio from 117.89 is a phrase END (-36 LUFS raw) | Part 1 S6 as posted (`out/final-instagram-b.mp4` 76 to 88 s): Sad Trio **-19.3 LUFS**, LRA 3.8 | +7 dB at least, levelled, from a passage with notes in it |
| Ring 3.5 s | synthetic sine bell, peak -10, RMS -21.6, 6 to 8 dB under the voices (voice window 7.3 to 13.3 s = -13.0 LUFS) | | a REAL bell, loudest moment of the reel so far |
| 5.0 to 6.5 s | -51 / -59.6 dB RMS: ring muffled (700 Hz low-pass, -7 dB) to nothing under a black card | | ring keeps ringing, full band, ducked only under words |
| 6.5 s | one near-black dead frame (card fading out) | | no black anywhere: freeze over the real frame |

## 2. Shot by shot, second by second (scene time, 30 fps, 1080 x 1920)

Panels (no new art): P1 = `projects/everyday-ai-mummy-birthday-hi/media/art/`.
`s6a-bed-sad-hd` (part 1's last sad face), `s6a-thumb-hd` + `s6a-thumb-front` (the insert, our lock / call UI on the
screen quad, as v4), `s6a-bed-hd` (same room, same pose, her eyes OPEN and up: the drawn change from sorrow to hope;
v4 already uses it as shot "w"). Art contingency: if the reviewer does not read `s6a-bed` as hope next to `s6a-bed-sad` at 3.60, the ONE new art
item is a face-only edit of `s6a-bed-hd` (eyes wider, brows lifted, lips parted), pasted onto the panel the way
`s6a-bed-sad` was (P1 ART-MAP), so the room stays pixel-identical. Sad mode easing rules hold (sine only, no pops, no bounce), with two deliberate
exceptions that ARE the design: the jolt at the ring and the hard stop at the freeze.

| t (s) | Shot / panel | Camera (whole panel only) | Picture / overlay | Sound |
|---|---|---|---|---|
| 0.00 | **P1** `s6a-bed-sad` | push 1.03 to 1.055 to 1.40, sine.inOut, origin her face (200, 980) | part 1's last face, phone glow on her face. NO pill, NO time card: the frame is part 1 | Sad Trio already playing (0.15 s fade only, it is a continuation, not a start), clock tick 0.15 |
| 1.40 | cut to **L** `s6a-thumb` (lock screen) | push 1.03 to 1.06 to 3.00, sine.inOut, origin screen centre | lock screen 11:06, class 2 photo with the crayon card, her thumb resting on his face | Sad Trio continues; ticks 1.15, 2.15 |
| 2.97 | | | | **music hard stop** (10 ms fade), clock stops: 30 ms of true silence (the suck-out) |
| **3.00** | L, RING 1 strike A | **jolt**: 3 frames of whole-frame offset +14 / -9 / +6 px (y, x alternating), then jitter +-4 px at 30 fps (new random offset each frame, fixed seed) for the strike (3.00 to 3.40). Scale is >= 1.05, so no edge shows | lock screen swaps in 1 frame to OUR incoming call screen: the class 2 photo stays as wallpaper (his face under the ringing), label "Incoming call", answer / decline buttons, **no name, no number**. Screen bloom: screen-blend glow over screen and thumb 0 to 1 in 0.04 s | **IMPACT + bell strike A + palm buzz**, the loudest instant so far (targets in section 4) |
| 3.40 | L | jitter stops (bell gap) | glow eases to 0.6 | bell gap 0.2 s (Indian / UK double-ring cadence 0.4 on, 0.2 off, 0.4 on, 2.0 off: the "trring-trring" every Indian home knows) |
| **3.60** | cut to **W** `s6a-bed` on strike B | push 1.030 to 1.050, **linear** (ease "none") to 4.00, origin her face: it must still be moving when it stops | her eyes open, up at the phone: hope. Ring light (`s1-wring`) pulses on her face with the strike (0.35 to 1 in 0.05 s, back to 0.6 in 0.3 s) | bell strike B (3.60 to 4.00) with its full natural decay tail |
| **4.00** | **FREEZE** on W | **hard stop**: the push is killed at its current value (1.050), not eased out | freeze frame design, section 3 | dry clock gone; the bell's own decay rings on into the stillness (1.5 to 2 s), plus a 2.5 s dark reverb tail of strike B: the sound hangs in the air |
| 4.05 | W frozen | | **PART 2 slides in** from off-frame left (section 3) | whoosh 4.05 to 4.40 (`whoosh-hit.wav`, existing, re-timed) |
| 4.40 | W frozen | | PART 2 lands, hard settle; amber rule draws 4.45 to 4.75 | low hit 4.40; strings ("Unraveling") begin underneath from 4.45 |
| 4.60 (N) | W frozen | from 4.60: creep 1.050 to 1.065 to 8.20, sine.in (starts imperceptibly; the stop has already read) | "Mummy ka birthday" line rises in 4.70 to 5.00 | **NARRATOR phrase 1** 4.60 to 8.10: "Gyarah baj chuke the... aur tabhi, Mummy ka phone baja." |
| 5.60 | W frozen | | ring light pulses on the frozen face with the strikes (the ONLY live thing in the frozen frame: still ringing) | **RING 2** strikes 5.60 to 6.00, 6.20 to 6.60, ducked under his words |
| 7.85 | W frozen | | PART 2 and its line slide out right, 7.85 to 8.15, sine.in (clear of the next cut) | soft whoosh out, 10 dB under the in-whoosh |
| **8.20** (N) | cut, still frozen, to **A** `s6a-thumb` incoming screen | held mid-shake (+4 x, -3 y px), scale 1.060, creep to 1.075 by 11.00, sine.in | the frozen ringing phone: his class 2 face on the call screen, "Incoming call", no name. Screen glow pulses with RING 3 | **RING 3** in the narrator's pause, strikes 8.20 to 8.60, 8.80 to 9.20, near full: the ring answers "phone baja" |
| 9.20 (N) | A frozen | | | **NARRATOR phrase 2** 9.20 to 10.70: "Kahin Sourabh toh nahi?" over his photo (ring 3 tail ducked) |
| 10.70 to 11.00 | A frozen | | | 0.3 s of only the strings and the ring tail: let the question sit |
| **11.00** | **UNFREEZE** on A, on RING 4 strike A | colour back in 2 frames (hard), jitter +-4 px resumes for the strike, creep continues 1.075 to 1.09 to 11.90 | the phone shakes in her hand again, glow pulses | **RING 4** strike A 11.00 to 11.40, dry and loud, palm buzz |
| 11.50 | A | | her thumb taps answer (v4 press + ripple), call screen 11.58, speaker ON 11.68, timer from 0:00. Still **no name** | tap; ring stops dead before strike B would have come (11.60): the cut-off is the tension snapping. Strings dip out over 0.4 s; clock ticks resume on the voice grid |
| **11.90** | A, then v4 shot "b" etc. shifted | as v4 | "Neha" label appears 12.00 (voice 0.60 + LEAD, the v4 NAME_AT rule): the reveal is her voice first, the name second | **Neha**: "Mummy, sach sach batao..." |

Cut rule check: every cut lands on a ring strike onset (3.60, 8.20) or on silence; no cut on a word. The freeze lasts
4.00 to 11.00 (7.0 s) across two frozen frames; it is never a dead still: a hard stop that reads (moving push killed),
a live ring light, the title in and out, a creep, one cut on a ring, and the narrator.

## 3. The freeze frame design

Built as stage layers in `make_s1.py` (whole-panel filters and overlays only; nothing cut out of a panel moves).

- **Hard stop.** At 4.00 every tween on shot W's `.kb` stops at its current value. The push into it is LINEAR so it
  has speed when it stops; with sine.out it would glide to zero and the stop would not read.
- **Freeze flash.** Frame at 4.00: `brightness(1.18)` for exactly 1 frame, then the freeze grade.
- **Freeze grade** on the shot wrapper, in 3 frames (0.10 s, sine.out): `saturate(0.4) brightness(0.85)
  contrast(1.06)` (60 percent desaturated, 15 percent darker). A dark radial vignette (transparent centre to
  rgba(0,0,0,.45) at the edges) fades in over 0.3 s.
- **The one thing in colour.** The ring light overlay (`s1-wring` on W, the screen glow on A) sits OUTSIDE the
  filtered wrapper, so the warm phone light stays warm amber on a grey frozen frame and keeps pulsing with each ring
  strike. Hope is the only colour in the picture, and it is still ringing.
- **Second frozen frame (8.20).** Same grade, same vignette, entered by a hard cut on ring 3; the insert is held at a
  mid-shake offset (+4 x, -3 y) so it reads as caught mid-vibration.
- **Unfreeze (11.00).** Filters back to none in 2 frames, vignette out in 0.2 s, jitter resumes on the strike.
- **Title "PART 2"** (Baloo 2 800, `video/assets/fonts`, Latin only):
  - "PART 2": 190 px, line-height 1, letter-spacing 8 px, #FFF4E6, text-shadow 0 6px 28px rgba(0,0,0,.65). Centred on
    x 540, text box about x 175 to 905, y 430 to 620: over the dark wall and door, clear of her head (face about y 880).
  - Amber rule under it: 6 px high, #FFC46B, radius 3, centred, y 640, width 0 to 360 px, 4.45 to 4.75 sine.out.
  - Line 2 "Mummy ka birthday": Baloo 2 700, 60 px, rgba(255,214,170,.92), centred, y 665 to 735; rises 10 px and
    fades in 4.70 to 5.00.
  - Motion: the whole title group slides from x -760 to 0, 4.05 to 4.40, sine.out, with `blur(10px)` to 0 over the
    same time; lands on the low hit. Out 7.85 to 8.15: slides +760 x, sine.in, opacity to 0 in the last 0.1 s.
  - All of it inside the safe zone x 60 to 940, y 230 to 1500. Builder checks it on `safe-zone-sheet.png` at 4.50
    and 7.50 (frame scale 1.05 to 1.065 does not move it: the title is a stage layer, outside the push).
- No pill, no time card in the opening any more: the lock screen says 11:06 and the narrator says the hour.

## 4. Sound design

### The ring: a real telephone bell (Wikimedia Commons, CC BY 4.0)

- **Chosen:** "WWS AutomatictelephoneIskraATA2-ringing", Work With Sounds / Technical Museum of Slovenia, **CC BY 4.0**.
  File page: https://commons.wikimedia.org/wiki/File:WWS_AutomatictelephoneIskraATA28211ringing.ogg
  Raw: https://upload.wikimedia.org/wikipedia/commons/3/3f/WWS_AutomatictelephoneIskraATA28211ringing.ogg
  (33.6 s, peak -0.9 dBFS). Measured: a real electromechanical two-gong bell, hammer rate 25.6 Hz, partials about
  3.0 kHz and 8.3 kHz, bursts of about 1.0 s every 5.2 s (first onset 0.43 s), each followed by about 2 s of natural
  bell decay. The decay is what sells "a bell in a silent room".
- **Backup:** "WWS 'Nikola Tesla' telephone - ringing", same licence and author:
  https://commons.wikimedia.org/wiki/File:WWS_8220NikolaTesla8221telephone8211ringing.ogg (same 25.6 Hz hammer,
  brighter). Rejected: Model 500 British ring (CC BY-SA 3.0: share-alike), Iskra Eta 80 (electronic warble, no bell
  body), Telephone.ogg (earpiece ringback, not a ring).
- **Robots / licence checked 2026-10-05:** licence and author read from the file pages' metadata (a one-off Commons
  API lookup with a descriptive User-Agent, not a crawl); `/wiki/File:` pages are open to robots, and
  upload.wikimedia.org disallows only `/wikipedia/commons/archive/`. Both
  candidates are downloaded to the scratchpad only; the builder saves the chosen one to `media/sfx/` (local media,
  not git).
- **Credit (CC BY needs a line, like the music):** caption last line gains "Phone ring: Work With Sounds / Technical
  Museum of Slovenia (CC BY 4.0)". Add it to `sfx/CREDITS.md` and `facts.md`.
- **Story fit:** on our smartphone this is the classic "old phone" ringtone many mothers keep. Light speaker colour
  only: high-pass 250 Hz, -3 dB shelf above 9 kHz, mono, 6 percent small-room reverb. NO low-pass, ever (v4's 700 Hz
  muffle is what killed it).
- **Re-cadence** (new `make_ring.py` or a block in `sfx/make_sfx.py`): strike = file 0.43 to 0.83 (0.40 s of real
  hammering). Strike A = strike + 0.20 s of the file's decay (from 1.43, level-matched by a 15 ms crossfade), strike B
  = strike + the full decay (1.43 to 3.40). One ring = A, 0.20 s gap, B (India / UK cadence). Rings at 3.00, 5.60,
  8.20, 11.00. Ring 4 is A only, cut dead (15 ms) by the tap at 11.50. Export each ring as its own stem so the mix
  can level them separately.
- **Palm buzz** (rings 1 and 4 only, when the phone fills the frame): existing `buzz.wav` pulse shape, 0.40 s with
  each strike, 14 dB under the bell. No wooden-table rattle: in every panel the phone is in her hand.

### The impact (the jump)

New `impact.wav` in `sfx/make_sfx.py` (our own, synthesized): a 3 ms click (noise band 1.5 to 5 kHz, -14 dB re the
body), a body thud (sine falling 120 to 70 Hz with its 2nd and 3rd harmonics, so phone speakers that cannot play sub
still hear it, tau 0.12 s), a sub drop 60 to 38 Hz (tau 0.20 s, 0.7 s long) and a 50 ms brown-noise burst under
180 Hz. Lands sample-aligned with strike A at 3.00, after the 30 ms of true silence. It is a heart jolt, not a comic hit.

### Music

- **0.00 to 2.97 Sad Trio** (Kevin MacLeod, CC BY 4.0), file offset **117.0** (one note earlier than v4's 117.89, so
  the window holds two note onsets, 117.0 and 118.5, of the passage part 1 ended on; fallback 90.0, the densest
  stretch, RMS -33 to -39 raw). Run it through part 1's leveller (`video-v9b/mix/music.sh` LEV chain, 10 s pre-roll)
  and set it to **-20 LUFS short-term**, matching part 1 S6 as posted (-19.3). Starts at full level (0.15 s fade).
- **2.97 hard stop**, no swell. A swell warns the viewer; a dead cut plus 30 ms of silence makes the ring a shock.
- **4.45 on: Unraveling** (Scott Buckley, CC BY 4.0, file offset 5.0, which is a sustained string passage, RMS -23 to
  -32 raw) creeps in under the freeze: -36 LUFS-S at 4.45 rising to -30 by 11.00 (slow 3 s ramps), ducked 10 dB
  under the narrator's words. It does not stop at the unfreeze: it dips to about -40 over 0.4 s at the tap and stays
  low under Neha, then rises with Sad Trio at Mummy's lie line exactly as `music.py` already does (one continuous bed).
  `music.py` LAYERS: the strings layer starts at 4.45 instead of the lie line.
- No music under the impact or ring 1 (3.00 to 4.40). The bell alone owns the moment.

### Loudness targets (scene mix, after the -14 LUFS integrated pass and the -1.5 dBTP limiter)

Reference: the call voices in v4 measure -13.0 LUFS integrated (7.3 to 13.3 s). Measure every target below with
`ebur128` momentary (M, 400 ms) or short-term (S, 3 s) on the final `mix.wav`.

| Element | Target | Relation |
|---|---|---|
| Sad Trio 0 to 2.97 | -20 LUFS over the clip (momentary within -23 to -17), clock ticks peak about -30 dBFS | part 1 S6 level |
| 2.97 to 3.00 | digital silence | the suck-out |
| Impact + ring 1 strike A (3.00) | **-9 LUFS-M**, true peak at the limiter ceiling (-1.5 dBTP) | 2 to 4 LU above the loudest speech moment so far: the loudest instant of the reel |
| Ring 1 strike B (3.60) | -11 LUFS-M | still above the voices |
| Ring 1 tail under the freeze (4.00 to 5.5) | -20 decaying to -32 LUFS-M | hangs, never cut |
| Whoosh in / low hit | whoosh peak -20 LUFS-M, hit -16 LUFS-M | always under ring 1 |
| Narrator | -13 LUFS over his phrases | same as the call voices (measured -13.0) |
| Ring 2 (under phrase 1) | **-24 LUFS-S under his words**, back to -16 in his gaps; sidechain on the narrator stem, 80 ms attack, 300 ms release, full band | 10 dB under the words, never muffled |
| Ring 3 (8.20, his pause) | -13 LUFS-M strike A, ducked to -24 once phrase 2 starts | about voice level |
| Strings under the freeze | -36 rising to -30 LUFS-S in gaps, about -40 under words | |
| Ring 4 (11.00, unfreeze) | -11 LUFS-M, cut dead at 11.50 | |
| Tap 11.50 | peak about -30 dBFS (as v4) | |
| Whole scene | -14.0 LUFS integrated (+-0.15), TP <= -1.5 dBTP | `mix.sh` loop as now |

Checks for the reviewer: (1) the max momentary loudness of 0 to 11.9 sits at 3.00 to 3.40 and is >= the max
momentary of any Neha / Mummy line; (2) no 0.5 s window from 0 to 11.9 is below -40 dB RMS except 2.97 to 3.00;
(3) the ring is audible (above -30 LUFS-M) at every strike 5.60, 8.20, 11.00.

### Stems and mix plumbing

- Narrator: new stem `narr.wav` (approved take), split at its natural pause and placed at 4.60 and 9.20 (N). Add it to
  `voice.wav` before the duck envelope is computed so the strings and ring 2 / 3 duck under him.
- Ring and impact: cues in `foley.txt`; ring 2 and ring 3 ducking applied in the mix from the narrator envelope
  (same method as `music.py`'s duck, 80 / 300 ms), not baked at a fixed gain.
- Clock ticks: 0.15, 1.15, 2.15, then OFF from 2.97 (the freeze stops time); resume after the tap on the shifted
  voice grid.

## 5. Why a viewer will feel it

1. The first 3 s are part 1's own image, music and loudness, so the viewer drops straight back into her sorrow, with no title in the way.
2. The ring comes out of 30 ms of silence as a real bell plus a body hit, louder than anything before it, so the viewer's body jumps before the mind does.
3. It rings over her son's class 2 face, and her eyes open with hope. The viewer hopes with her: is it him?
4. The freeze stops time at that hope. Only the phone's warm light stays in colour and keeps pulsing, so the ring is never let go.
5. The narrator asks the viewer's own question out loud. The answer is withheld for about 7 s and then given by a voice (Neha), not a label. That suspense is what keeps them watching part 2.
