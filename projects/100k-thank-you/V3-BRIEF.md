# 100K v3: two fixes only (Sourabh, 2026-12-10). Read your part, plus "Rules for all".
His words: "when he lands the foot on the floor the first time, I can't feel the force. If you see the movie, we can see the force. From the
force only dust and everything flows. It looks like he is keeping his foot very silently. And in the end the 100k thank you text is very small. Make it
more cinematic, big. You can make the screen like a black layer on top of it, and slowly thank you and 100k should come up in a cinematic, big way."

## Rules for all
- Never call the advisor, start no agents, no git, no posting. Work from the repo root as the old scripts do; Python = .venv-parler/bin/python (sound: .venv-voice).
- Film length stays 942 frames at 30 fps, 31.400 s. Every other shot stays exactly as in v2. Never overwrite a v2 file: new names only.
- Any multiprocessing Pool: `cv2.setNumThreads(0)` before it (figlib does it). Without it Python crashes and fills his screen with popups.
- No camera shake (his old note). No em-dashes. Look at your frames one by one before you say done. Time box 25 minutes; then report in 8 lines.

## PART FOOT (agent foot3): out/clips2/A1v3.mp4, 62 frames, copy anim/A1/build.py to anim/A1/build3.py
Why v2 feels silent: the foot starts only 58 px up, floats down for 18 frames slowing, then rolls heel to flat for 13 more; dust starts small and late.
Make it a film-hero SLAM. The hit is frame 18 (0.600 s); the sound is locked to it.
- 0 to 11: the foot hangs HIGH (the sole about 350 to 450 px above the road, shadow small and soft on the road), drifting slowly: anticipation.
- 12 to 14: lifts a hair more. 15 to 17: falls in 3 frames, ACCELERATING (the biggest gap is the last), with a vertical smear on frames 16 and 17.
- 18: whole sole FLAT on the road. No heel roll (at most one t8 frame). The shadow snaps under it. Hold dead still 18 to 20 (hit stop).
- The force makes the dust: on frame 18 a low, dense ring shoots out sideways from under the sole, both directions, hugging the road, very fast
  (frame edges by about 23), then rolls up into tall billowing clouds that slow down; grit and small stones jump up and fall; the grass and fence weeds whip
  away from the foot and come back; the calf muscle and strap give one small jolt. Dust thick and lit gold from behind, with clear shapes, not thin haze.
- 30 to 62: slow motion: the cloud climbs and swallows most of the picture, so the dissolve to A2 (film frames 48 to 60) happens inside dust and
  his leg no longer shows through the hair. A2 gets its dust from anim/dust12.py: make dust12v3.py match your new cloud, thinning out by film frame 85; never over_yuv the old one.
- One quick smooth push-in of 2 to 3 % on the hit, once, easing out. Check frames 14 to 26 as a strip: a stranger must say "he slammed it".

## PART TEXT (agent text3): out/clips2/A10v3.mp4, 188 frames, film frames 754 to 941 (clip frame = film frame - 754). Copy anim/A10x/build.py to build3.py
The picture is A10x with text=False. New on top (clip frames): drum beats fall on film 26.9, 27.7, 28.5, 29.3, 30.1, 30.9 s.
- From film 26.9 a BLACK layer comes in slowly over about 1.2 s to about 78 % (ease in and out), a little lighter in a soft oval behind him, so he
  stays a dark gold-edged shape walking away under it. Not a full black screen.
- 27.7: "100K" comes up slowly, HUGE (about 80 to 85 % of the picture width), centred at about 40 % of the height: over 0.9 s, opacity 0 to 100, soft blur to sharp, scale 1.12 to 1.0.
  Warm gold, like a film title: gradient light gold to deep gold, thin bright top edge, soft low glow behind it, one slow light sweep across about 28.6 to 29.4.
