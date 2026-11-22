# QA: Darwaza Scene 1 step 2 v1 (anim/S1/S1-step2-v1.mp4, HS1-step2-joined-v1.mp4)

Builder's own QA by the reel-qa checklist (2026-11-22). Not an independent review.

## Verdict: PASS (0 critical, 0 major, 4 minor), after one fix round

## Scripted
- ffprobe: S1 1080x1920, 30 fps, 1062 frames, 35.40 s; joined 1227 frames, 40.90 s; H.264, AAC 48 kHz stereo.
- Audio: decoded samples identical to the approved step 1 files (S1-slideshow-v1 and HS1-joined-v1, same md5).
  -15.2 LUFS integrated (the approved mix, unchanged).
- blackdetect: none. freezedetect: S1 none; joined only 4.43 to 6.10 (the Hook's H-04 hold, by design).
- flicker_scan: 0 flash frames (both). dropout_scan: 0 suspect frames.
- Frame-difference profile: spikes only at planned changes: f625 (20.83, his turn in S1-03), the walk drawing
  changes every 6 frames (32.63 to 34.03), f1027 (34.23, walk to R1), the pull back 37.4 to 39.2 (camera, approved).

## Fix round (found and fixed before this report)
1. Render crash: the shot override recursed for unchanged shots, and the Hook import hit a same-name module. Fixed.
2. S1-03 20.80: a 2-frame blend showed his body twice. Now a clean switch; only the sweater settles.
3. S1-07: a piece of his 07a hair stayed on her saree, a rectangular matte cut clipped his backpack and hair, saree
   scraps and a thin strand rode with his walk layer. Fixed with a 07c-difference band, a hair-tip rule and an
   opened, single-component matte.
4. S1-07 34.23: the walk ended about 26 px short of R1 (jump 19.0). Path end set on the R1 head (now 15.3, head turn).

## Frames
- Mouth strips from the render, every 2nd frame of every charted line (l1b, l2, l4, l5, l6): 4 distinct shapes per
  face, no ghost, no double lip line, no patch edge, closed in the pauses, one mouth source per shot. Her eyes are
  open in every frame of the lane laugh.
- Hands at full size: pats (f270 to f277, f308 to f315), the lift (f346 to f351), the chair (f528 to f534, f622 to
  f630), collar (f674 to f724), feet and blessing (f820 to f840), the hand off his head (f888 to f899), the wave
  (f1027 to f1066): five fingers, bangles on her wrists as in the frames, every hand joined to its arm.
- Room outside the mattes is the key plate in every frame (diff 0 by construction); the lane under the walk is 07c.
- 2 fps contact sheet of the joined file: no broken frame, joins as in step 1.

## Say-see
| time | words | on screen | verdict |
|---|---|---|---|
| 5.50 | Haan... ekdum naap ka bana hai | H-04, S1-01 (feet, no face) | MATCH |
| 8.78 | Wahan ki thand alag hoti hai, beta | her lip sync, pats on 9.23 and 10.51 | MATCH |
| 11.69 | (laughs) Mummy, wahan heater hai... | lift on 11.74, his laugh and lip sync | MATCH |
| 18.04 | Yahin rehne do. Aake pehnunga. | his back, sweater on the chair (17.78) | MATCH |
| 22.95 | Jao, beta. Khoob bada banna... | her close-up lip sync, collar fix | MATCH |
| 29.35 | Bas two-three saal, Mummy... | his lip sync, her hand slips off 29.67 | MATCH |
| 32.71 | (laughs) Mudna nahi! Jaate waqt... | her laugh, eyes open, his walk and wave | MATCH |

## SFX on picture
pats 9.23/10.51 (contact frames), lift 11.74 (b lands 11.70), chair 17.78 (drape f533), clink1 22.54 (grip f676),
clink2 27.97 (hand on head f839), wheels 32.49 to 35.39 (walk to 34.23, slows to the wave), car door 37.01 (he has
gone, 37.00), door shut 39.61 (gap closed f1188). All within 2 frames.

## Minor (accepted, in STEP2-NOTES)
1. S1-02 a to b and S1-07 b to c keep their step 1 dissolves (time skips).
2. S1-03 the sweater's 4-frame settle is a cloth dissolve.
3. f1027 walk to R1: head turns front in one frame with her arm rising.
4. Walk drawings up to 8% upscaled near the path end (a touch softer).

## Good, keep
Lip sync on all five faces, the eyes-open laugh, the blessing hand landing on the clink, the door gap closing.
