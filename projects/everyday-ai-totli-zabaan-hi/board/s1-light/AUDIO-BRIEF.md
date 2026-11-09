# Brief: Scene 1 "light" audio mix (reel eight, short version)

You build the complete audio of the new, shorter Scene 1 of reel eight. Work in `projects/everyday-ai-totli-zabaan-hi/` (call it P). Do not touch any existing file: write only new files, all under `P/audio-s1-light/` (create it). Never git commit.

## Read first
- `P/board/s1-light/DIRECTOR-S1-LIGHT.md` (the shot plan, with the LOCKED section at the end; it wins over the table where they differ).
- `.claude/skills/sound-mix/SKILL.md` and `.claude/skills/sound-ambience/SKILL.md` (skim; follow their level and ducking rules).
- The current Scene 1 mix system: `P/audio-s1-test/cues-S1S2C17M8.json` (cue format, levels, the outside-to-inside crane sweep, fan bed, music settings), its builder `P/audio-s1-test/build_cues_s1s2C17.py`, and the mixer `P/audio-s1-test/mix_s1test.py` (run as it is documented there). Reuse this system: write a builder `P/audio-s1-light/build_cues_L1.py` that loads the C17 cues and changes them, produce `cues-L1.json`, and mix with the existing mixer. If the mixer insists on writing next to its own folder, copy what it needs into `audio-s1-light/` rather than editing originals.

## The voice takes (approved, do not re-voice, do not change their sound)
- b1 `media/voice/hook-v3/picks/beta-1-khana-D1.wav`: "Khana kyun nahi kha rahi ho aap? Dawai bhi khaani hai!"
- m1 `media/voice/hook-v3/picks/mummy-W62c-be-P2d-bai.wav`: "Be.. be.. bai.. bai.."
- b2 `media/voice/hook-v3/picks/beta-2-ab-kya-D1.wav`: "Ab kya chahiye aapko? Kya be-be, kya bol rahi ho? Kuch samajh nahi aa raha!"
- b4 `media/voice/hook-v3/picks/beta-4-button-D1.wav`: "Kuch chahiye toh ye button dabao. Nurse didi aa jayengi."
- Her breath for the flinch: pick the best short sharp intake from `P/audio-s1-s3/picks/mummy-breath-*.wav` (her own voice), or a 0.2 to 0.4 s slice of one.
Paths are relative to P unless they start with media/ (check where media/ lives: P/media or repo root).
DROPPED: b3 (earbud line), the plate scrape, the pill box knock, rattle and clack, the reach rustle, every Scene 2 and Scene 3 sound.

## Timeline (follow the director; measure real take lengths and adjust, keep it natural)
- 0.0 to about 1.8: the crane. Street outside, then the existing glass sweep into the room. b1 onset about 0.15 to 0.2 (his voice muffled through the glass for the first moment, as the C17 sweep already does, then full room).
- After b1: about 1.4 s of quiet (fan only) on her lowered eyes.
- m1 "Be.. be.. bai.. bai..": she pats the bed through it. Pat sounds (reuse `fx-pat-1.wav`, `fx-pat-2.wav` from the C17 foley, varied levels, never identical twice in a row) about every 0.6 to 0.8 s, 3 to 4 pats, starting just before her first sound.
- **The cut-in:** b2 starts INSIDE her second "bai" (as the old Scene 3 cut-in did: he comes in about 0.1 s into her second bai; her voice fades under him over about 0.12 to 0.15 s and stops; her pats stop at his first word).
- b2 plays whole. On or right after "...aa raha!" (end of b2): the flinch: a quick sheet rustle (find one in the existing sfx folders, e.g. `media/sfx/hook-v3/fx-reach-rustle.wav` cut short), a tiny bed creak if one exists, and her short sharp intake of breath. Small, real, no sting, no whoosh.
- About 1 s later b4 "Kuch chahiye toh..."; the button click (find the existing button/press sound in the C17 or earlier S1 foley) on "ye button".
- His exit: NO footsteps. Only the door: reuse the C17 door handling (soft creak of the door pulled wider) or a latch.
- After he is gone: about 3.5 to 4 s of her alone: two slower, weaker pats on the empty bed (the button in her fist, so a softer, duller sound), about 1 s apart.
- **Music:** none under the argument. "In This Moment" (same file and calibration as C17: `media/music/s1s3-c17-in-this-moment.wav`) enters very soft as he goes out / at the lone pats (about 20 s, the director's 20.2 or wherever his exit really lands), 3 s fade in, and is still playing softly at the end (Scene 4 follows; the music carries over, so end with the music at its level, a 1 s fade of everything at the very end is fine for this standalone listen).
- Room: fan bed throughout as in C17; street gone after the glass.
- Target length about 22 to 26 s. Loudness about -15 LUFS integrated like the film, true peak at or below -1 dBTP.

## Checks you run
- Whisper (if available in the repo venvs) or listen-by-analysis: every line intact, b2 really overlaps the second bai, her voice ends cleanly under him.
- No clicks at any edit, no silence holes (fan always there), ebur128 numbers.
- A mono and a phone-speaker check render if the mixer makes them.

## Deliver
1. `P/audio-s1-light/mix-S1-L1.wav` (final, 48 kHz).
2. `P/audio-s1-light/timing-L1.json`: every event with its time in seconds (each voice line start and end, each word onset you can measure for b2 "Kuch samajh", each pat, flinch, button click, door, music entry, end). The picture will be cut to this.
3. Report (your final message): a table of the events and times, the loudness numbers, what you chose and why in short lines, anything you could not do. Plain English, short.
