# QA: film 02 hook v5 (fast pass), 2026-11-14

Render `video/cuts/hook-v3/out/hook-v4.mp4` (rebuilt). Every 3rd frame + every cut, faces and ladle at full size.

**Score: 6.8 / 10 (v4 was 6.0). Does not beat the posted hook yet.** K2 (smile drains to hurt, blink 111-114)
is now ghost-free and is the best beat in either version; the slip, fall and clang still lose to the posted close
hand + feet angle. Fixed and verified: 334 frames, K2 dissolves gone, K4 ladle solid (no see-through bowl), clock lands
7:30 at 309, rewind flashes 274-286 read well, K1 stir and K3 grip now real motion.

## Top 5 remaining problems (cheapest fix each)

1. **The ladle is never seen leaving her hand; impact still lands on the wide. 158-214.** K3 ends at 165 with the
   ladle still hanging from her fingertips. K4 166-176 shows only feet and falling drops, the ladle enters at 177, it
   touches the floor about 200 (bowl still full of milk), and the cut to the wide at 202 makes the hit 40 px with the
   puddle already full size. Cheapest: move the K3/K4 cut to 176 (hold K3 on its last fingertip frames or use extra
   AniSora frames, ladle slipping out at about 172), start K4 at its own frame 177 so the ladle is in from the first
   frame, let K4 run to about 208 with contact on the clang (202), one 10 px bounce and 2 splash cells from zero, then
   cut to K5 at 209 with the same puddle. Empty the bowl in the sprite after contact.
2. **K1 calls away from her son, and her hair changes inside the shot. 27-65, cut 65/66.** At 0 she faces just past
   the lens (right), loose wavy hair; from about 30 she turns her head to frame right, three-quarter back to camera, and
   the hair becomes a sleek tight bun (40, 64); K2 at 66 is loose curls again. Cheapest: re-roll the K1 AniSora clip
   from the same key with "head stays toward camera, hair unchanged, only arm stirs and mouth calls" (2 to 3 seeds),
   or use the clean 0-26 part and hold the camera push over a short stir loop of it to 65.
3. **Rewind to clock is still a cross-blend, not a whip. 298-300.** 298 is a ghost of K1 under a soft clock disc
   (double exposure). Cheapest (code only): directional motion blur out of K1 over 2 frames, hard cut, directional
   blur into the clock over 2 frames, no alpha blend.
4. **Calendar text collides. 310-333.** "Mummy" is written over "26" (reads "26ummy") and the heart hides "19".
   Cheapest (overlay only): heart smaller beside the 19, "Mummy" inside the 19 cell under it, both readable at phone size.
5. **Two face models. 66-119 vs 202-261.** K1/K2 are the young big-eyed anime Mummy; K5's wide is older, taller and
   realistic, so the hurt woman reads as someone else after the clang. Cheapest: one features-plus-hair edit of the K5
   key toward the K2 face (same bun, same bindi and sindoor), re-run its push; K5's face is small, so build and hair
   matter more than eyes. Grade K5 2 to 3 steps warmer to meet K4.

Minor: K4 drops trail beside and below the bowl (189-201), K5 202-215 still near frozen before the push, camera eases
to zero at every cut. Audio and loudness not re-measured in this pass (brief says lip-sync read fixed; mouth at 0 is
open, matches the voice).

Projection: fixes 1 and 2 decide it; with them the hook should reach about 8 and beat the posted one (K2 already does).
