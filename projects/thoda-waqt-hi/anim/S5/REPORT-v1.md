# Scene 5 v1: the same tea stall, months later (worker build5, 2026-11-17)

`S5-v1.mp4` (24 fps) and `S5-v1-30fps.mp4`, 1080x1920 H.264 + AAC 48 kHz stereo, file = scene t -0.35 to 12.35
(player time = t + 0.35), on the approved audio `audio/S5/S5-FINAL-music.wav` (its clock, `audio/S5/timing.json`).
Builder `build_s5.py` (+ `faces/`, `qa_s5.py`), timing `timing-s5-v1.json`, join preview `S4S5-join.mp4`, page
`watch.html`. Brief: `../../ANIM-BRIEF-S5.md` step 2; plan `board/S5-PLAN.md`.

## What is in it

| t | Shot | Picture |
|---|---|---|
| -0.35 to 0.35 | in | dissolve from Scene 4's OWN out-handle frames (S4-v4, its push and title exit running) into S5-01 |
| 0 to 2.4 | S5-01 W | the camera eases down from the pink canopy to the bench (zoom 1.18, a tilt over the wide), then drifts |
| 2.4 | soft cut 8 fr | his first syllable 2.30 leads the picture by 3 frames |
| 2.4 to 5.6 | S5-02 T | push 1.00 > 1.08; his lip flap from his OWN drawn mouth (closed in the pause after "Aur suna"); A's mouth opens on his murmur 4.96 to the cut |
| 5.6 | soft cut 8 fr | A speaking across it |
| 5.6 to 10.0 | S5-03 O | push 1.00 > 1.10 into his face; the smile as a HARD swap inside a blink: 6.917 half, 6.958 closed (03a) / 7.000 closed, 7.042 half (03b), open 7.083 |
| 10.0 | soft cut 8 fr | the laugh burst 9.87 is 4 frames before it |
| 10.0 to 12.35 | S5-04 F | pull back 1.06 > 1.00 easing to the file end (no rest); laugh mouths: B (biggest) pulses open/mid on every burst, A from his "la de" into his laugh then a small open smile, his short laugh then a small open smile |

