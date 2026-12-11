# 100K: funny face options (agent face3). Drawings only, no animation yet. 15 minutes.
Sourabh: "he is looking too serious. Make him look funny, not very serious. Work on the expression. I don't know what kind of."
Never call the advisor, start no agents, no git. Load the skills reel-expression and reel-art first. Images: scripts/codex_image.py (see reel-art), up to 6 at once.
Comic note from him overrides "the lead is never cocky, no raised brow" for this video. Still true: same person, handsome, strong, average build, one yellow eye and one
brown, same hair, same clothes, same light, same framing and head position (only the face changes, so it can be pasted on the locked head). Eyes OPEN in every laugh. No sweat
drops, marks, stickers or text. No red cheeks. Not a chibi, not ugly, not childish: a funny, likeable young man.

The joke: he is playing a film hero, too much; his mother catches him with the garbage; he grins like a naughty boy. The face must read funny at phone size in half a second.
Reference frames (extract from out/100k-v2-nosong.mp4 at full size): A4 = frame 220, caught = frame 308, A6 = frame 400, A8 = frame 495 (frames counted from 0).

Draw 6 full frames (9:16, edit of the reference frame, "keep everything else exactly"):
1. H1, A4 "trying too hard": one eyebrow raised very high, the other low, eyes half narrowed, lips pushed out to one side like a film hero's smoulder. Overdone on purpose.
2. H2, A4 "cheeky show-off": wide lopsided grin with teeth, brows up, bright eyes, chin a little up: "see what I did?"
3. H3, A4 "goofy proud": mouth shut in a huge suppressed grin, cheeks puffed up by it, brows high, eyes shining: he is dying to laugh at himself.
4. C1, caught ("O hero!"): the grin is stuck on his face, eyes wide and slid to picture left, brows up high, teeth clenched in a guilty "eee".
5. B1, A6 with the bags: a guilty toothy grin, eyes to picture left toward Mummy, shoulders lifted to his ears; same strong wide stance, hands and bags untouched.
6. T1, A8 thank you: a big warm goofy smile with teeth, eyes open and shining, brows up, head tilted a few degrees: friendly and a bit shy of himself.

Check each one: big and at 1/8 size (face_check.py phone): name what you see before you read this again. Redraw once what fails. Full size check of eyes (colours and sides), teeth, hands.
Output: projects/100k-thank-you/board/faces3/H1.png H2.png H3.png C1.png B1.png T1.png, and one picture projects/100k-thank-you/board/faces3/sheet.png:
2 rows of 3, each with a short label under it: "1 Trying too hard", "2 Cheeky", "3 Goofy proud", "4 Caught by Mummy", "5 With the bags", "6 Thank you". Report in 6 lines.
