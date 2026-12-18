# S1-00 round 5, the glide (Builder G): `S1-00-r5.mp4`, film frames 120 to 227, 108 frames, 1080x1920, 30 fps, silent
**Times:** words whole in frame 173 to 209 (5.77 to 7.00 s) = 1.23 s; they still drift until about 180. Sheet enters at 208, first letter covered at 210. **Slap 213 (7.10 s).** Straight cut to r4 frame 198 at 228.
**Pictures:** in `workG/`: woodR `in/woodR-graded.png` (1 try, two ticks cleaned), woodL `out/woodL-2.png` (2 tries), cup `out/cup-1.png` (1), sheet and hand `out/sheet-1.png` (1). Hand checked enlarged: four fingers, thumb at the bottom, his LEFT. Not put into Studio or `board/`.
**Join 119 to 120:** my frame 119 equals the hook's to 0.6 of 255 on average. Picture difference 118 to 119 is 2.4, 119 to 120 is 4.4, then 10.8 and 14.3: a soft start, no jump.
**Checked on stills, strips and by measuring. Nobody has played it in real time, or with sound.** No seam seen between the plates; still wood does not shimmer (leftover 0.4 to 0.7 of 255 once the camera move is taken out).
**Changed from the plan:** the start is softer, so the rows hold from 129; row 133 is now 134 (table edge gone at 137, not 136). Light bars 20 to 30 % weaker and slower (30, 40, 48 px, not 35, 55, 70) against flicker. Sheet 14.8 cm wide, not 16.5.
## Weak spots
1. **Light limit only half met.** The whole picture changes direction 3 times in the busiest second (150, 160, 170), as allowed. But a single spot can change up to 7 times a second when bars cross it. Watch 4.8 to 5.8 s on a phone; if it flickers, take out the cross bars first (`grille` in `glide.py`).
2. "Result" on the phone smears upright from 125 to 133; in a paused frame it looks struck through.
3. Fastest wood is about 114 px a frame, the plan said 105.
4. The steam is faint and mostly near the top edge; on a phone it may not be noticed.
5. The cup is first seen as a cream shape without its rim (163 to 178); it reads as a cup from about 182.
