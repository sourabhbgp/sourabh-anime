# Technical and visual QA: hook + scene 1, round 5 (2026-12-16), m1, m2, m3
**Limits: judged on frames and by measuring. I could not play it in real time and have no ears; the mood of the music and "thud or no thud" need one listen. No audio tagger was available here.**
## Sourabh's three notes
1. **Does he take the bat like a person who plays? YES.** The "tray" is gone: one hand closes round the handle, the other holds the blade, he stands the bat on its toe, lifts it, Papa takes the free top, he lets go. Fingers, thumb side, arms and bat size hold in every drawing I opened at full size.
2. **Is "100 din pehle" a cinematic move, no longer a wallpaper change? YES, on the frames.** One camera sinks past the phone, crosses the wood and stops on the words; the framing changes all the way and no clothes swap in place. Weakest parts: the doubled word "Result" (B1) and the odd cup (B2).
3. **Does the music bring the sadness, present enough, never over a word? PARTLY.** Present: yes, in the three rises it is 19 to 23 dB over the room and 4 to 9 dB under the level of the lines. Never over a word: yes, every line is 12 to 20 dB above it (phone band 18 to 29). Not yet: m1 almost disappears twice (B3).
   Sadness itself I cannot confirm by measuring. By numbers m2 is the steadiest, m3 the strongest on a phone, m1 the weakest on a phone in the glide.

**Score: picture 8 / 10. Sound 7.5 / 10 (measured only).**
## The flicker, 4.0 to 7.6 s: FINE, no change needed
- Phone size, 1 s windows, limit 3 flashes a second over a quarter of the screen. Change of 10 % of full white: whole frame 1 change in the entire glide (the white sheet); worst of the 3 x 5 boxes 3 changes a second = 1.5 flashes.
- Single spots do pass 3 flashes a second, but on only 3 % of the picture (13 % if I count changes half as big). Whole-frame light goes up and down between 6 and 15 % of white, softly, about 1.5 times a second. Busy for a second, not harmful.
## A, must fix
None.
## B, should fix (all small)
| # | Time | Seen or heard | Smallest fix | Who |
|---|---|---|---|---|
| B1 | 4.13 to 4.60 (124 to 138) | "Result", the phone's holes and Papa's fingertips show as stacked copies, not a smooth blur: too few blur samples | 24 to 32 samples for 122 to 142 only | glide |
| B2 | 5.43 to 7.60 (163 to 227) | The cup is a cream blob without a rim until 178, then looks like a tall beaker leaning left; in S1-02 it is a low, wide teacup | crop it more by the corner, or make the card lower and wider; rim in frame from its first picture | glide |
| B3 | m1: 12.0 to 12.9 and 17.9 to 18.4 | Music falls 7 to 8 dB under its own running level, to within 1 to 5 dB of the room; then it jumps about 18 dB in half a second (12.5 to 13.0; the plan asked for a 1.5 s rise). His rule: lowered, never dropped | hold the chord before under both gaps, start the rise at 12.4 | audio |
| B4 | 18.10, all three | Toe tap: on its picture, short (40 ms), little bass, but the loudest of the three new sounds (peak -17 dBFS, 7 dB over the fingers) and alone right after "over!". In m1 it falls into the hole of B3, so there it could read as a knock | 4 to 6 dB lower, softer start (20 ms) | audio |
| B5 | m3: 25.0 to 25.5 | Music dips 7 dB after "Sau din hi toh hain" | same bridge as B3 | audio |
## C, leave
- 537, 540, 543, 561, 582 to 588: shirt folds change with each moving drawing; hidden by the arms. 536 to 543 is fast (3 drawings) but reads.
- 566/567: bat shoulders go square to sloped and the bat looks longer against him; same as r4. 597 on: his forearm is a little pinker than his face; also in r4.
- 208 to 212: the sheet blurs in over the words, "82" is clear from 213. m1 plays its first note twice (4.00, 4.96). m3 is low at 21.0, just before "haan?", which helps the word. All three end at full music level: right for scene 2, abrupt alone.
- Loudness -15.0 / -14.8 / -14.9 LUFS, not -14: raising it would change the approved hook.
## Proof
- **File:** 918 frames, 30.60 s, 1080x1920, 30 fps; picture stream identical in all three. No black, frozen, repeated or flash frame. The dropout scan's 11 suspects all lie in parts unchanged from r4.
- **Equal to r4:** 228 to 347 and 616 to 917 exactly (0.00). 0 to 119, 348 to 494 and 588 to 615: at most 1.3 of 255 on average, 5.9 in any small patch = compression. 567 to 587: only bat, arms and shirt differ; wall within 0.2.
- **Joins:** clean at 119/120 (soft start), 227/228, 494/495, 566/567, 587/588, 615/616; dissolves at 693 and 795 as r4. Gold eye, collar, sleeves and light on the wall stand still at each changed drawing.
- **Words on the wood:** whole 173 to 209 = 1.23 s, readable, at rest x 24 to 82 %, y 47 to 51 %, inside the safe zones. The sheet's empty right edge reaches 97 %, the 82 stays clear.
- **Hook sound:** same samples as the approved file. Peak -1.8 / -1.9 / -1.9 dBTP. No clicks: the sharp spot in m1 at 7.65 is the piano's own attack, also in the source. Mono loses 0.5 dB at most.
- **Words:** every line read back in all three, full and phone. "Haan?" is missed in the whole full-range runs, but heard in every phone run and 17 to 19 dB over the music.
- **Mouths:** voices sit exactly at r3 + 1.00 s (0.0 ms); sister, Papa and the boy open on the words and close in the pauses. Sounds on picture: slap 7.12 (213), fingers 16.69 (501), toe 18.09 (543), Papa's grip 19.25 (574 to 578).
VERDICT: PASS
