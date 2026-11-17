# Brief: Scene 4 sound + video v1 (worker "build4", Opus). Never call the advisor. Do not commit.

Load `reel-sound`, `sound-ambience`, `sound-mix`, `reel-qa`. Read `board/S4-PLAN.md` (updated, the master of timing,
states, text, sound, joins), the Scene 4 section of `board/DETAILS.md`, `LEARNINGS.md` (last two sessions),
`audio/S3/MUSIC.md` + `audio/S3/music.json` (Simple Duet placement; Scene 4 continues it from where S3 ends),
`audio/S3/mix_s3_music.py` (how S3 was mixed) and `anim/S3/build_slideshow_v5.py` + `anim/S3/layers_s3.py` (how a
scene is built: plate space, scene clock, soft layers).
Plates: `board/frames/S0-window-night.png` (night base), `anim/S4/work/day.png`, `dusk.png`,
`board/frames/S0-window-bloom.png` (morning bloom); glass mask `anim/S4/work/glass-mask.png`. The two refs wait for
Sourabh's approval in Studio; build with them now (if he rejects one, only that plate is swapped later).

1. AUDIO `audio/S4/`: the 5 overlapping sounds of the plan (free/CC0 sources only, credits in a CREDITS.md; no
   ElevenLabs), Simple Duet continuing seamlessly from Scene 3's end, the music's own dip under the text. A
   `timing.json` (scene clock, states, events) and `S4-FINAL-music.wav`. Loudness matching Scene 3.
2. VIDEO `anim/S4/build_s4.py` -> `S4-v1.mp4` (+30 fps copy), 24 fps, 1080x1920: the states crossfading as planned,
   the slow push, and the code motion of the plan (clouds only in real sky, the sun patch moving with perspective per
   surface, sky grades behind the grille via the glass mask, the streetlight, the gentle distant-tree sway if planned;
   no wind on cloth, no part warps). The text "Kuch mahine baad" (Baloo 2 700, about 64 px, no box, Latin only, soft in
   and out, readable about 2 s). Put the dissolve handles in: start with a 0.35 s tail-in so the S3-12 > S4 dissolve
   can be made, end with a 0.35 s handle into Scene 5.
3. A join preview `anim/S4/S3S4-join.mp4`: the last 3 s of `anim/S3/S3-slideshow-v4.mp4` dissolving into S4 v1
   (picture + sound), so the join can be judged.
4. Checks (reel-qa, technical part): black/freeze/flicker, loudness, no dropouts, the text readable at phone size,
   every state change smooth, nothing crawling. Report `anim/S4/REPORT-v1.md`. Report in 4 lines, stop.
Mac has 16 GB: render at most one thing at a time.

## UPDATE (Sourabh 2026-11-17): the director's option, the CORNER camera stays (no front-on)
Read `board/S4-CAMERA-OPINION.md` and follow it: the plates are the four corner states (S0-window-night, day.png,
dusk.png, S0-window-bloom). Camera: start on the exact S3-09 frame, ONE constant push to 1.20 over the scene (about
3.3%/s, eased only at the two dissolves), centred near (55%, 40%), so the window ends centred and dominant. Grade the
desk foreground about 15% darker in day and morning (a grade, no warp) so the window is always the brightest thing.
Text screen-fixed just under the window. Check sharpness at 1.20; if soft, upscale the NIGHT base once (geometry
preserving) and redo the relights' registration from it. Update `board/S4-PLAN.md` for this camera. After the audio,
build the VIDEO now (steps 2 to 4 of this brief).
