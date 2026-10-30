# Taste review: hook-test-v4.1.mp4 (13.97 s, 30 fps)

Map (f = frame): strikes f15/39/63/84 · push-back f111 · ceiling f149 · hands f179 · head f194 · rush f256 · black f276 · rewind f312 · card f366. "Beta..." 7.20 s, hit 8.50 s.

## 1. Stop at 0:01?
Barely. f0-14 is a static frame at luma 18/255 with -47 dBFS room tone, which looks like loading on a phone. The first strike shows an empty room, so there is no ghost for 1.3 s. **Fix:** strike 1 and its crack on f2, with her already standing far away. Cut the empty strike.

## 2. Transitions

**Your note (dark between strikes) fails.** Each strike decays her lit plate to luma 11 (f23-29). Then f30/54/78/103 cut to a separate, *brighter*, empty dark plate (luma 18). The room gets lighter and she is gone, which reads as "light back, room empty". The lit hold is a flat 4-frame plateau at luma 58 (8 frames on the close one), so it reads as a lamp, not lightning. Every strike uses the same envelope at a metronome rate (0.8/0.8/0.7 s).
**Do this:**
- Dark frame = **that position's lit plate**, graded to luma 12-14 (about 8% exposure, cool tint). Her saree sits only +3 to +5 luma above the wall: a shape you find only because you know where she was. No face detail. At the close position, one faint eye catch-light survives.
- Decay straight to the floor and hold it. No undershoot, no pop.
- Flicker (% of full): `100, 20, 85, 10, 60, 45, 30, 20, 14, floor`, about 8 frames lit. Far = 2 pulses, mid = 3, close = 1 blinding pulse plus 2 aftershocks (10 frames).
- Gaps 0.75, 0.55, then a **longer** 0.9 s of dark before the close strike.
- She moves only in the dark. That is right now, so keep it. Run one slow 100 to 104% push across the whole section so the dark is never frozen.

**Flash to push-back:** 0.27 s of static dark, then the empty room shrinks. **Fix:** shrink straight off the close strike's afterglow, her silhouette still faint.

**Push-back (1.25 s):** dead air. Thunder tail fading, and the post UI only appears at about f140. **Fix:** 0.6 s eased, with the UI visible from the first frame.

**Post to ceiling (f149):** a hard photo swap to an unmotivated spotlight oval (luma 20 to 34) that breaks the lightning language. **Fix:** inside the post, one strike shows the empty floor, then dark, then a second strike shows her on the ceiling. Grade the ceiling to the room.

**Ceiling (1.0 s), hands, head+hands (2.07 s):** zero pixel change in all three: still frames under sound. The pose cuts jump arm size and position, so they read as edits. **Fix:** a 3-6% push toward the lens on each pose. Hide each pose change under a 1-2 frame black or flicker with a dry creak tick. Head beat 1.4 s, whisper starting 0.25 s after the cut (it starts 0.73 s after now).

**Silence to rush:** 0.5 s of silence on a frozen frame looks like buffering. **Fix:** 0.7 s with the push still creeping.

**Rush:** this is a cut, not a rush. f256 opens at about 90% scale, creeps 5 frames, then freezes for 14. **Fix:** 4-5 frames of accelerating zoom from the post head's exact position. The hit lands on the **last** frame (it is on the first now), with 1-2 frames of shake, then a 6-frame hold.

**Rush to black:** cut the hit's tail dead at black (it rings to 9.4 s now).

**Black to rewind:** the first image holds 13 frames (f315-327), so it reads as a slideshow before it speeds up. **Fix:** start the whir 3 frames early, 3-4 frames per image, accelerating to 1.

**Rewind to card:** ending on the bright empty room works. The card sits 1.75 s frozen and silent. **Fix:** 1.0 s, with daytime room tone fading in.

## 3. Pacing (now / ideal, s)
Lightning 3.5/2.6 · push-back 1.5/0.6 · ceiling 1.0/0.9 · hands 0.5/0.5 · head 2.1/1.4 · silence 0.5/0.7 · rush hold 0.65/0.35 · black 1.2/1.0 · rewind 1.8/1.0 · card 1.75/1.0. About 10 s total. The 3.5-6.5 s stretch drags.

## 4. Sound and picture
- Crack-to-flash sync is good (within 1 frame).
- The laughs are 0.2 s apart at equal level (peaks -2 dBFS). In the waveform they do not go away; they look like one cackle almost as loud as the hit. **Fix:** 0.4 s apart, each one -6 dB, more reverb and a lower lowpass each time.
- 4.0-6.0 s sits near silent (-47 dBFS). Add one low rising pressure cue or creak to carry the dread into the whisper.
- Keep the whisper and the silence (the room-tone drop to -55 is good).

## 5. Scariest / weakest
- **Scariest:** f194, the upside-down head with hands breaking out over the likes and caption. It is the one image aimed at *you*.
- **Weakest:** 3.5-6.5 s. An empty room shrinks into a post, then a frozen spotlit ceiling. It loses its nerve right after its best build.

## 6. Score: 5.5/10
Strong images, but it plays as separate effects, not one nightmare.
1. Rebuild the dark frames as above, and open with her in strike 1 on f2.
2. Remove every frozen frame (slow pushes, flicker cuts), and cut the head beat to 1.4 s.
3. Carry the lightning into the post instead of the spotlight, and cut the push-back to 0.6 s.
4. Make the rush a real 4-5 frame zoom with the hit on its last frame.
5. Make the laughs recede, add a low cue at 4-6 s, and cut the rewind and the card to 1.0 s each.
