# S7 review 1 (fresh eyes), render `render/s7-v1.mp4` (48.00 s) and the join `out/p2-s1-s7.mp4` (S7 from 110.43 s)

Reviewer: fresh-eyes agent, 2026-10-06. Method: 2 fps contact sheets, every cut detected (all 19 cuts land exactly on the
storyboard times), full-size frames at every shot and dissolve, face crops at 10 fps for lip flap, frame-difference scan
for wobble, per-0.5 s RMS/peak of the render and of the stems (voice, foley, music), EBU loudness, click scan across the
S5 to S7 join and the quiet section. Deliberate choices (no subtitles, no stickers, stills with flap and pushes, no tears,
no hug, music out before "Happy birthday", 48 s length) are judged as executed, not questioned.

## Score: 7 / 10 as the emotional peak

The pictures and the story beats are right, and the card section is the best work in either part. Two things stop it
from making people cry on a phone: about 15 s of near-dead air from 29.4 to 44.5 (the piano "return" is inaudible), and
the payoff palm is a wide two-shot where both faces are tiny. Fix those two and this is an 8.5.

## The 3 strongest moments

1. **32.80 to 38.90, the card front in her hands, then the thumb.** The S5 card face is composited exactly (sun, heart,
   pink saree, "HAPPY BIRTHDAY / MUMMY", the bow over the gift paper), it sits naturally in her warm hands with the
   bangles, and at 37.7 her thumb settles over the drawn boy's face. The part 1 lock-screen echo is unexplained and
   lands. Inside the safe box, nothing obscured.
2. **38.90 to 41.80, the inside.** "MUMY / I LUV YOU. / SOURABH 2-B" is big, clean and readable from the cut, the ribbon
   lies loose and the floral gift paper hangs off the card (the no-glue trick visibly undone by opening it): a real,
   specific detail. This is the line that should make a mother in the audience swallow.
3. **28.05 to 31.30, "Happy birthday... Mummy" over her face, then the dissolve to `ots-hb`.** The put-on smile goes,
   lips press, brows lift; the music is gone under his breath at 27.1, so the line lands bare. Exactly the plan.

Also good: the cold open callback (S1's frozen fist, now knocking; two knocks clearly audible at 2.16 and 2.44, about
10 dB over the bed); her "koi baat nahi" faces (shots 8 and 10) read tender and tired, a little sleepy, never hurt; the
plate on the chest of drawers is planted in every doorway shot; the clock reads 11:55 at phone size (hour hand clearly
short of the 12).

## Issues, ranked by severity

### 1. HIGH (audio): 15 s of near-silence, 29.4 to 44.5; the piano return is inaudible
Measured in the render (and identical in the join): after "Mummy." ends at 29.36 the RMS is -55 to -64 dB, with stretches
of digital zero (33.5 to 36.0, 30.5, 32.5, 36.5, 37.5), until 43.0 (-47 dB) and 44.5 (-43 dB). The paper at 31.45 peaks
about -36 dB, the bangle -33, the ribbon -43, the card open -41: all whispers on a phone speaker. The piano that should
"come back, almost too quiet to hear" at 38.90 is at -84 dB in the music stem at 39.15 and about -58 to -64 in the mix:
it does not exist for the viewer. The plan wanted ONE true silence of 1.5 s (34.0 to 35.5); the viewer gets 15 s that
sound like the audio dropped out, right where she must be carried emotionally. On Instagram, dead air of this length
reads as a glitch or as "nothing is happening", and people swipe.
**Fix (audio only, voice untouched):** keep music out 27.4 to 34.0 and the true silence 34.0 to 35.5 as planned, but:
(a) bring the piano back at 38.90 to about -32 to -30 dB RMS (around 20 dB louder than now; still under the dialogue
bed level), rising to about -26 at 44.6 and the palm rise to about -20 (today the palm peaks at -30, only equal to the
bed under the talk, so it is not a rise the ear notices); (b) lift the handover and card foley 31.45, 32.10, 38.95,
39.15 by 8 to 10 dB so each is clearly heard (they are the only sounds in that stretch and they ARE the story); (c) give
the hall clock a level that is actually heard in 29.4 to 34.0 and 35.5 to 38.9 (about -45 dB RMS, not -57), so the
silence at 34.0 reads as chosen. Optionally start a single low piano note (or strings swell) under the recognition
tail at 35.5 instead of 38.9.

### 2. HIGH (picture): the palm, 44.60 to 48.00, is too wide to land the peak
Both characters are about 35 percent of the frame height; her face is about 90 px wide on the 1080 frame, his is in
profile and half hidden by her hand. On a phone, "her small real smile reaches her eyes" and his shy smile cannot be
read; the payoff of the whole two-part story is a small figure picture of a hallway. The push only goes to 1.05.
**Fix (picture only):** draw a closer two-shot (waist up, each about 50 percent of the frame height, the rule's maximum,
her lamp-lit room still visible behind), or at least re-frame the existing panel with the push origin between their
faces from 1.00 to 1.10 (the cap), starting already a little tighter. The two poses and the 0.4 s dissolve can stay.