- 28.9: "THANK YOU" under it, big (about 70 % of the width, wide letter spacing that opens slowly), cream white, same slow rise over 0.9 s.
- Both keep growing very slowly (1.0 to 1.03) to the last frame. Nothing cut off; stay inside x 6 to 94 %, y 15 to 78 % (story buttons). No line or logo.
- Font: a strong film-title face, free licence, from what is on this Mac or already in the repo (heavy condensed or Cinzel-like serif). Try 3, choose the most
  cinematic at phone size (render 360 px wide to judge). No Comic or rounded look: Baloo goes. Put a sheet of your 3 tries at anim/A10x/text3-tries.jpg.

## PART SOUND AND JOIN (agent sound3)
1. sound/v3/: copy sound/v2/build.py (keep the paths right; write stems to your own temp folder, not /tmp/st100k). Change only:
   a. FOOT SLAM in `fx`, so it is in BOTH mixes (v2's no-song stem has no hit at all): at 0.600 a deep sub boom (40 to 60 Hz, about 0.8 s tail) + a hard thud + a gritty
      crunch and stones scattering to about 1.4 s. Short, huge, real, not a cartoon. It must read on a phone speaker, so it needs weight at 120 to 250 Hz too.
   b. The wind and bed sink to near silence 0.40 to 0.59, then a gust blows out with the dust from 0.62. The song enters at 0.600 as now but 6 dB lower, back to full by 1.1.
   c. END: a soft deep boom under "100K" at 27.7 and a lighter one at "THANK YOU" 28.9, both in `fx`, with a gentle low swell from 26.9. Never louder than the bag drum at 26.1.
   Free sounds only (CC0/CC BY: note the source in sound/v3/NOTES.md), or make them in code. Sound already on disk first. No ElevenLabs.
   Check: mix-A.wav and stem-final.wav, 31.4 s, -14 LUFS (+-0.7), true peak under -1.2, no clipping; 2.0 to 26.8 s must match v2 within 0.3 dB.
2. When A1v3.mp4 and A10v3.mp4 exist and their agents are done (poll the files, wait up to 25 min): out/join3.py from join2.py with A1v3, A10v3, dust12v3, sound/v3; writes
   out/100k-v3-music.mp4, 100k-v3-nosong.mp4, 100k-v3-phone.mp4 (under 9.5 MB), 100k-v3-sheet.jpg. Check: 942 frames, frames 90 to 740 equal v2 (PSNR above 45 dB),
   slam sound within 1 frame of frame 18, text inside the picture, no flash frame at 1.6 to 2.9 and 25.2 to 25.6.

## PART MUMMY (agent mum3): out/clips2/A5v3.mp4, 70 frames, copy anim/A5/build.py to anim/A5/build3.py
His words (0:11, Mummy with the raised hand): "when mom is speaking, half of the body is going back and forward. I think that is off."
Cause: `weights(f)` is a cosine (44 frames) that warps only her upper body toward the `sway` pose and back, plus the `dy` bob. 
- Her body is completely STILL: one fixed pose (weights constant at the best looking value, no bob, no warp in time). Head, braid, sari: no rocking.
- What moves: mouth on the words (unchanged), one blink, the leaves, the moving sunlight, and the same very slow push of the whole picture (figure and background together,
  so she does not slide on the wall).
- Her hand now flips palm to fist three times in 2 frames and looks like a puppet. With a still body that would stand out: make it ONE soft "come on" beckon on
  "Jaldi chal" (clip frame 23): palm, half curl, curl, half curl, palm, over about 16 frames, then it rests open. Use the drawings we have; the wrist must not jump.
- Check A9 (23.4 to 25.4 s, anim/A9/build.py): if the same warp rocks her there, make out/clips2/A9v3.mp4 with a still body too (its lines, blink and frames 762 timing unchanged).
  If it does not rock, leave A9 alone and say so. Prove stillness: mean position of her shoulder and waist edges over the clip moves under 1 px apart from the push.
