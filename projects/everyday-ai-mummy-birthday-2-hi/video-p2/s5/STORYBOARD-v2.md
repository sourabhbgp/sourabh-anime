# Part 2, S5 storyboard v2: ChatGPT with the live camera, then the copy (CARD REWORK)

Director: 2026-10-06 night (session seventeen). Replaces the v1 build (`make_s5.py`, render `render/s5-v1.mp4`, 21.13 s).
Script: `../../script-roman.txt` "S5 v2" lines and the CARD REWORK block (no gift paper, no ribbon, no writing). Shared
assets: `../CARD-ASSETS.md`. S4 plan (grid S lives there): `../s4/STORYBOARD-v5.md`.

Mode: still the sad block, a little warmer once ChatGPT answers; the montage is fast (hope). Sine easing, no pops, no
stickers in S5 (the v1 "Glue nahi?" sticker is retired with its line; the script allows one S5 sticker, none is needed).
Every shot moves; pose changes are drawn panels or masked edits; nothing cut out of a panel moves. HIM panels about half
the frame; inserts and the phone POV may be close.

## Fixes carried in

- The S4 to S5 headphones jump: S4 v5 ends with the headphones on his NECK; S5 opens on him putting them ON (a drawn pose
  edit of `p2s5-whisper`, hard cut on the action into `whisper`).
- Fine-tuning list items (STATE): "materials not all clearly shown" is solved by the camera view (all his things on one
  screen); "5 s on one drawing" and "words on the wrong page" are gone with the new montage (no writing).

## Audio (approved, fixed): `media/voice/s5/v2/approved/s5-audio.mp3` (14.76 s), laid at **LEAD 1.30**

Measured (silencedetect -40 dB, 0.18 s), file time -> scene time (+1.30):

| Words | File | Scene | Speaker |
|---|---|---|---|
| "Mummy ka birthday hai," | 0.27 to 1.42 | 1.57 to 2.72 | BETA whisper |
| "ek ghanta bacha hai..." | 1.71 to 2.68 | 3.01 to 3.98 | BETA |
| "ye dekho," | 2.91 to 3.36 | 4.21 to 4.66 | BETA |
| "mere paas bas ye hai." | 3.66 to 4.90 | 4.96 to 6.20 | BETA |
| "Kya banaun?" | 5.20 to 5.59 | 6.50 to 6.89 | BETA |
| "Shaadi card ka safed hissa lo," | 6.46 to 8.25 | 7.76 to 9.55 | CHATGPT (already filtered, in his headphones) |
| "aur bachpan wali wahi drawing phir se banao." | 8.59 to 10.88 | 9.89 to 12.18 | CHATGPT |
| "Perfect nahi chahiye..." | 11.21 to 12.16 | 12.51 to 13.46 | CHATGPT |
| "wahi is card ki jaan hogi." | 12.48 to 14.07 | 13.78 to 15.37 | CHATGPT |

The builder re-measures (20 ms RMS) and moves cuts, never the audio. Lip flap: his whisper only, states from
`scripts/lipflap.py` on the approved mp3 cut at file 6.10, capped at state 2 (small), on `p2s5-whisper` only.

## Duration: 20.55 s (v1 21.13)

## Shot table

