# Brief: make version A's transitions as smooth as possible (frames stay)

Worker agent: never call the advisor. Do not commit. Do not change frames, shot order or the audio.
Sourabh: "Frames are right. Just the transition from one camera angle to the next: however much smoother we can
make it, do it." Work in `anim/S1/build_slideshow_vA.py` (after the end trim and the cry fix are in), re-render
`S1-slideshow-vA.mp4`, keep the previous render as `S1-slideshow-vA-prev.mp4` for comparison, and add it to
`watch.html` under version A as "before smoothing" (re-read the page before writing). Server 8771 is running.

Apply all of these, then judge by looking at frame strips across every join:
1. **Longer dissolves everywhere:** 0.8 to 1.0 s at every join (also in the first half, now 0.45 s), except where
   a line or a sound beat would land inside a half-mixed picture: there, centre the dissolve so the beat lands on
   the new shot fully in (as the fall now does on the splash).
2. **Camera keeps moving through the join:** no ease-in or ease-out at the joins. Each shot's push runs at a steady
   speed through its whole length including the overlap (both pictures move during the dissolve). Ease only at the
   very first and very last moments of the scene. A stop-start at every cut is what reads as jerky.
3. **Same direction:** every shot pushes IN (or drifts the same way). No push followed by a pull. If a shot needs a
   pull, make it a push.
4. **Eye-trace match:** at each join, place the incoming shot's crop so its subject (his face, his hand, her boots)
   starts close to where the eye was at the end of the outgoing shot (same screen area), then let the push carry it
   to its framing. The eye should not have to jump across the screen at a dissolve.
5. **Clean mixing:** do the dissolves in linear light (convert from sRGB, mix, convert back) so the middle of a
   dissolve does not go muddy or dark; check brightness across each join (no dip, no flash).
6. **Pose swaps inside a shot:** 14 to 18 frames, placed on still moments, never overlapping a join.
7. Check: for each join, a 9-frame strip around its centre; the luminance curve across the whole film (no dips at
   joins); the subject's screen position before and after each join. Note the numbers in `S1-TIMING-vA.md`.

Report in under 8 lines: what changed per rule, any join you could not make smooth and why. Then stop.
