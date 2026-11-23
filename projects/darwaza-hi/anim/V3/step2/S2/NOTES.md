# Darwaza v3 step 2, Scene 2 (builder2): seg-S2.mov

Segment: reel 28.55 to 64.59 (scene 30.55 to 62.59, 2 s handles), silent, ProRes 422 HQ. Build: `build_s2.py`
(run `../../../H/py build_s2.py`) on `../seglib.py` (step 1's shots, joins, cameras unchanged). S2-02, S2-05, S2-06
stay as step 1. Codex: `../jobs-b1.json` (21 for S2) + `../jobs-b2.json` (2), weekly quota 10% after.

Method: one plate per shot (its board "a"); every other drawing (the board b/c and the in-betweens) is pasted only
where it differs from that plate, inside the action zone (difference matte, specks removed). The board pairs are
already pixel-registered (SIFT shift under 0.6 px), so nothing outside the moving figure ever moves. Small figures
were drawn on 9:16 crops (`work/*-C201/C204/C209.png`, crops in `build_s2.py` CROPS) and scaled back after
registration on the crop. Mouths: 4 per face, head locked (`lipsync/m03b`, `lipsync/m08a`, aligned with
`scripts/align_mouths.py`), chart `../states.json` from the v3b voice stem.

## Shot by shot (reel seconds)
- **S2-01, the plate drawn back:** she laughs on the call (a), her left hand reaches (p1, 32.83), grips and slides
  his plate up the table (p2, 33.03), on toward her (p3, 33.20), set beside hers on the clink 33.45 (b). p3 and b are
  drawn from b, so her own plate and glass shift a few px at the p2 to p3 swap, mid-move.
- **S2-03, the bell jump:** hard on the dong 34.49: she jerks (r1, seated, shoulders up, head snapped to the door),
  pushes up (r2, 34.59 under the chair scrape), risen (a, 34.69); at 34.95 her head comes back to the front (t1, 3
  frames) and she laughs at herself (b). Lip sync on "(laughs softly) Ghanti baji toh laga... tum aa gaye." (m03b),
  closed mouth while she listens to his reply.
- **S2-04, the hug:** the courier lets go on 41.67 (h1, his hands gone), she draws the box in (h2, 42.07), arms
  closing (h3, 42.27), the hug on 42.47 (b), held.
- **S2-07, the thermometer face down:** turning and lowering (th0, th1, th2 on 3s from 49.33), face down on the tap
  49.63 (b), held.
- **S2-08:** lip sync on "Bilkul theek hoon, beta. Abhi so ke uthi thi." (m08a); closed while he speaks; the line dies
  56.29; the smile fades through f1 (56.50, 8 frames) to b; the PHONE STAYS AT HER EAR through the hold; bell 4 57.79:
  her head turns (t1b, 3 frames) to c; the slow rise: u1 58.50, u2 58.83 (higher, leaning to the door) to the cut.
- **S2-09, the box onto the stack:** she stands at the door (nobody) to 59.95; bends for the box (q1); lifts it on
  60.39 (q2, the mat empty); a slow step toward the stack (q2b, 60.63); box at her chest beside the stack (q3, 60.86);
  box above its place (q4, 61.06); set on 61.19 (b), held to the end.

## Known and accepted
- The in-between drawings are held 3 to 14 frames (no crossfades). q1 (the bend) holds 14 frames: she is slow.
- S2-05 and S2-06 are step 1 holds with the push (the cough and his line; no on-screen mouth).