Faces: mouths are made from each face's own drawing (`faces/make_mouths.py`: the drawn opening squeezed per column,
the lower lip lifted, the chin untouched; A's S5-02 openings painted under his own smile line). Lids: four Codex
edits of his S5-03a/03b face (half, closed; registered at 0 px shift, `faces/fits.json`). One blink in the scene,
on the picture change (the plan's idle blink at 4.7 is not done: blinks only at picture changes).
Motion design (`build_s5.py` layers, plate space, one clock): kettle steam (01, 02, 04) and the steam off his glass
(03); leaf light shimmering on the wall and the kiosk, kept off people; drips falling from the tarp edge, the tin
roof and the tree (a bead swells, falls with gravity, splashes); puddle ripples on the road (01) and the path (03);
wet shimmer on the road and the path; two birds coming back over the house (01); three pink blossoms falling by the
tree (01). No wind on hair or cloth, no part warps.

## QA (reel-qa)

**Verdict: PASS.** 0 critical, 0 major, 5 minor (the open items below). Sheets: `work/qa-S5-v1/`, `work/qa-S5-v1-30fps/`.

Scripted, both files (`qa_s5.py`): 1080x1920 H.264 + AAC 48 kHz stereo; 24 fps 304 frames 12.67 s, 30 fps 381 frames
12.70 s (the file is t -0.35 to 12.35); blackdetect none; freezedetect (1 s) none; flicker_scan 0; dropout_scan 0;
-15.4 / -15.5 LUFS integrated, true peak -1.8 dBFS (the scene master's level, set on Scene 1's gain; the reel's
loudness is set at the final join); no silence over 1 s. Every frame changes (smallest frame-to-frame change 2.4);
the largest changes are the S5-01 tilt down (about 8 px a frame, smooth).

Frames:
- **Every join** (6 before to 12 after, `join-*.jpg`): the Scene 4 dissolve (cosine), three 8-frame soft cuts, no
  uncovered strip, no pop. The 2.4 soft cut is a size x3 change (see open item 1).
- **His lip flap** (`mouth-him02.jpg`, every frame 2.2 to 4.4 at 2x): opens on the syllables, closed in the pause after
  "Aur suna" (2.96 to 3.25) and from 4.12; one mouth style (his own drawing), no second lip, no seam.
- **A's murmur** (`mouth-a02.jpg`): closed until 4.96, opening on his words to the cut; his drawn smile line kept.
- **The blink** (`blink-703.jpg`, 24 and 30 fps): open, half, closed (03a) | closed, half (03b), open; the swap only
  while the eyes are shut; no doubled face.
- **Laugh** (`laugh-04.jpg`, `laugh-1x.jpg`): B pulses on his bursts, A from "la de" into his laugh, his short laugh
  then a small open smile; one mouth style per face; eyes as drawn (his and A's shut laughing, B's open).
- **Hands and continuity** at full size: S5-02 his right hand open palm-up across his chest, glass in his left on his
  thigh, A's glass in both hands, bead bracelet on A's left wrist; S5-03 his glass in both hands between his knees;
  S5-04 his left hand on A's near shoulder, glass in his right; B's red thread on his right wrist. Seats (him at the
  tree end, A on his left, B on the stool) never flip. Wardrobe the same in every shot.
- **Layers** (`lay-*.jpg`): drips read as bright falling streaks and land (splash or ripple), ripples on the road and
  path puddles, steam on the kettle and his glass, leaf light on the walls only; nothing on faces; no hair or cloth
  moves.
- **Framing:** characters about half the frame or less; S5-01's 1.18 is a tilt over the wide (small figures), the
  pushes on people end at 1.08 and 1.10, S5-04 ends at 1.00. Nothing that matters under the Instagram UI zones.

Say-see:

| t | Words / sound | On screen | Verdict |
|---|---|---|---|
| 2.30 to 4.16 | "Aur suna, tera kya chal raha hai?" | S5-02 from 2.27 (first syllable 3 frames early, planned), his lip flap | MATCH |
| 4.96 to 5.73 | A: "Kuch khaas nahi yaar..." | A's mouth moving in S5-02 | MATCH |
| 5.73 to 9.9 | A's story (murmur) | A from behind (S5-03), his face listening, the smile at 7.0 on "boss" (6.8) | MATCH |
| 6.90 | B's small chuckle | B off screen in S5-03 | MATCH |
| 9.87 | the three laugh | S5-04 fading in from 9.87, mouths pulsing | MATCH |

Sound on picture: the music's full entry 7.6 is 0.6 s after the smile (planned); the wet-road pass 0.95 and the koel
0.80 are far and unseen (written in the sound sheet); the uncle's glass sounds have no drawn hand move (open item 2).

## Open items (his call)

1. **The turn has no drawings.** The plan's turn in-betweens `S5-01t` / `S5-02t` were never drawn, so his turn to A
   is the 2.4 soft cut itself (wide to medium, size x3, 0.27 s of double exposure). If it reads as a jump, two
   drawings (his head and shoulders turning, on the S5-01 wide) would make it the planned cut on action.
2. **The uncle's two glass sounds** (set down 1.45 in the wide, a touch 11.15 behind the laugh) have no drawn hand
   move: he is wiping a glass in every frame. Small and far; drop them from the mix if they bother.
3. **Scene 4's title** is still fading over the first 0.3 s of the stall (its approved exit 7.00 to 7.55 sits inside
   this dissolve).
4. **B's laugh mouth** pulses only between his drawn open mouth and a little less (his mouth sits on his profile edge;
   a deeper squeeze shears the background).
5. The drips are their own random clock (as the drip sounds are): they are not synced one to one.
