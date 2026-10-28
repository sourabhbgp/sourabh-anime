# Taste review: hook-test-v11.0.mp4 (horror director, 2026-10-28)

Sourabh: "I do not get the horror feeling here." He is right. Notes: door opens too much (small gap only), ring
longer, a different ringtone, slow horror music (bed being added).

Evidence: 10 fps sheets of all 12 s, full-size frames at 0.2, 1.2, 2.0, 2.55, 3.3, 3.85, 5.0, 6.9, 7.5, 8.6, 9.5 s,
art contact sheet `media/art/hook11/contact.png`, mix RMS per 0.1 s (below).

## 1. Why it is not scary

**a. The sound curve runs backwards.** Horror is a slow rise, a drop to silence, one hit. v11 starts at its loudest
and decays:

| t | RMS dBFS | what |
|---|---|---|
| 0.0 to 2.0 | -24 to -21 | wind, rain, creak all at full from frame 0 |
| 2.5 / 3.9 | -24 / -20 | thunder 1 / 2: only 3 to 4 dB above the opening bed |
| 4.2 to 7.0 | -30 slides to -49 | everything fades out |
| 7.0 to 8.4 | -50 | silence |
| 8.5 to 9.5 | -9 to -12 | ring (1.1 s total, 0.3 s of it at night) |

The thunders don't stand out from the bed, so they don't hit. The silence isn't "loaded" because nothing built
toward it: it fades in as the end of a storm, so it plays like calm, not a held breath. In the reference short a drone
rises for 12 s (-47 to -13) and then drops to silence in under a second. That sudden drop is the scare setup, and v11
doesn't have it.

**b. Everything is shown, clearly and evenly lit.** Every night frame sits at luma 24 to 30 in one even mid-blue: the
posters, plant, bookshelf, desk and chair all read. It looks like a calm lo-fi anime bedroom. There is no black area
where something could be standing. The only real black is the corridor, and by 1.0 s the door has opened half way and
shows all of it. A door swinging wide on its own reads as wind. A door that opens a hand's width and stops reads as
a person.

**c. The threat is used up at 4.2 s and then dropped.** The shadow is the best image, but it's on screen for 0.4 s
and it's too clear (a readable long-haired figure). We never go back to the doorway after that, so the viewer never
asks "where is it now?" The reference's strongest beat is when the door opens and the space is empty. v11 has no
absence beat.

