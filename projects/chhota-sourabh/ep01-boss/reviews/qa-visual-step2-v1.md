# Visual QA: ep 01 "Ghar Ka Naya Boss", step 2 v1 (2026-11-27)

Render: `step2/out/step2-v1.mp4` (45.93 s, 1080x1920, 30 fps). Watched straight through as a stranger (2 fps contact
sheets), then every shot: each drawing in `step2/shots/<id>/` at full size (crops), consecutive render frames at the
pose swaps (12, 18, 05, 03 glint), a pixel diff of every drawing against its shot's base (what changes outside the
moving part), the seq.json times against the A3 word times, and the end fade luminance. Step 1 cuts, timing and
camera are approved and not judged. Working files: `reviews/qa-visual-step2-v1/` (sheets, crops, diffs).

## Verdict

The film is alive now. Lip sync is clean everywhere (closed in every silence, no mouth moves on someone else's
line, one mouth set per shot except 03), the room stays pixel-still in almost every shot, and the best beats work:
the finger rise and wag in 08, the palm snap in 11, the foot out-and-back in 14, the eyes drop in 17, the reach in
19. What will catch Sourabh: four drawings that are off-model or misread for a third of a second (18 wave, 05
squat, 12 snort, 03 chin mouths), an arrival in 16 that flickers, and a steppy ending reach. Not ready to show;
the top 8 fixes are small, mostly redraws of single drawings.

## Shot table