### 3. MEDIUM (picture, continuity): the ribbon is tied again at the palm
At 38.90 the ribbon slid off and hangs loose, and the gift paper falls open. At 44.60 the card against her chest has the
ribbon crossed round it with a tied bow (plus a long tail). The card is the hero object, and the attentive viewer just
watched it come untied.
**Fix (picture only, masked edit of `p2s7-palm` and `palm2`):** card closed, plain red-gold back out, the ribbon loose
(draped over her fingers or hanging), no bow; or the card held open against her chest with the inside page toward her.

### 4. MEDIUM (picture): his close beats read "scared", not "ashamed", and his face is small
`p2s7-him` (10.70 to 13.00, 17.40 to 18.60, 25.95 to 28.05) is a head-to-feet figure in the hall: his face is about
70 px wide at phone size. Up close the drawing has wide round eyes, brows up and a lip-bitten grimace: it reads as a
frightened kid. Shot 9 ("more wrecked by her kindness than by any scolding") is the one reaction shot he has, and it
cannot be read at this size.
**Fix (picture only):** either a medium reverse (head to waist, about 45 percent of the height) for shot 9 and shot 12,
or push shot 9 from 1.00 to 1.10 with the origin on his face. If the face is redrawn: eyes lowered with heavier lids,
lips pressed, brows a little up and together (ashamed), not wide eyes.

### 5. MEDIUM (picture): the second reading shot reopens on the "recognition" face, 41.80 to 42.70
After the inside insert, shot 19 cuts back to `ots-recog` (eyes widened, lips parted), the exact image of 34.0. It reads
as a repeat or a reset of the recognition, 8 s later, and costs the build. The storyboard calls it a known compromise.
**Fix (picture only):** open shot 19 on `ots-read` (lids low, chin tight) and hold it, or swap the order: `ots-hb`
(lips pressed, eyes shining) to `ots-read` by the 0.5 s dissolve. No new art needed.

### 6. LOW-MEDIUM (audio): his lines sit louder than hers
Voice stem RMS per second: "Abhi... nahi" and "Mummy, woh" about -22 to -25 dB; her "Arre, koi baat nahi, beta...
busy the na tum. Sab theek hai" about -25 to -32 dB. Her kindness is the emotional engine of the scene and his nervous
half-whisper is the loudest thing in it.
**Fix (audio, gain only, no re-cut):** about -3 dB on beats 02 and 03, or +2 dB on beat 04. Check in the S1 to S7 join.

### 7. LOW (picture): palm pose 1 already smiles
At 44.6 to 46.3 his mouth already has the small smile (and her palm partly covers his jaw and mouth). The change to pose 2
(his shy smile) is then hardly visible. **Fix:** in pose 1 keep his lips pressed, eyes low; let the smile arrive only in
`palm2`, and move her hand up a little so it is on the cheek, not the jaw.

### 8. LOW (picture): two bows on one card
The handover insert (31.30 to 32.80) shows the card's back with the ribbon crossed and a bow; the front inserts (32.80 to
38.90) show a ribbon band with a second bow on the front. It matches S5, so most viewers will not catch it; if any edit
is redone, keep the bow on the front only and the back as a plain band.

### 9. LOW: the opening clock is a living room, not the hall
The reused P1 clock has a sofa and AC; the storyboard says dark hall. It works as a time card and links to part 1's last
shot; leave it unless the panel is redone.

## Checked and fine
- Cuts: exactly on the storyboard (1.2, 2.1, 2.97, 4.57, 7.53, 10.7, 13.0, 17.4, 18.6, 21.5, 25.97, 28.07, 31.3, 32.8,
  34.0, 37.4, 38.9, 41.8, 44.6). No hold over 4.5 s without a change.
- Background stability: frame-difference scan shows only smooth push curves and the planned dissolves; no part warps,
  nothing in a room jumps. One frame at 37.90 is slightly higher than its neighbours (the thumb dissolve start), not
  visible at speed.
- Lip flap: `door` and `him` open on the measured words ("Mummy," at 11.4 opens on the word; her lines flap inside
  their windows); mouths stay closed while the other speaks. Her flap amplitude is small but matches the soft delivery.
- Safe zones: faces, card front, card inside text all inside x 60 to 940, y 230 to 1500; nothing important under the
  right-side UI band.
- Continuity: his look (navy tee, striped track pants, slides, headphones on the neck, ears bare); her lavender nightie,
  braid, mint dupatta with maroon border, bangles, bindi; the plate on the chest of drawers; her phone face down. No tears
  anywhere. No text other than the card. No em-dashes, no Devanagari.
- S5 to S7 join (110.43): hard cut from the card close-up to the clock; the bed carries through, levels -24/-23 dB either
  side, no click or step. No clicks at any S7 cut. Integrated speech level matches S1 to S5.

## Does the emotional peak land?
Story and picture: yes, up to the inside page. The recognition, the thumb on the drawn boy and the misspelled inside are
strong and correctly paced. It does not yet land as a CRY at the palm, for two reasons that are both fixable without
touching the voice or the script: the audience is left in near-total silence for 15 s with nothing lifting them (issue 1),
and the release shot is too small to read on a phone (issue 2). Fix 1 to 3 first; 4 and 5 add the last point.
