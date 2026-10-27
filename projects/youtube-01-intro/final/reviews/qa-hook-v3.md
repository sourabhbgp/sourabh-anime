# QA: hook-v3.mp4, final re-render of 17:44 (YouTube intro, first 8.5 s)

## FINAL (17:44 render): PASS

0 critical, 0 major, 4 minor. Only the spoon changed in this render, and the 202/203 blocker is resolved.

- **202/203 cut:** it now reads as one action. In frame 203 the bowl sits on the pot rim at front-left, above the
  kheer and close to where the gripped bowl was, and the handle top is at her fingers. The cut on action hides the
  pose change, and nothing passes through the pot wall.
- **The fall (203 to 230, checked at full size):** the spoon tips over the rim for about 4 frames (203 to 207), then
  falls with gravity in front of the pot wall and leaves the bottom of the frame by 228. The empty open hand holds
  after that, which reads as slipping from her fingers. The mask is solid, with no halo or see-through handle; the
  bowl's drip stays attached.
- **New minor:** in frames 203 to 206 the handle is drawn in front of her index and middle fingers (the spoon tipping
  toward camera). It reads plausibly at 1x; optional fix: mask the handle behind the index fingertip for those frames.
- **Nothing else changed:** the audio is bit-identical to the previous render (max sample difference 0.0). Frames 40,
  110, 170 and 240 were spot-checked and match. 255 frames; 0 flash, 0 dropout suspects, no black or freeze frames;
  I -13.1 LUFS, true peak -1.8 dBTP.
- **Other minors, unchanged:** the pout-like lower-lip shade under his mouths, the close-up pot vs the wide pot
  (accepted), and the swell level to check in the joined film. S1-01b still has three wall frames (accepted).

---

(Previous 17:42 review kept below for the record.)

# QA: hook-v3.mp4, re-render of 17:42 (YouTube intro, first 8.5 s)

Reviewer: independent QA (reel-qa skill, 16:9 adaptation). Render `final/render/hook-v3.mp4`, frames
`render/hook3-frames/` (rewritten). This replaces the earlier v3 review. Every v2 and v3 issue was re-checked.

## 1. Verdict: FAIL (one fix away)

0 critical, 1 major, 3 minor. The single blocker is a continuity break: the spoon's position jumps at the cut from the
grip to the fall. Everything else passes.

## 2. Status of every open issue

| issue | status | evidence |
|---|---|---|
| Dissolve double exposure (v3 #1) | FIXED | hard cut 202 to 203, no ghost hand or spoon |
| Grey eyes (v3 #3) | FIXED | frames 86, 110, 120, 150 at 2x: black irises, same as v2 and S1-01b |
| Lip under his mouths (v3 #4, v2 #3) | MINOR now | Checked at 2x on 82, 86, 92, 98, 110, 120, 140, 150, and at 1x. The base lip is gone. What remains is a small pink lower-lip shade drawn into the mouth set itself: below the frown it reads as a pout, below the open mouths as the lower lip. No seam, no second mouth line, no drift during the push. |
| S1-01b costume and room (v3 #6) | FIXED (three frames accepted) | plain grey pants, no microwave, black hair; desk, lamp, pen cup, chair, headphones, tee match S1-01 |
| Spoon position across the cut (v3 #2) | OPEN, major | see below |
| Close-up pot vs wide pot | OPEN, minor (accepted) | unchanged |
| Swell level (-14 dB RMS at 8.4) | OPEN, minor | check against the tap in the joined film |
| Sound, loudness, tear, pushes, mouth at the cut-off, gunshots, spoon mask | still FIXED | I -13.1 LUFS, true peak -1.8 dBTP; no black, freeze, flash or dropout frames |

## 3. The 202/203 cut: does it read as a jump? Yes.

Frame 202: the bowl is deep in the kheer, in the middle of the pot. Frame 203 (the very first frame of the fall): the
bowl is outside the pot, below the rim, in front of the lower wall at picture-left. The handle angle matches and its
top is at her fingertip, so the hand side of the cut works. The bowl side does not. In one frame the spoon has moved
from inside the pot to outside its wall. Then the slow motion holds it there for the viewer to look at. A viewer will
not name it, but it reads as the spoon passing through the pot, or as a different spoon. A cut on action hides a
change in pose, not a change in where the object physically is.

**Fix (sprite only, no new art):** move the sprite's start so the bowl begins at or just above the rim at the pot's
front-left edge, with the handle top still at her fingertip (shorten the gap by rotating the sprite a little more
upright at the start). Then let it tip forward over the rim for 3 to 4 frames before the gravity fall, in front of the
pot as now. The first frame then reads as "it slipped out over the edge", which is continuous with a spoon that was in
the pot.

## 4. Issues

| # | timecode (frame) | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 6.76 (202 to 203) | major | continuity / spoon | The bowl jumps from inside the kheer to outside the pot wall (section 3). Frames `hook3-frames/0202.png`, `0203.png`. | Start the bowl at the rim and tip it over, as in section 3. |
| 2 | 2.66 to 5.16 | minor | mouth style | A pink lower-lip shade under every mouth state reads as a pout. Fine at 1x. | Optional: lighten it 30 to 50% in the mouth set. |
| 3 | 5.16 onward | minor | continuity | The close-up pot differs from the wide pot (accepted). | Match it in the next grid. |
| 4 | 7.7 to 8.5 | minor | sound balance | The swell peaks at about his shout's level. | Check it in the joined film; about 6 dB under the voices if the room shot holds. |

## 5. Say-see and SFX

The tables are as in the earlier v3 review: every line MATCH (speaker on screen, flap on syllables, closed in pauses,
her mouth open at the cut-off). The shout is on its cut, the gunshots are audible, the simmer is under her face, the
swell rises through the fall, and the clang is held back for the pause lift.

## 6. Good (keep)

Smooth pushes, a clean hurt face, black eyes restored, a clean hard cut with matched hand and handle angle, sound that
tells the story, a consistent room and costume in S1-01b, and the new Sourabh in the doorway.