| Shot | ok/fix | What reads wrong | Exact fix |
|---|---|---|---|
| 01 Papa's hand 0.00-1.80 | fix (small) | Pat reads and lands on "dhyan". But nothing moves until 1.07: the hook's first second is a still. The hand-lift drawing also redraws hair strands under the hand (hair springs for 2 frames). Blink is clean (half, closed, half). | Move the blink to 0.35-0.55 (on "beta") so frame one has life; keep the pat at 1.07-1.33. Repaste hand-lift with the plate's hair outside the hand's own pixels. |
| 02 feet 1.80-2.40 | ok | One swing, legs only, room still. Fine for 0.6 s. | None. |
| 03 throne 2.40-6.20 | fix | Lip sync timing correct; glint reads (2.47-2.67). Problems: (a) two mouth styles in one shot: before the chin lift "slight" is a small oval and "aa" a small open mouth; after it, chin-slight is a wide toothy grin (bigger than the pre-chin aa) and chin-aa a round o. On "boss main hoon" the mouth jumps style. (b) The chin-up head is a full head redraw (hair outline boils at 4.87). (c) The feet-up kick curls the toes into a fist: reads as a cramp, not a kick (6 frames, feet are 20% of frame). | Redraw chin-slight and chin-aa at the pre-chin set's scale and shape (slight = small oval, aa = the existing small aa); smug closed mouth stays. Paste the chin-up face and glasses inside the plate's hair outline, or add one in-between on 4.84. Feet: redraw as both feet tipping up from the heels, toes up, soles flat to camera; or drop the kick. |
| 04 Mummy reverse 6.20-7.30 | ok (weak) | Blink on the cut, brow up inside it, eyes drop to the phone at 7.0: correct order. At phone size the brow rise is mild, she reads "pleasant noticing", not "really?". | Optional: push the raised brow 4 to 6 px higher with a slight arch, other brow level (features only). |
| 05 slide 7.30-8.70 | fix | The slide reads as an action and lands on the SFX. But the landing squat (s08, s10, 7.63-7.90) and the slide drawings (s03, s04) are off-model: head about 1.3 to 1.5x the seated and standing head, spikier hair, gritted-teeth grimace, sharper eyes. For a third of a second a different, angrier kid lands, then the soft round-faced boy stands up. Also the shelf radio and the chair slats change between 05a, the slide drawings and 05 (red in the diff), a small flicker behind him. Bounce is a whole-body swap with a new face (small pop). | Redraw s03 to s11 from the 05 plate's head (same face design, crown-to-chin within 10% of 05), mouth a small "oof" o, no teeth, brows level. Paste only the boy region so the radio, slats and crest stay one plate's pixels. Bounce: body lift only, face pasted from the plate. |
| 06 over shoulder 8.70-10.29 | ok (weak) | His head tilt reads. Her "eyes up at him" never reads: in 06_mum-up her eyes already look down at the phone at phone size, so the motive beat (she glances at the boss, then ignores him) is lost. Thumb scroll invisible (fine). | Redraw mum-up with irises clearly lifted toward camera-right (whites under the iris), 8.70-9.20, then down. |
| 08 two-shot 10.29-14.90 | ok | Best talking shot. Finger rises on "Mummy", wags on "zyada" and "nahi", holds up; mouth closed in both pauses; her blink and widening smile on "jayengi" read. Minor: he never blinks in 4.6 s. | Optional: one kid blink in the 12.75-13.05 pause (features only). |
| 09 table 14.90-17.80 | ok | Phone held, lowered, laid down on the SFX, hand lifts, travels, fingertip on the rim on the tick. Five fingers, bangle constant, room still. e and f are near-identical (a hover, fine). | None. |
| 11 stop palm 17.80-20.40 | ok (weak end) | Palm snap on "khana" is the comic hit and lands. Lip sync clean. Her fingers "retract" on "biscuit" is only a finger curl at the table edge: invisible at phone size, so the payoff (she obeys) is not seen. | Redraw fingers-back so her hand pulls back 40 to 60 px toward her knee (wrist moves), not only a curl. |
| 12 Mummy laugh 20.40-21.90 | fix | Blink then press then snort is the right arc and the snort gag reads. But the snort drawing changes 28% of the frame: head shape wider, hair outline, nose, the dupatta folds and print, the kurta. For 0.27 s the head bulges and the dupatta boils, then snaps back ("bulb blinking"). Press vs base is almost the same, so the laugh does not visibly grow before the snort. | Rebuild the snort as features only on 12_face-press: puffed cheeks, pressed lips, squeezed eyes with irises showing, pasted inside the face outline; hair, dupatta and kurta stay plate pixels. Make face-press clearly fuller (cheeks a little rounder, lips tighter) so the laugh grows in two steps. |
| 13 night corridor 21.90-23.90 | fix (small) | Turn lands (hard cut, blue, silence). The shadow lean is two near-identical drawings that tip sideways, about 3% of frame: at phone size it hardly reads, so the two silent night stills stay mostly still. | One clear forward lean: shadow head and shoulders lengthen up the floor toward the corridor (about 8 to 10 degrees), 2 in-betweens out on twos, hold 0.4 s, 2 back; legs planted. |
| 14 feet 23.90-26.10 | ok | Reads: foot lifts on the first rustle, hovers over the threshold, draws back on the second. Right foot planted (its outline wobbles 1 to 2 px in d05, not visible). d02 shin shading blotchy at full size only. | Optional: clean the d02 shin. |
| 15 leaning out 26.10-28.28 | ok (weak) | Lean on "Mummy..." is one hard swap of the whole boy (head, arm, back): reads as a small jump. Mouth open the whole word from behind is fine. | Add one in-between (half lean) at 26.37. |
| 16 Mummy arrives 28.28-30.41 | fix | Three arrival drawings in 0.25 s, each with a different face (smile, neutral, soft) and a jumping dress print: reads as a flicker, she pops in rather than walks in. Her lip sync on "Kya hua boss?" is good (features only). His peek is a whole-boy swap (small pop). | Spread the arrival over 28.28-28.80 on twos (4 drawings), one face drawing (the plate face) carried on every pose, dress print from the plate. Peek: paste head and shoulder only. |
| 16b his plea 30.41-34.30 | ok | Lip sync clean, closed in the pause, blink at 32.43 with the brows rising inside it: correct method. The "ee" mouth (d05, d10: wide, teeth showing) reads whiny-grimace on "jaana" and "chalo"; acceptable for a scared 4-year-old but it is the strongest face in a quiet plea. | Optional: shrink m-ee by about a third (less teeth). |
| 17 she bends 34.30-37.76 | ok | Her lip sync clean; his eyes drop on "boss" reads very well. Her head tilt on "aap" is a whole-head hard swap with no blink of hers (small pop). | Optional: put her tilt inside a blink of hers at 36.6, or add one in-between. |
| 18 sheepish 37.76-42.95 | fix | Opening "caught" look up at her, her blink, then the look-away: right idea. But the mid drawing (k-mid, 38.73-39.00, 8 frames) shows an open palm facing camera beside his head: at phone size it reads as a "hi" wave, in the exact pause where the laugh is built. His lip sync and her smile growing after "ho" with one blink are good. | Redraw k-mid: hand at shoulder height on its way to the head, palm toward his head (side or back of the hand to camera, fingers loosely curled), elbow lower; head and hair stay the plate's. |
| 19 hands 42.95-45.95 | fix | The payoff now happens on screen: hand enters, reaches, curls round two fingers (thumb, two gripped, ring and pinky visible), her fingers close. Hands correct at full size. But the reach is 4 drawings at about 0.2 s each (steppy, not fluid), d02 starts with hand and forearm already well into frame (pops in), and the finished grip holds only about 0.65 s at full brightness before the fade (luminance falls from 44.8). | Start the entry at 43.10 with fingertips at the frame edge; add in-betweens so the reach runs on twos (h1 to h4 plus 3 new), grip done by 44.00, her fingers close at 44.20, leaving about 0.8 s of held grip before the fade. |