| # | Start | End | Panel | Size | Action / expression | Move | Overlay | Sound |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.30 | EDIT `p2s5-hpon` (HIM) | MEDIUM-WIDE (the `whisper` framing) | both hands at the cups, lifting the headphones from his neck up onto his ears; the phone face down in his lap; face set, practical | 1.03 to 1.05, origin on his head | none | cups slide 0.30 (P1 `swish-soft.mp3` 0.15 s, hp 1 kHz, 0.03); from 0.95 the clock and room low-pass to 1.2 kHz over 0.3 s (the cups are on) |
| 2 | 1.30 | 4.15 | REUSE `p2s5-whisper` (TALK) | as 1 | cut on the action (cups now on, phone up near his mouth); whisper "Mummy ka birthday hai, ek ghanta bacha hai..." | 1.03 to 1.06, his face | none | flap 1.57 to 2.72, 3.01 to 3.98 |
| 3 | 4.15 | 6.40 | CAMERA POV (code) | the phone in his hand from his eyes, the room blurred behind (v1 `scr` method) | "ye dekho, mere paas bas ye hai": our own voice-mode screen with the LIVE CAMERA: the camera view shows his things on the rug; the view drifts slowly across them as he moves the phone: the wedding card's cream inside, the sketch pens, the old card | whole frame 1.00 to 1.03; INSIDE the screen the camera image drifts (its own layer, clipped to the screen: a camera feed, not a warped panel) from the wedding card (4.15) to the pens to the old card (6.20) | Camera view (spec below) | a tiny UI tick when the camera opens, 4.18 (8 ms, 3 to 6 kHz, -48 dBFS) |
| 4 | 6.40 | 7.55 | `p2s5-whisper` (TALK) | as 2 | "Kya banaun?" eyes on the screen | 1.06 to 1.08 | none | flap 6.50 to 6.89 |
| 5 | 7.55 | 9.75 | CAMERA POV | as 3 | ChatGPT answers: the orb lights with her voice (v1 orb recipe, driven by ChatGPT's loudness); the camera view rests on the wedding card's cream inside page ("safed hissa") | 1.00 to 1.03; inside, the camera image eases 4 percent closer to the cream page | camera view + orb | none |
| 6 | 9.75 | 12.40 | REUSE `p2s5-listen` (HIM) | MEDIUM-WIDE | "aur bachpan wali wahi drawing phir se banao": he listens, hand on the ear cup, eyes on the phone in his lap (as drawn; the old card is reached by the camera in 7, not by an eye edit) | 1.03 to 1.07 (v1) | phone glow on his face (v1 `LISTEN_GLOW`, following ChatGPT's loudness) | none |
| 7 | 12.40 | 15.55 | CAMERA POV | as 3, the screen a little larger in frame | "Perfect nahi chahiye... wahi is card ki jaan hogi": the camera view travels onto the OLD CARD and holds on the drawn boy and Mummy holding hands | 1.00 to 1.06 (the phone POV is an insert); inside, the camera image drifts from the pens (12.40) onto the old card by 13.70 and eases in 6 percent on the drawing to 15.55 | camera view + orb | none. MUSIC lifts from 15.37 (end of ChatGPT) |
| 8 | 15.55 | 16.35 | EDIT `p2s5-cut-land` (INSERT) | INSERT (v1 `cut` framing) | MONTAGE: his scissors cut a clean LANDSCAPE piece from the wedding card's cream inside | 1.00 to 1.05 | none | snip x2, 15.60 and 15.95 (v1 recipe) |
| 9 | 16.35 | 17.35 | NEW `p2s5-copy` (INSERT, grid S) | INSERT | the old card propped at the LEFT, the new piece side by side at the RIGHT; his yellow pen at the upper left: the SUN; hard swap at 16.85 adds the HEART (state change of the composite only, a montage jump) | 1.00 to 1.04, origin between the two cards | NEW CARD parts: sun from 16.35; + heart from 16.85. OLD CARD (aged) on the left card | felt-tip squeak 16.40, 16.88 (NEW synth below) |
| 10 | 17.35 | 18.35 | EDIT `p2s5-copy-b` (INSERT) | as 9 | his pen hand now at the lower right (pink pen): + the BOY from 17.35, hard swap at 17.85: + MUMMY (and the grass) | 1.04 to 1.07 (continues 9's push) | NEW CARD: sun, heart, boy; + Mummy and grass from 17.85 | squeak 17.40, 17.90 |
| 11 | 18.35 | 20.55 | NEW `p2s5-side` (INSERT, grid S) | INSERT | the two side by side, propped against the box in the lamp light: the old crayon one at the LEFT, his new sketch-pen copy at the RIGHT, matching, his a little wobblier. The last image of S5 | 1.00 to 1.05, origin between them | OLD CARD (aged) left, NEW CARD complete right | a soft breath out as cloth 18.60 (0.02); hard cut to S7's clock |

Pacing: 1.3 (the action), 2.85 (the ask), 2.25 (the camera), 1.15, 2.2 (the answer starts), 2.65 (he looks at the old
card), 3.15 (the soul line on the old card), then the montage 0.8 / 1.0 / 1.0 and the 2.2 s finish.

## Continuity

- His look: navy t-shirt, grey track pants, the black headphones ON his ears from shot 2 to the end (both cups on the
  ears, never one), slides off beside him; the room as S4.
- Things on the rug: the open box, the wedding cards (one opened: red-and-gold outside, cream inside), the sketch-pen tin,
  the boat and the elephant, the old card OUT of its sleeve (he took it out in S4), the phone. Gift paper and the ribbon
  roll may sit in the pile in reused panels but are never featured or used.
- The new card: landscape, the same size and shape as the old card (1.15 : 1), cut in 8, drawn in 9 and 10, complete in 11.
  No border, no fold, no ribbon, no writing.

## Overlays

**Camera POV (shots 3, 5, 7)**: the v1 `SCREEN_UI` phone (our own voice-mode screen, "ChatGPT" as plain text, the orb,
two round buttons, no logo) with ONE change: the screen background is the live camera view, full-screen inside the phone,
the orb smaller at the bottom third over a soft dark gradient so it reads; a small round "camera on" icon (our own drawn
camera glyph) in place of the mic button. The camera image = `media/runs/2026-10-06-camera-things.png` (the image sent in
the real run: the opened wedding card, five sketch pens, the old card), cool white-balanced for the night, with the OLD CARD
(aged) composited over its card quad (builder measures; the run image's card is close but not exact). It is drawn art
already in our style; no new image. The phone outline and UI are code; the room behind is `p2s5-listen` blurred (v1).
**NEW CARD parts (9, 10, 11)** and **OLD CARD**: `../CARD-ASSETS.md`. Parts appear in one frame (a montage jump), never
wiped on (a pen line that draws itself would be a moving cut-out).

## SOUND LIST

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| on S4's tick grid | the hall clock | v1 recipe | v1 | low-passed 1.2 kHz from 0.95 (headphones on) |
| 0.30 | headphone cups slide on | P1 `swish-soft.mp3` 0.15 s, hp 1 kHz | 0.03 | |
| 4.18 | camera opens, UI tick | NEW synth `ui-tick.wav` | -48 dBFS | |
| 15.60, 15.95 | scissors | v1 `sfx` snip | v1 | |
| 16.40, 16.88, 17.40, 17.90 | felt-tip squeak on card | NEW synth `pen-squeak.wav`: 0.18 s of band-passed noise 1.5 to 4 kHz with a slow 6 Hz amplitude wobble | about -44 dBFS | one per new part |
| 18.60 | breath out as cloth | P1 `swish-soft.mp3` lp 1.5 kHz | 0.02 | |

Removed: glue stick, ribbon pull, gift-paper fold, the write-on pen.

**Music** (`s5/music.py`, the bed continued from S4 at S4's end level -3 dB): the v1 shape, re-timed: duck under his
whisper from 1.30 (WD -7), a little less under ChatGPT from 7.76 (GD -5) to 15.37, the hope lift from 15.55 (the montage)
to piano +1 dB / strings -1 dB, held to 20.55 (S7's music starts at exactly these levels). Code change: `GPT = S5_LEAD +
6.46`, `END = S5_LEAD + 14.07`, `MONT = T("cut")` (the new shot id), the first duck point at 1.30 (was 1.05).

## ART LIST

Reused: `p2s5-whisper` (+ its mouth set), `p2s5-listen`, the v1 phone UI, the run's camera image.
Retired: `p2s5-nod`, `p2s5-draw`, `p2s5-write*`, `p2s5-tie`, `p2s5-done`, `p2s5-card-hero*`, `write-lines.json`. Delete
after v2 is approved.

New (grid S panels `p2s5-copy` and `p2s5-side`: prompts in `../s4/STORYBOARD-v5.md`, grid S), plus three single edits
(Version B: square crop, edit, fitpaste back, feathered paste, diff against the base):

1. `p2s5-hpon` (base `p2s5-whisper`, head, both arms and hands, the lap): "The same picture, only his arms, hands and the
   headphones change: his phone now lies face down in his lap, and with both hands he is lifting the black over-ear
   headphones from round his neck up onto his ears, the cups just reaching his ears, his eyes down, face set and quiet.
   Five fingers on each hand." Mask: the head, both arms, hands and lap; the room, the rug, the box and the pile
   pixel-identical.
2. `p2s5-cut-land` (base `p2s5-cut`, the cut piece only): "The same picture, only the piece being cut changes: the
   rectangle he is cutting from the cream inside page is LANDSCAPE, wider than tall (about 1.15 times), the scissors at its
   right edge; everything else exactly the same." Mask: the cream page area and the scissors.
3. `p2s5-copy-b` (base `p2s5-copy`, the hands only): "The same picture, only his hands change: his right hand now holds an
   uncapped PINK sketch pen with its tip at the LOWER RIGHT area of the cream card, his left hand at the card's upper edge
   holding it still. Both cards stay blank and exactly where they are." Mask: both hands and the pens; the two cards
   pixel-identical (they are covered by composites anyway).

S5 new ChatGPT images: grid S (1, shared with S4) + 3 edits = 4.

**Gate before the build:** `hpon` both cups at the ears and both ears normal (never a cup behind an ear), five fingers,
the room pixel-identical (diff); `copy` and `copy-b` both cards blank, same size and landscape; `side` both cards blank and
the same size; `cut-land` landscape.

## Builder notes

- `make_s5.py` rewritten from v1: new `VOICE` path (v2 approved), `LEAD = 1.30`, new CUTS; the camera POV is v1's `scr`
  block with a `camview` layer (the run image + OLD CARD composite) inside a clip-path of the screen, its own translate/scale
  tweens per shot; `gpt_env()` window 7.55 to 15.60 (scene). `--dur` prints 20.55; `--start cut` must work for music.py.
- Render as `render/s5-v2.mp4`. S7's `music.py` and the join must point at `s5-v2.mp4` (see `../CARD-ASSETS.md`).

## Decisions for the producer

0. STYLE RISK to check on the contact sheet: the run image is a ChatGPT render, softer and more photographic than our
   cel style. If it reads foreign next to `whisper`, a code pass on the feed only (posterize to about 12 levels per
   channel, a light edge darken, cool night white balance) before any new art is considered. It sits inside a phone
   screen, so a slightly different look is plausible, but Sourabh judges it.
1. The camera view is the image from the real 2026-10-06 run (it is what ChatGPT actually looked at), dressed in our own
   UI, with the exact old card laid over its card.
2. ChatGPT's line "aur bachpan wali wahi drawing" plays over his listening face; "wahi is card ki jaan hogi"
   plays over the old card on his camera: the line and the picture say the same thing.
3. No sticker in S5 now (the old one belonged to the ribbon line).
4. The montage shows the four parts in two hand positions with jump swaps (a montage), and ends on the two cards side by
   side, held 2.2 s: the AI payoff without any writing.
