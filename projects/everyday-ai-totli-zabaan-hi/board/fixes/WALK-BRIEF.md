# Brief: Scene 5 hallway walk, make it move with his footsteps (reel eight)

Work in `projects/everyday-ai-totli-zabaan-hi/` (P). Write only new files under `P/build/fix-walk/` and `P/render/fix-walk/`. Never edit existing files, never git commit.

## The problem (Sourabh)
In `P/render/film-FINAL5.mp4`, Scene 5 (about 86 to 98 s; he comes home from the party at 2 AM, blue hallway), we HEAR his footsteps but his picture is a static frame, with only a slow camera drift. It looks wrong.

## What he wants (anime walk grammar)
Anime does not draw every step. It shows one starting frame of the step (the foot), then the camera and the figure move with the body rhythm: the figure gets closer, with a gentle up and down bob on each footfall. Align the movement to the footsteps on the soundtrack:
- On a footfall: a short settle down (a few px), between footfalls a rise; easing, never a jitter; scale grows (he gets closer) step by step, in rhythm, not a constant zoom.
- One foot/step beat: if a frame shows his shoes (N5-03 has full body and shoes), a tight crop on the foot landing, timed on one footfall, can be the "starting frame of the step"; then the move on him.
- The bob moves the WHOLE image (it is a camera/body-rhythm move). Never rotate, skew or warp part of a still (house rule: the room must never shake on its own).
- No new drawings, no video models, no image generation. Only the existing frames, crops and camera.

## Inputs
- Scene 5 builder: `P/build/make_hf_e6.py` (S5 shot list from line ~154: N5-01..N5-08, spaces, crops, keys; run notes at its top; `--s5-only` exists). Frames live where that script loads them (find L('N5-02') etc.).
- Scene 5 audio: find the footstep times in the S5 cue/events json under `P/audio-s4-s5/` (the mix used by FINAL3/FINAL5), or detect onsets in the audio of FINAL5 86 to 98 s.
- `P/render/FINAL5-EDL.md` (cuts C4, C5 removed parts of Scene 5 in FINAL5; map FINAL5 time to the builder time base).
- `.claude/skills/reel-direction/SKILL.md` section on movement, if present; `P/LEARNINGS.md` lines about walks.

## Deliver
1. A re-render of exactly the FINAL5 stretch you change (same frame count, same 1080x1920 30 fps), so it drops into FINAL5 with the audio untouched.
2. `P/render/fix-walk/film-FINAL5-walk.mp4`: FINAL5 with only that stretch replaced (copy FINAL5's audio stream as is).
3. Checks: frame by frame around every footfall (contact sheet PNG), flicker scan (no flash frames), the joins into the shots before and after are invisible, footfall vs bob alignment within 1 frame.
4. Final message: what you did, a table footfall time -> picture beat, the replaced frame range, checks, anything not possible. Short, plain English.