## Lip sync, blinks, background (checked across all shots)

- Lip sync: every talking shot's mouth opens inside the measured words and is closed in every pause (03, 08, 11,
  15, 16, 16b, 17, 18). No listener's mouth moves on the other's line. One mouth set per shot except 03 (above).
- Blinks: 01, 04, 05, 08 (her), 12, 16b, 17, 18. Faces change inside blinks in 04, 16b, 18. Kid never blinks in
  08 (4.6 s) or 11 (2.6 s): minor.
- Background: drawings change only the moving part in 01, 02, 04, 06, 08, 09, 11, 13, 14, 15, 16b, 17, 18, 19.
  Exceptions: 12 snort (dupatta, kurta, hair) and 05 (radio, slats between plates).
- No em-dash or text issues (no on-screen text). Hands: five fingers and thumb side correct in 09, 11, 19.

## Hook, comedy, night turn, ending

- Hook: still a half yes. The sunglasses throne at 2.4 s is the stop, and the glint helps. 01 does not move for
  its first second; a blink at 0.35 fixes that cheaply.
- Comedy: lands best in 08 (finger wag) and 11 (palm snap). 05 "hold for comedy" holds 0.75 s and the off-model
  landing steals the laugh. 12's snort is funny but the bulge pops. 18's pause is the night laugh and the wave
  misread breaks it.
- Night turn: lands (cut, colour, silence). 14 now carries the "wants to go, can't" beat; 13 still reads as a still.
- Ending: the grip finally happens on screen, which is the brief's picture; it needs a smoother reach and a
  fraction more hold on the finished grip.

## Top 8 fixes, ranked

1. **18 k-mid reads as a wave** (38.73-39.00): redraw with the palm toward his head, fingers curled, elbow low.
2. **05 slide and squat off-model** (7.43-7.97): redraw s03 to s11 from the 05 plate head (size within 10%, soft
   face, small o mouth, no teeth); paste the boy only so the radio and slats stop flickering.
3. **12 snort is a whole-picture swap** (21.20-21.47): features-only snort on face-press; hair, dupatta, kurta
   stay plate pixels; make press visibly fuller first.
4. **03 two mouth styles after the chin lift** (4.87-5.80): redraw chin-slight and chin-aa at the pre-chin set's
   size; keep the plate's hair outline; replace or drop the cramped feet-up kick.
5. **19 steppy reach, short hold** (43.33-44.80): entry from the edge at 43.10, in-betweens on twos, grip done by
   44.00, about 0.8 s held before the fade.
6. **16 arrival flickers** (28.28-28.53): 4 poses over 0.5 s on twos, one face drawing carried, print from the plate.
7. **01 still first second**: blink at 0.35-0.55; fix the hair springing under the lifted hand.
8. **13 shadow lean too small**: one clear forward lean with 2 in-betweens each way and a 0.4 s hold.

Smaller, after these: 06 her eyes up at him, 11 her hand pulls back visibly, 15 one lean in-between, 17 her tilt in
a blink, 04 brow a touch higher, kid blink in 08.
