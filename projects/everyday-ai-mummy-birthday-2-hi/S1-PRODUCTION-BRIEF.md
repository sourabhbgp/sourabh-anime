# Part 2, scene 1: production brief (visuals), 2026-10-05

You produce the VISUALS of part 2 scene 1, end to end, to a finished scene MP4 that a fresh reviewer scores 8.5 or
more. Sourabh sees nothing until then; you report to Claude (the director in chat), not to Sourabh.

## What is fixed (approved by Sourabh, do not change)

- Script: `projects/everyday-ai-mummy-birthday-2-hi/script-roman.txt`, section S1 (every SEE note). Frame 0 is the
  close-up of her phone: the class 2 photo (`brand/characters/beta-class2-photo.png`) behind our own incoming-call UI
  "Neha", on speaker; Neha's voice starts at about 0.2 s. "Part 2" pill and "Mummy ka birthday, 11:06 pm" in the first
  second. Then her in bed (continuing part 1's last image of her, `projects/everyday-ai-mummy-birthday-hi/media/art/
  s6a-bed-sad-hd.png`: lavender cotton nightie, long braid, dark bedroom), she sits up and answers on speaker; the three
  part 1 cuts (twirl he never looks up at; him shouting at the door; her hand letting go of the spoon); the rest of the
  call; smile drops, phone face down on the pillow; hard cut to the dark hall, Sourabh outside her door, hand raised to
  knock, frozen, the hand comes down.
- Audio: `projects/everyday-ai-mummy-birthday-2-hi/media/voice/s1/approved/s1-audio.mp3` (take 7, about 26.9 s,
  includes the muffled part 1 shout at about 9.96 s), beats and word times in `approved/beats/` (timing.json). The
  picture is cut to this audio. Do not re-record.

## How part 1 was built (reuse everything; read these first)

- `projects/everyday-ai-mummy-birthday-hi/video-v8/SCENE-BRIEF.md` (the builder brief: hard rules, the class 2 photo,
  ducking, steps) and the part 1 scenes in `video-v8/s1..s8/` and `video/compositions/` (HyperFrames).
- `.claude/skills/reel/SKILL.md` (steps 5 to 9, framing gate, anatomy check, lip flap) and
  `projects/everyday-ai-mummy-birthday-hi/LEARNINGS.md` (every lesson from part 1).
- Art: `projects/everyday-ai-mummy-birthday-hi/media/art/ART-MAP.md` (which panel is what, the art chats), character
  sheets in `brand/characters/`, part 1 art in `projects/everyday-ai-mummy-birthday-hi/media/art/` (REUSE the part 1
  panels for the three cuts and her bed shot; make new panels only for what part 1 does not have).
- Sad mode research: `docs/research/sad-emotion-visuals.md`, `sad-emotion-sound.md`, `emotional-shorts-pacing.md`.

## Roles (run them as separate agents where you can; fresh eyes for every review)

1. **Director:** a short shot list for S1 (`projects/everyday-ai-mummy-birthday-2-hi/video-p2/s1/STORYBOARD.md`): each
   shot with start and end time on the approved audio, panel, camera move, text, sound cue. Sad/quiet mode (no pops,
   no comic sounds, no bouncy easing); every shot moves; no panel over about 4 s of lines; frame 0 carries text.
2. **Art:** new panels in ChatGPT image in Sourabh's Chrome (his account; a FRESH art chat per batch, upload the
   sheets; 2x2 grids of four 9:16 panels; crop, `scripts/upscale_art.sh`; record every panel in a new
   `projects/everyday-ai-mummy-birthday-2-hi/media/art/ART-MAP.md`). Likely new: her sitting up in bed on speaker
   (talking panels, lip flap), her face as the smile drops, phone face down on the pillow, the dark hall with him at
   her door (hand up, hand down: two drawn poses, never a warp). Same night lighting as part 1's s6a panels. Time cap:
   3 tries per image. You are the only Chrome user while you work.
3. **Builder:** HyperFrames composition for S1 in `video-p2/s1/` (copy part 1's structure and helpers), lip flap on
   every talking shot (`scripts/align_mouths.py`, `scripts/lipflap.py`), our own call UI and lock screen in HTML,
   a temporary music bed is NOT needed (no music in S1: fan and clock only, plus the phone buzz and the call tones).
4. **Reviewer (fresh agent each round, no context beyond the rules):** scores the rendered scene 1 to 10, harsh; full
   size face and hand crops (ears, fingers, phone grip: the screen faces the holder unless it is our close-up),
   framing (characters at most about half the frame; camera scale at or under 1.10, `scripts/check_framing.py`),
   background stability (no warped parts), safe zones, sync of every line to the right face. Fix and re-review until
   8.5 or more (at most 3 rounds, then report what blocks it).

## Hard rules (summary)

No tears drawn (sadness in eyes, brows, mouth only). Characters about half the frame, room always visible. No third
party UI or logos (our own phone UI). Everything moves. Latin text only on screen. No em-dashes. Continuity: her
lavender nightie and braid; his part 1 clothes and headphones (near cup ON the ear). Neha is voice only (no face).

## Deliver (then stop and report in under 10 lines)

`video-p2/s1/render/s1.mp4`, a contact sheet of key frames, the reviewer's final score and notes, the list of new art,
and anything you need Claude or Sourabh to decide. Do not post, do not message anyone, do not touch other scenes.
