# Reel nine, draft 10 QA: PASS for posting

Nothing I found blocks posting. The one thing I'd still fix before posting is item 1 below; it's borderline. I changed no project files and rendered nothing. My notes and frames are in `/tmp/qa10/` (`qa-draft-10.md`, `img/`, `rev*.md`). Three image reviews cost about $0.47. I didn't do the QuickTime watch-through.

**1. Technical: both files pass.**
- Both are 888 frames: 29.600 s of picture on 29.618 s of audio.
- Loudness is -14.0 LUFS on the main file and -14.1 on the phone file. Peak is -2.0 dBTP on both, so the phone file's old peak problem is gone.
- Sync against `audio-v19.wav` is 0 ms on both.
- No black, frozen, flash, dropped or silent frames, and the framing check passes. The paper snaps land on their cuts within 1 frame.

**2. D8 must-fixes: both fixed.**
- **Ending:** no longer frozen. The longest fully still stretch is 0.73 s, the namaste hold after the last word.
- **Legs:** they stay in the same position across the cuts at 21.77, 22.33 and 28.97.

**3. Ending, 21.77 to the end (the checks the build skipped)**
- **Lip sync, word by word:** right in both new lines. In the ending, his mouth opens on "Ghar" at 23.03 with no delay. It closes between "saab" and "ko", between "share" and "kijiye", at 25.50, and in the "toh…" pause (26.83–27.27). It opens again on "follow". In "Aapka shubh naam", the mouth flaps on the words and closes after "naam". The son's mouth stays still under "Aur" (17.03–17.50).
- **Room:** checked frame by frame, it doesn't move. The only pixel changes outside his mouth and eyes are the palm, tilt and namaste moments. Both paper-up shots are still and match each other.
- **Clean:** the blink (both lids even), head size, the mouths (no ghost lips, no white rim), finger counts in the palm and namaste, and the wall above the paper.
- **Pose timing:** natural on the words. He clearly reads as talking to the audience.
- **K6 face:** he doesn't look like another man. He reads as a slightly different drawing of Papa. Two reviews scored "same man" 4 and 3 out of 5: the face is rounder, the eyes bigger and the glasses sit high, not low on the nose. Costume and moustache carry him.

**4. Continuity:** a viewer might notice the face and glasses. The chair and throw pattern and the steel tumbler becoming a teacup are only for attentive viewers. Shirt and hair match, and his shoes are hidden.

**5. Reaction shot: passes.** It's the same as in the draft 9 check and the art you approved (R3-b).

**Nice-to-have, in priority order**
1. **25.97–27.40, tilt:** a small wedge of smeared wall colour opens between the right of his jaw and the collar. One review said a phone viewer wouldn't notice; another said they probably would in motion. Fix: paint neck skin and collar up under the jaw before rotating, or turn about the chin instead of the head centre, or tilt about 6° instead of 10°.
2. **27.90, namaste:** his shirt folds and collar shift with the swap. This was already the case in draft 9. Fix: keep the base torso and swap only the arms.
3. **Hair edge:** a grey rim on the curls, visible only when zoomed. Fix: tighten the cut-out edge by 1–2 px and warm the edge colour to brown.
4. **Lip shapes:** no lip closure on the "bh" in "bhar" and "bhaisaab". The small "o" mouth at 27.40 reads like a dot.