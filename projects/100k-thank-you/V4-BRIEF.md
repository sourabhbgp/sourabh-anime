# 100K v4: the approved faces, animated. "Rules for all" of V3-BRIEF.md apply (no advisor, no agents, no git, new file names, look at every frame). 25 minutes.
Sourabh approved board/faces5/N1 (hero line), N2 (caught), N3 (with the bags), N4 (thank you). Use them exactly. He rejected: serious, overdone or rubbery, cocky. No single raised
brow, no smirk, no pout, no big teeth. Funny and likeable: a happy boy, caught by his mother.
Head, hair and body stay locked: only brows, eyes and mouth change. Talking mouths are drawn on the approved face (same smile in them), natural size, never bigger than the approved mouth except a small open vowel.
Lip times, blinks, clip lengths and handles stay as in the v2 clips. Eyes are never closed in a laugh. Full-size check of both eye colours and for paste seams.

## PART A4 (agent face3): out/clips2/A4v4.mp4, 166 frames, film frame = clip frame + 160. Copy anim/A4/build.py to build4.py
- 5.6 to 6.2: N1's brows and bright eyes with a small closed smile. 6.2 to 9.17: he says the line, N1 all through, happy; at "Hundred K" the eyes open a touch wider, both brows up together. 9.17: N1's smile, held.
- "O hero!" 9.40: the smile stays, frozen. The blink as now (clip 133 to 137); under it N2 comes in 2 to 3 frames and holds to the end. Wind gone as now.
## PART A6 + A8 (agent face4)
A6: out/clips2/A6v4.mp4, 79 frames, film frame = clip frame + 364, copy to build4.py. Only his face changes to N3, eyes to Mummy. One blink. At about film 13.5 his eyes dart to US and stay, the grin
  unchanged ("help"); draw that eyes-only change at full size. The face is small: check it reads at phone size.
A8: out/clips2/A8v4.mp4, 241 frames, film frame = clip frame + 469, copy to build4.py. N4 is the base face. Both lines said with the smile in them; between them and after "laata rahunga" the full N4 smile.
  At 22.0, Mummy's "Thank you ho gaya?": the smile freezes, eyes slide to her (blink as now), and by 22.6 it is N2's sheepish grin, held to the end. Focus pull to her as now.
  It was a still picture for 6 seconds: slow smooth push-in of about 6 % from 16.0 to 21.5, hair tips and collar in a soft breeze.
## JOIN (agent sound3, when A4v4, A6v4, A8v4 exist and face3 and face4 are done; A1v4 is ready)
1. sound/v4/ from sound/v3: add only a soft gust whoosh at 1.65 to 1.95 s (the dust sweep, peak at 1.8) in `fx`. Check that 2.2 to 31.4 s is unchanged.
2. out/join4.py from join3.py with A1v4 + anim/dust12v4.py (only as a pair), A4v4, A6v4, A8v4, sound/v4. Writes out/100k-v4-music.mp4, -nosong.mp4, -phone.mp4 (under 9.5 MB), -sheet.jpg.
   Check: 942 frames, no flash or pop at any join, lips open with the sound, everything outside A1, A2, A4, A6, A8 and their joins equals v3 (PSNR above 45 dB).
