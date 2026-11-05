# Reel nine "Anjaan aadmi": build draft 1 of the video, then STOP

Repo root /Users/sourabh/Desktop/sourabh-anime-reel09, project projects/everyday-ai-anjaan-aadmi-hi/. A 27.1 s vertical 1080x1920 comedy short.
Read: board/FINAL-PLAN.md, media/art/final/ART-MAP.md. Newest skills, read only: /Users/sourabh/Desktop/sourabh-anime/.claude/skills/reel/SKILL.md (steps 8, 9), reel-qa/SKILL.md.
Use whichever build is simplest: the project's video/ HyperFrames scaffold, or a Python or ffmpeg render of still plates. You choose; keep it one script that rebuilds the whole film.

## Audio, final, do not change
out/audio-v8.wav. Beat times: media/voice/v8/timing.json.

## Picture timeline (seconds), all plates in media/art/final/
| Frame | File | Time | Camera |
|---|---|---|---|
| 1 | F01.png | 0.0 to 1.0 | slow push |
| 2 | F02-v4.png | 1.0 to 3.2 | slow push toward Mummy at the door |
| 3 | F03.png | 3.2 to 6.6 | slow push |
| 4 | F04.png | 6.6 to 7.5 | slow pull |
| 5 | F05.png | 7.5 to 8.06 | hold |
| 6 | F06-v4.png | 8.06 to 10.7 | the one big move: slow push toward the son so he grows from about 34% to about half the frame height |
| 7 | F07-v2.png | 10.7 to 16.2 | slow push |
| 8 | F08-v2.png | 16.2 to 17.3 | slow push |
| 9 | F09.png | 17.3 to 19.3 | slow push |
| 10 | F10.png | 19.3 to 21.1 | slow pull |
| 11 | F11.png | 21.1 to 22.6 | hold |
| 12 | F12.png | 22.6 to 23.4 | hold |
| 13 | F13.png | 23.4 to 27.1 | slow push; hides the small camera jump from F12 |

## Rules
- Everything moves: every shot has a slow push or pull, eased, and pose changes crossfade under it. Scale limit 1.10 except frame 6. No camera shake. Never warp part of a still. No video models.
- Soft transitions: 0.2 to 0.3 s dissolves between frames, never an instant swap. Frame 6 enters on the yawn as a cut on the sound is fine only if it reads smoothly; prefer the dissolve.
- Frames 1 to 5 are suspense: darken the edges a little (a soft vignette) and lift it away during frame 6, so the mood visibly breaks with the music.
- Stickers, Baloo 2 800, Latin text, small pop-in and fade, inside x 60 to 940 and y 230 to 1500: "9 PM" around 0.5 to 2.8 s; "Good morning" 8.3 to 9.8 s, clear of his face. No others, none on a punchline.
- F07 and F10 are 901x1602: scale them to cover the frame. No black edges, no flashing frames, no em-dashes, no Devanagari.
- Lip flap is being prepared separately. Do NOT wait for it, but leave the build so mouths can drop in per frame later: read media/art/final/mouths/<frame>/ if it exists. Talking frames: F03 Mummy, F06 son, F07 Mummy, F09 Papa, F10 son, F13 Papa. F04 is hidden behind the paper. Use scripts/lipflap.py and the reel skill's notes when mouths exist.

## Deliver, then stop
out/draft-1.mp4 with the audio, 1080x1920, 30 fps. Check duration, first frame, black or frozen frames, -14 LUFS after mux, and the safe zones. Write render notes to BUILD-NOTES.md.
Report short: what you built, how to rebuild it, what is weak. No commit, push or post.
