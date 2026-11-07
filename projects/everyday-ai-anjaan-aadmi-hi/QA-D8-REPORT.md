**Verdict: FAIL.** One problem is new in this draft and blocks: the ending hold looks frozen. The other blocker, Papa's legs, was already in draft 6. Sound is clean. Nothing was changed or rendered. My notes and frames are in `/tmp/qa8/` (`qa-draft-8.md`, `img/`), and the image reviews cost about $1.95.

**Technical:** 1080x1920, 30 fps. The picture is 29.600 s and the audio 29.618 s. Loudness is -14.0 LUFS and the peak is -2.0 dBTP. There are no black frames, flash frames, dropped frames or dead silences, and the framing check passes. Every line has the speaker on screen except the ones that are off screen on purpose ("Kaun hai?" behind the paper, "bhaisaab!", "Aur..."). The four paper sounds land within 2 frames of the picture. The QuickTime watch-through in the skill was not done; instead I compared every frame with the one before it.

**Must-fix**
1. **22.50–28.97, ending hold reads frozen (blocks).** For 6.5 s only a mouth about 88 px wide moves. That breaks the skill's own rules (something new to look at every 2 to 3.5 s; no shot carries more than about 4 s of lines). The ffmpeg freeze check flags it too.
   - It feels stuck at the breath (25.55–25.97, nothing moves).
   - It gets worse in the pause (26.83–27.37).
   - The last 0.73 s (28.23–28.97) looks like the video is buffering.
   - Fix: three drawn frames, listed at the end.
2. **21.77 / 22.33 / 28.97, Papa's legs pop (continuity break, blocks under the skill).** His legs are uncrossed in shot 15, crossed in shot 16, then uncrossed in shot 17. The draft 6 QA accepted this because the moving paper hid it. Over the longer hold it is easier to catch. Fix: uncross the legs in K-v3, as part of the planned Papa redraw.

**Nice-to-have**
3. **16.73–17.30, son's mouth moves under "Aur...".** His mouth changes while Papa's "Aur..." plays (17.05–17.67), so it can look like the son is speaking. Fix: start the wavy lips at f499 and the duck pout at f509, so his mouth is still by 17.03.
4. **The reaction shot's window doesn't match.** It shows lit buildings, where shots 11 and 12 show trees and the moon. It is also a little warmer in colour. Fix: repaint only the window and match the colour.
5. **16.33, the blink barely reads.** His eyes are already half closed. The half-blink frames are invisible at phone size and the full blink is marginal. Fix: hold the fully closed frame for 4 to 5 frames.
6. **Wavy lips (16.73 on):** they read on a phone and the line is crisp. A faint thin tail still sits to the left of the stroke, and the stroke is heavier than his nose and jaw lines. The 2-frame fades show two mouths at once on pause. Fix: paint out the tail and swap the mouths with hard cuts.
7. **16.02:** the paper-lowering sound plays over the son, but Papa's paper was already down in shots 6 and 12.

**Reaction shot:** It is cute and funny. The duck pout with the second blink is the best moment. Nothing looks angry; the base face reads as unimpressed side-eye, which suits the deadpan. Does the viewer know he is looking at Mummy? Mostly yes: his face turns slightly to screen right and his eyes look right, where she stood, straight after her line. The weak point is that he now stands roughly where she stood. I would not crop tighter, because Sourabh already rejected the passport-photo look.

**Ending hold, special question**
- **Frozen?** Yes, from about 25.5 s on.
- **Talking to the audience?** Yes. He is front-on and centred, looking at the lens over his glasses. His fixed half-smile is the weak part; it reads a bit like a passport photo.
- **Where drawn frames help most:**
  1. A blink in the breath, f767–771 (25.57–25.70), after "share kijiye." K-v3 has no closed-eye drawing yet.
  2. A brow raise or small head tilt on "Aaye hain toh..." from f781 (26.03), held through the pause f805–820.
  3. A smirk or wink after "jaiyega," f851–856 (28.37–28.53), before the snap.
  - Optional: a point at the viewer on "ko share kijiye" (about 24.84–25.50).

**Papa in shots 15 to 17 vs earlier:**
- **Close:** the glasses and the look over them, the moustache, the room and the lamp.
- **Off-model:** his eyes are bigger and rounder, his face younger and smoother, and his hair brown instead of salt-and-pepper.
- **Props:** the chair is now a rust wingback with a striped throw, not the brown chair with the rug-print throw. The chai cup moved from the armrest to the side table. His shirt is more violet, and the paper in shots 15 and 17 is a blank grey sheet.
- **Most noticeable:** his eyes and the chair.