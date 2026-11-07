I finished **out/draft-9.mp4** and **out/draft-9-phone.mp4**, but the head-tilt pose doesn't use K4-tilt's own head, and I skipped the window repaint. The say-see check was only done on 7 sample frames, not every word. Nothing was committed and no ElevenLabs or ChatGPT was used.

**Final checks**
- **Length:** 888 frames, 29.600 s of picture on the 29.618 s audio.
- **Audio:** `audio-v19.wav` was not modified. The muxed audio matches it with no offset.
- **Black or flash frames:** none.
- **Room steady:** the room areas above and below Papa are exactly the same pixels in every frame from 21.77 s to the end, through every pose change.
- **Hands:** all inside the frame. In the raised-paper pose the right hand is close to the right edge, but not cut.
- **Phone version:** 8.5 MB, full 1080x1920, same audio taken straight from the wav.

**What changed**
- **Ending plates:** each pose is lined up to K4-base on Papa's legs, and only his changed area is pasted onto K4-base with a soft edge. Palm and namaste keep the base head. The raised-paper pose fills the wall where his hair would have shown above the paper.
- **Framing:** one fixed 1.3x crop centred on Papa, camera locked, shoes out of frame.
- **Shirt:** shifted toward F-v1's lighter lavender, face left alone.
- **Head tilt:** this is the base head turned about 12° (crown toward screen right), with the neck bending into the collar. I didn't use K4-tilt's own head because it is off-model (black curly hair, bigger eyes) and wouldn't cut out cleanly; every attempt left halos or smudges. Turning the base head keeps him on-model and lets the mouth and blink turn with it.
- **Timing:**

| Time | Pose |
|---|---|
| 21.77 | paper up (hard snap) |
| 22.33 | paper down, base (hard) |
| 24.83 | palm, on "ko" |
| 25.43 to 25.53 | back to base |
| 25.57 | blink, 4 frames |
| 25.97 | tilt, held to 27.30 |
| 27.30 | base |
| 27.87 | namaste, on "jaiyega" (measured at 27.89) |
| 28.97 | paper up (hard snap) to the end |

  Pose changes are 4-frame fades of Papa's area only. Going into and out of the tilt, the head turns through in-between angles instead of fading, so you never see two heads.
- **Lips and blink:** lip flap comes from the real 08 audio, and the mouth is closed in both pauses. The resting mouth is the plate's own, because the grid's "closed flat" cell would have flickered against it. Mouths 2, 3 and 4 are used for the open shapes. The round "oo" mouth is used on "so(ne)", "ko", "toh" and "fo(llow)".
- **Reaction shot:**
  - The wavy lips start at f499 and the duck pout at f509, both hard swaps, so his mouth is still before "Aur".
  - The fully closed blink is held 5 frames.
  - The wavy stroke is thinned from about 3 px to 2 px, the same as his jaw line, and the tail is painted out.
  - These edits are in a new file, `R3-b-wavy9.png`; the original reaction patches are untouched.

**Say-see:** checked on 7 frames at 24.87 to 28.10. "ko" and "toh" read as round, "share" and "aaye" read open, the pause reads closed, and namaste reads as talking. Weaker spots:
- The "oo" is a small "o" rather than a strong pucker.
- "sh" and "f" use the generic open mouth.
- The review saw a faint white rim under the lower lip on mouths 3 and 4.

**Skipped or left undone**
- **Window in R3-b:** I made six repaint attempts and each left visible leftovers (old lit windows, a cut-off plant, a smeared pane). I stopped there because the brief said to skip it if it looked pasted; `video/tools/reaction_window9.py` is kept.
- **Final review:** I didn't run a whole-film review of the final render. The last review covered stills before the final render.
- **Raised-paper pose:** the wall fill above the paper hasn't been looked at up close.
- **Reaction shot:** the second blink is unchanged.

**Cost:** about $1.17 for 15 image reviews.

The new tools are in `video/tools/`: `k4_register.py`, `k4_faces.py`, `k4_compose.py` and `reaction_wavy9.py`. Their working files are in `video/build/k4`, and the build script is `video/build_v9.py`.