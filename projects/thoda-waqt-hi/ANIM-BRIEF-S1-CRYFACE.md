# Anim brief: Scene 1 ending, make his quiet cry ALIVE (final shot, S1-08c4q)

Worker agent. Never call the advisor. Do not commit. Load `reel-expression`, `reel-art`, `reel-qa` first. Work in
`anim/S1/cryface/`; images through `scripts/codex_image.py` (ChatGPT image, fresh chat per sheet).

## What Sourabh said (2026-11-16)

The final face is a still picture under his crying: it must feel alive. Suppressed, quiet crying: move whatever parts
of the face a real held-in cry moves. ChatGPT draws several versions of THIS face (the same face, same head) and we
animate between them. And a tear that runs a little: a normal tear, slow, small. Not a tap, not a stream.

## The shot

- Plate: `s1-recut/frames/S1-08c4q.png` (approved; his face from `refs/quiet-cry-master.png`). Bowed head, wet hair
  over both eyes; visible: the clenched mouth and teeth, cheek, chin, one tear line on his cheek, shoulders.
- Time: the final shot runs 32.15 to 39.67 in `anim/S1/S1-motion-v3.mp4` (slow creep); the cut to Scene 2 is 34.67
  (the reel), the rest is the music ring-out of the standalone scene. Audio markers (`audio/S1/timing.json` beats):
  his cry 30.52, exhale 31.4, second catch 33.6. The face must react ON those sounds.
- Scene 2 opens with a match cut on this head (S2-10): the head, hair outline and shoulders must end where they are
  on the plate. Only face parts and a small breath move.

## What moves (held-in cry, he is strong: no wail, no open sob, no big mouth)

Decide the exact states with the `reel-expression` skill; a starting set:
1. Teeth clenched (the plate). 2. Lips pressed shut, chin pushed up and dimpled (fighting it). 3. Lower lip trembling,
lips parted a crack on the catch (33.6). 4. A breath out through the mouth, jaw a touch lower, corners pulled down.
Plus: the jaw muscle tightening; on the catch the shoulders lift a little and drop (a full drawn frame, never a warp
of part of the picture: memory no-part-warps); the nostrils flare a little on the breath in.
- Draw them as EDITS of the plate: head locked, only mouth, chin, jaw, cheek (and the shoulders frame). One sheet of
  states from ChatGPT in one fresh chat (6 to 8 small states max per image, then each state redrawn full size as an
  edit if the sheet is too small). Check every state at full size beside the plate: same face, same skin, no ghost
  mouth, teeth count sane, no smile shape, no symmetric passport pose.
- Timing: hold states (emotion = held frames, memory emotion-held-frames), soft 3 to 4 frame blends between face
  states, the catch faster (2 frames in, slower out). Never a loop that reads as a loop; never still for more than
  about 1 s (the plate's slow creep keeps going).

## The tear

- One tear (from the existing tear line on his cheek): a small bead forms at the lower end, slides slowly down the
  cheek toward the jaw over about 1.2 to 1.8 s, leaving a faint wet trail, and drops from the chin (a tiny drip,
  catching the warm lamp light). Speed like a real tear: slow start, a little faster, a pause, then off the chin.
  Small: a few pixels wide at 1080 wide. One tear in the shot, maybe a second bead starting near the end. Drawn or
  painted as a clean overlay that matches the art (highlight on the upper left, from the lamp).

## Output and stop

- `anim/S1/cryface/`: the state sheet, the full-size states, `states.json` (frame by frame chart), a build script
  that patches the final shot of motion v3 (do NOT touch shot 4: another agent is adding lip sync there; the
  orchestrator merges both into v4).
- A short test: `anim/S1/cryface/S1-end-cry-test.mp4` = 28.5 to 39.67 with the final audio, plus a strip of the face
  area every 2nd frame (`strip.png`) that you looked at in full.
- STOP and report in 3 lines. Also say how long the face is on screen before the cut (34.67) and whether that is
  enough for the cry to read; if not, propose (do not build) a timing change.

## Guard rails from his earlier notes

- The master for this face is `refs/quiet-cry-master.png`: teeth LIGHTLY clenched, lips a little apart, one tear line,
  a drop at the chin. "Too much teeth" was rejected (S1-08c3): no state may show more teeth than the plate.
- He is strong (memory hero-bad-boy-strong): the states show a man fighting it, not breaking open.