**d. The POV changes sides.** At 0 to 1.6 s we sit by his bed looking at the door (good: we are the one in danger,
with the bed corner in the foreground). From 1.6 s (N4) we are in the doorway looking at him, and from 4.6 s we are
the thing creeping toward him. The viewer stops being prey and becomes the threat, and nobody is afraid of
themselves. The creep also reads as a 2D zoom (QA #5), not a presence moving.

**e. The cutting is busy where it should be still, and still where it should be busy.** There are 5 cuts in the
first 2.5 s (every 0.5 to 0.9 s). That is action-film rhythm and it tells the viewer things are happening, so nothing
is "about to" happen. Then 4.6 to 8.5 s is one slow zoom into a peaceful, nicely lit, cute sleeping face. Peaceful
plus pretty means no dread.

**f. The ring is a friendly sound and over too soon.** `ring_marimba` is the cheerful smartphone marimba everyone
hears ten times a day. At night it rings for 0.3 s and then we're in a sunny morning. A startle needs 0.5 to 1 s to
land, and dread needs the ring to go on while nobody answers. The phone's clean white glow also looks cosy: a soft
pillow light, not a cold light in a dark room.

## 2. Changes, ranked (all within the rules: drawn panels, hard cuts, camera, grade, real sound)

### 1. Flip the sound curve: build, drop, hit
- **0.0:** start almost silent. Room tone -52, rain on glass, far, -42. No wind at frame 0.
- **Horror bed (the one being added):** low bowed strings or a sustained low drone, no melody and no pulse. Start at
  -40 dBFS at 0.0 and rise steadily (linear in dB) to -20 by 7.3 s, adding a higher sustained layer from 4.5 s
  (-34 to -24). Free CC BY candidates: Kevin MacLeod "Long Note Four" or "Gathering Darkness" (audition, pick one
  never used before); or Lyria with this prompt: "instrumental, slow dark ambient horror drone, low cello and double
  bass sustained notes, slowly rising tension, no drums, no melody, 60 bpm feel". Duck 6 dB under each thunder for
  0.5 s.
- **7.3 s: hard cut of every layer to silence** (bed, wind and rain all off in 2 frames, no fade). Leave room tone
  only, at -56. The cut sits on a picture cut (see #5). Silence: 1.4 s.
- **Thunder:** each crack has to stand 12 dB or more above the bed under it. Before each flash, bring the bed down
  to -42 for 0.3 s (keep the existing dip). Crack peak about -12 RMS, roll -26 within 0.6 s.
- **Wind:** one gust only, at 2.2 s, -26 peak. Not a constant bed.

### 2. Door: a crack, never wide; the shadow through the gap; then the absence
Redraw the door states (one ChatGPT grid, same camera as N1, bed corner foreground):
- **D0:** door closed, a hair-thin black line on the latch side. Hold 0.0 to 1.4 with a slow push 1.00 to 1.04.
- **D1:** door open about a hand's width (10 to 12 cm), a vertical black slit, nothing visible inside. Hard cut at
  1.4. One slow recorded creak, 0.7 s, -28. It stops dead: no fade, and the door doesn't move again.
- **D2 (lightning, in place of N3):** the same hand's-width gap, lightning from the corridor window throwing a narrow
  bar of cold light through the gap across the floor tiles toward the bed. Across the bar, the shadow of a standing
  figure: only the lower body and the hem of a sari, with no head or hair showing. Everything else in the room stays
  dark. This replaces the wall shadow. It is less shown and closer, and it's on our side of the door. 2 pulses:
  on 2 frames, off 2 frames, on 4 frames, decay over 6 frames. Thunder 2 on frame 1.
- **D3 (the absence):** the same frame, a smaller distant flash: the bar of light on the floor, empty. Distant thunder
  only (-30, no crack), 0.4 s after the flash. The viewer's question: where did it go?
- This keeps the door at one state (D1) for every shot, so there's no continuity problem from going back to it.

### 3. The ring: longer, a different tone, and he does not wake
- **Tone:** drop the marimba. Use a recorded classic telephone bell ring ("trrring trrring", two bursts per cycle
  of about 2 s, metal bell, a little harsh). It sounds old, like a grandmother's phone, and nobody hears it as a
  notification. Free CC0/CC BY recording, never synthesized. Layer under it the phone's vibration buzz on the pillow,
  recorded or Foley (a phone on a cushion), -18, lows below 120 Hz cut.
- **Lead-in:** 0.25 s before the light, the buzz alone (-30) in the silence, one short pulse. Then the screen lights
  and the bell starts on that frame (attack under 10 ms, -8 RMS, true peak -1).
- **Length:** 2.2 s of ringing at night (about 1.25 cycles), against the 0.3 s in v11. The cut to morning lands in
  the middle of the third burst.
- **Picture during the ring:** S2 (phone lit, he sleeps) held 1.2 s with a push of 1.00 to 1.06 toward the phone,
  then a hard cut to a new drawing **S2b**: the same framing, his eyes snapped wide open, not moving, face lit cold
  from the phone (he heard it and is afraid to move). Hold 0.8 s, then cut to morning mid-ring. The ring then runs on
  0.6 s in the morning and stops mid-burst (missed call).
- **Phone light:** the phone is the only light. Room around it at luma 6 to 10. The screen is cold blue-white, not
  pure white, with a drawn call screen (our own UI, no name readable, no photo). Light spills on his cheek, ear and
  pillow (QA #11).

### 4. Grade: real darkness, one light source per shot
- Black floor at luma 6 to 8 (v11: about 13). Mids at 18 to 22. Only the true sources stay readable: the window's
  moonlight patch on the floor, the door slit (pure black), the lightning, the phone.
- Saturation 0.6, hue toward teal-grey (not royal blue). Vignette 35 to 40% (corners down by 0.6 stop). Grain 4.0.
- Crush the décor: posters, plant and bookshelf go nearly black. They make it look like a cosy room.
- Flashes: brighter and harder. Peak 1.6x on the drawn panel, cold white-blue, with the flash frame graded with
  hard shadows. Pulse pattern as in #2. After a flash, the dark comes back slightly darker for 0.5 s (the eye
  adjusting).
- Frame 0 (feed preview, QA #1) can sit at luma about 20 because the cover carries the post.

### 5. Keep the viewer on the victim's side; redraw the closest frame
- Never use the doorway POV (N4 from the door, the creep toward him). Every night shot is from the bed side or at
  pillow level. The danger comes toward us and him, not from us.
- **New S1 (replaces the creep and S1):** low, at pillow level. His sleeping face in the left foreground, half in
  black (lit only by the window from one side). The phone, dark, on the pillow at right. In the deep background
  over his shoulder, small and dark, the door with its hand's-width black slit. No figure in it. The viewer will
  stare at the slit. One drawing plus S2 and S2b at the same framing.
- Cut to it at 7.3 s, on the music's hard stop. Hold it in silence with a creeping push of 1.00 to 1.04 toward the
  slit, not toward his face.

### 6. Re-time: long holds early, the creep replaced by stillness
Proposed clock (about 13.0 s; the ring asked for more time):

| t | picture | sound |
|---|---|---|
| 0.0 | D0 door shut, slow push | near silence, rain far, bed starts -40 |
| 1.4 | D1 hand's-width gap | one creak 0.7 s, stops dead |
| 2.6 | N4c-style wide of the room from the bed side (redraw as needed), curtain 2 drawn states cut at 2.6 / 3.0 | the one gust |
| 3.6 | flash 1 on the wide: him asleep, room empty | thunder 1 |
| 4.2 | D1 dark, hold | bed rising, dip before the flash |
| 5.0 | D2 flash: shadow in the light bar | thunder 2, the loudest before the ring |
| 5.5 | D1 dark, hold 1.0 | bed climbing |
| 6.5 | D3 small flash: bar empty | distant roll only |
| 7.3 | new S1 pillow level, slit behind him | **hard cut to silence** |
| 8.7 | buzz pulse | buzz -30 |
| 8.95 | S2 phone lights | bell ring, -8 |
| 10.15 | S2b eyes open | ring on |
| 10.95 | morning (M1 mid-jerk, then M2 at 11.6) | ring runs 0.6 s, stops; morning bed, cooker 12.2 |
| 13.0 | end | |

The first 2.6 s have two shots, not five. Holds of 0.8 to 1.4 s on the gap are where the dread is.

### 7. Morning: let the relief be visible (QA #6)
Use the drawn M1 (mid-jerk) at the cut, M2 (upright, breathing) at the ring stop, and M3 (hand to head) if time
allows. Brighten S3/M walls by 10 luma and warm them. The morning must feel bright so the night behind it looks
darker.

### 8. Optional, Sourabh's call: one sound of her in the silence
At 8.1 s, inside the silence, one faint recorded clink of glass bangles (two touching), -44, slightly left, dry. She
isn't shown, but a grandmother's bangles in his dark room tell the viewer what is in there, and it makes the
silence frightening. Risk: it may give away the reveal. If he wants the hook "pure", skip it.

## Do not break
- The ring out of near silence as the hook's one hit, landing on the light-up frame.
- The bed corner in the foreground of the door shots: that is the hiding POV from the reference.
- Room geography and the registration that keeps the room still across door cuts.
- No synthesized whoosh, creak or slam; no Nani on screen; no video models.
