# Final video: cut by cut, local models test (2026-10-27)

Sourabh: each locked board cut is made final right away (board frame -> final), "the film so far" grows cut by cut.
For now every image step runs on local models only, to see how they perform.

## Split (Sourabh, 2026-10-27, after the local test below)
"Use chatgpt as the main frame, use local model only to animate." ChatGPT draws every main frame; klein 4B makes
mouth sets and in-between poses. The local-only frames are kept in `art/local-test/`.
Reuse from part 1 (Sourabh: "resume all the mouth animation and whatever possible from the insta reel"): the hook
audio `video-v9c/hook/hook.wav` and its lip flap timings `states.json`, the voice takes, the keyed spoon sprite.
Part 1's mouth DRAWINGS were tried on the new ChatGPT faces and ghosted (a second chin line, fit error about 31 vs
about 12 for a clean fit), so mouths are redrawn locally from each new face.

## Option A: the full part 1 hook (Sourabh 2026-10-27)
Order: S1-00 Mummy calls, S1-01 his shout, S1-01a her face drops, S1-01c the spoon slips, S1-01b the new Sourabh in
the doorway, S1-02 and S1-02b the tap, S1-02d the spoon frozen in mid-air. The clang lands only when the pause lifts.
ChatGPT grids (Plus, account qyg7uh8ij): `art/chatgpt/grid-kitchen.png` (S1-00, S1-01a, S1-01c-grip,
S1-01c-release; uploads: part 1 s5k-call, s5k-hurt, hk-grip, hk-release) and `art/chatgpt/grid-room.png` (S1-01,
S1-01b, S1-02, S1-02b; uploads: part 1 s5r-angry, the S1-01 board frame, lead head crop without the collar, fit
ref 39). Panels cut at the gutters, Real-ESRGAN x3 -> 1920x1080 (`*-hd.png`).

## S1-01 local test (2026-10-27, superseded by the ChatGPT frame)
- Voice: the approved part 1 take reused (`part1-10-dimaag.wav`, Beta/Chinku), not re-voiced. `S1-01-full.wav` keeps
  "Jo banana hai bana lo, abhi game chal raha hai!" running under S1-01b, so the tap can freeze him mid-word.
- Frame: FLUX.2 klein 4B edit (Sourabh picked B over FLUX.3 klein) of the pencil board frame + part 1 colour panel
  `s5r-angry.png` as the colour reference, seed 101, 1344x768, then Real-ESRGAN animevideov3 x2 -> 1920x1080
  (`art/S1-01-hd.png`). About 1 min, 10 GB peak.
- Mouths: four klein 4B edits of the face crop (closed, slightly open, open, wide), packed as a grid, then
  `scripts/align_mouths.py cut` (all four lined up at shift 0). States from `scripts/lipflap.py`.
- Clip: `render/S1-01.mp4`, 3.0 s, 6% eased push in toward his face, part 1 game shots (right, low) and soft clicks.
  Built with a test script (PIL frames + ffmpeg), not HyperFrames yet. -18.2 LUFS: the film mix goes to -14 later.
- Weak: the closed mouth (state 0) has fuller, more realistic lips than the cartoon style; the face is close to but not
  exactly the part 1 Beta face.
