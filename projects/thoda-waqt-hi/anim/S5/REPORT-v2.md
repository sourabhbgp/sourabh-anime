# Scene 5 v2: lip sync, laughs, motion design (worker s5v2, 2026-11-17)

`S5-v2.mp4` (24 fps) and `S5-v2-30fps.mp4`, 1080x1920 H.264 + AAC 48 kHz stereo, file = scene t -0.35 to 12.35 on the
approved audio `audio/S5/S5-FINAL-music.wav` (unchanged). `S4S5-join-v2.mp4` = Scene 4 v4 frames 62 to 173 + S5-v2,
audio `audio/S5/S4S5-join.mp3` (laid as v1's join). Builder `build_s5_v2.py` (v1's cut, camera and joins unchanged),
faces and hands `faces2/` (`crops.py`, `make_jobs.py`, `fit.py`, `composite.py`), QA `qa_s5_v2.py`, charts
`work/charts-v2.json`, brief `../../ANIM-BRIEF-S5-V2.md`.

## What changed from v1

**1. Lip sync, drawn per face (25 Codex in-place edits of tight upscaled crops, 1:1, quota 44% before and after).**
Every edit fits its crop at scale 1.000, shift 0 to 0.5 px (`faces2/fits.json`). Each face is pasted through ONE fixed
feathered mask (the same outline for every state); colour matched on a ring around the region, plus a soft shading
match on plain skin (lines stay the edit's). v1's squeezed-plate mouths are not used.

| Face | States (plate = the approved drawing) | Timing |
|---|---|---|
| him, S5-02 | closed, slight, aa (plate), o/u, ee, smile-closed | per syllable from the voice stem, hand-checked: Aur o 2.29, su o 2.58, na aa 2.71, closed 3.00 to 3.25, te ee 3.25, ra aa, kya aa, chal aa, raha aa, hai aa > ee 4.00, closed 4.17, smile 4.54 |
| A, S5-02 (murmur) | closed smile (plate), slight, mid | `scripts/lipflap.py` on his murmur 4.96 to the cut, on twos |
| him, S5-04 | wide laugh (plate), half, closed smile (eyes shut in all) | his two "ha" 10.02 / 10.18 (wide, half, wide, half), smile 10.40; laughs along (half) under B's big run 11.21 to 11.66, then smile |
| A, S5-04 | wide (plate), half, closed smile | end of "la de" into his laugh: 6 pulses 9.92 to 10.62, smile 10.74 |
| B, S5-04 (profile) | wide (plate), half, smile (eye open); wide-sq, half-sq (eye squeezed, cheek up) | pulses on every burst 9.87 / 10.07 / 10.31 / 10.57, smile in the lull 10.92, then eye squeezes once (11.17) for the big run 11.23 / 11.53 / 11.79 / 12.07 |

B is a profile: the first masks cut through the jaw (a doubled jaw edge) and the shading match smeared the old mouth
into the closed smile; fixed with a hand-drawn lower-face mask (chin, jaw edge, the background in front, his eye) and a
per-channel shading match. Whole-face states, no warps; one mouth source per shot.

**2. The uncle.** 3 wiping states (plate, towel up to the rim, towel down to the base) loop slowly (8 frames each:
w1 w2 w1 w3) on S5-01, S5-02 and S5-04. Both glass sounds KEPT, each with a matching hand move: lower (6 frames) then
the tumbler stands on the counter at the contact (1.45 on S5-01, 11.15 on S5-04), his hand on it, held to the shot's
end (the glass stays on the counter).

**3. Motion design.** Drips bolder (bigger swelling bead, thicker brighter streak, a small crown splash); the sun breaks
through over the first 3 s on the sunlit patches only (one scene clock, every cut continues the same light), with one
soft cloud shadow passing over them around 8.6; clouds drift in the sky; steam rises a bit higher and curls more.
Kept: leaf light, wet shimmer, ripples, birds, blossoms. Still no wind on hair or cloth, nothing on faces.

**4. Scene 4's title in the join.** The dissolve's Scene 4 frames are re-rendered by `anim/S4/build_s4_v4.py` with ONLY
the title exit moved to 6.92 to 7.22 (S4 clock, cosine, blur 0 > 6 as v4's): the title is gone at S5 t -0.13 (24 fps)
/ -0.08 (30 fps), before the dissolve's midpoint (0). Scene 4's own file is untouched (its title is still full at its
last frame, 6.90). In the reel join the exit is now 0.30 s (v4's was 0.55 s): a little quicker, still eased.

## QA (reel-qa)

**Verdict: PASS.** 0 critical, 0 major, 3 minor (below). Sheets: `work/qa-S5-v2/`, `work/qa-S5-v2-30fps/`.

Scripted (both files, `qa_s5_v2.py`): 1080x1920 H.264 + AAC 48 kHz stereo; 24 fps 304 frames 12.67 s, 30 fps 381
frames 12.70 s; blackdetect none; freezedetect (1 s) none; flicker_scan 0; dropout_scan 0; -15.4 / -15.5 LUFS, true
peak -1.8 dBFS (the approved master, unchanged); no silence over 1 s. Join (416 frames, 17.33 s): flicker 0, dropout 0,
no black, no freeze.

Frames:
- **His mouth, every frame** (`zoom-him02.jpg` at 3x with the state on each, `mouth-him02.jpg`, 24 and 30 fps): one
  upper line and ONE lower lip contour in every state, no double lip, no seam or halo at the mask; closed in the pause
  and after the line; the o of "Aur" starts inside the soft cut (2.29, the voice 2.30).
- **A's murmur** (`zoom-a02.jpg`): closed smile until 4.98, slight/mid on his words to the cut; same line weight.
- **Laughs** (`laugh-him04.jpg`, `laugh-a04.jpg`, `laugh-b04.jpg`, every frame): mouths pulse on the bursts and settle to
  the closed smile; B's eye squeezes once; no doubled jaw or profile edge, no smudge.
- **Uncle** (`hands-unc01/02/04.jpg`): five fingers, towel and tumbler held, glass lands on the sound and stays.
- **Joins** (`join-*.jpg`): unchanged from v1 (cosine dissolve, three 8-frame soft cuts).
- **Title** (`title-in.jpg`, both fps): gone before the dissolve centre.
- **Framing, continuity, hands of the leads:** unchanged plates and camera from v1 (all passed there).

Say-see: as v1 (all MATCH); his lip flap now per syllable; the laughs now visibly move on every burst.

## Minor / open

1. His "laughs along" (half open, 11.21 to 11.66) has no voice of his own under it (B's laugh covers it); drop to the
   smile if it reads as a silent mouth.
2. The uncle's down pose holds 1.1 s (S5-01) and 1.2 s (S5-04) with no hand move (he leaves his hand on the glass);
   the drips, steam and camera keep moving. One faint soft patch at his left shoulder in the "w3" state, visible only
   at 3x of a far figure.
3. The turn in-betweens (v1 open item 1) are still not drawn (in-betweens are his later call).
