---
name: reel-sound
description: Use when designing, sourcing or mixing the background sound of a reel or one scene for @sourabh.anime (ambience, room sound, festival or street layers, foley, SFX, impacts, music cues, ducking, voice perspective, limiter, loudness), or when a mix sounds flat, jumpy, buried, too loud or like a machine.
---

# Sound for a reel

Sound carries the place and the feeling. Every rule came from a mix he heard or a number we measured. Tags: PROVEN =
his words or 2+ mixes; GUESS = one point or research only. His words, filter chains and history: `EVIDENCE.md`.
Research on demand: `docs/research/sound-engineering.md` (perspective, IR, impacts, phone), `sad-emotion-sound.md`.

## Sources and licences (hard rules)

- **ElevenLabs is for voices only.** Never its SFX or music endpoints. PROVEN (Sourabh 2026-09-29, credits)
- SFX: Wikimedia Commons (CC0 / PD / CC BY), Kenney CC0, Freesound **CC0 only** (block CC BY-NC and Sampling+), or
  synthesized with numpy/ffmpeg. Never BigSoundBank (robots.txt), never BBC Sound Effects (non-commercial). PROVEN
- Music: Kevin MacLeod and Scott Buckley (CC BY 4.0); Gemini Lyria in his Chrome, instrumental only (2026-10-02);
  ACE-Step 1.5 (MIT, local). Stable Audio Open is free but NOT open source (Stability Community Licence): only with
  Sourabh's OK. PROVEN (CLAUDE.md)
- Every file's source and licence in the reel's `media/sfx/CREDITS.md`; the music credit is the caption's last line.
  PROVEN (Sourabh 2026-09-30)
- **Check every new SFX with the AST classifier** (`MIT/ast-finetuned-audioset-10-10-0.4593`, cached; `.venv-voice`
  has torch and transformers): keep it only if its top labels match the intent, else search again in plain sound
  words ("steel plate dropped on tile"). No script yet: write a short one when first needed. GUESS (whystorio)

## Order of work

1. Sound starts after the audio approval (voices final), with the storyboard; the director's read (`SCENES.md`)
   already names each scene's place and sound. PROVEN (reel five)
2. **Write a sound sheet per scene** (`video*/<scene>/SOUND.md`) before touching audio:
   - **Place and mode:** where, time of day, light or sad.
   - **Ambience layers:** each layer named (base air, details, far events) with its level under speech.
   - **Spotting list:** every visible cause on screen (pot, door, packet, scooter) gets a sound or a written reason
     for silence, with material and where it is heard from. No SFX without a visible or named cause.
   - **Music cues:** one row each: id, track and file offset, in at (story event), entry, out at, exit, level under
     speech, level in gaps. Silences are cues too.
   - **Perspective per line:** who speaks, where the listener is, which row (below).
3. Mix dialogue first, then key story sounds, music, ambience, the rest. Never fix balance with the limiter. GUESS
4. One cue file per mix version (`music.py` or cue JSON, never edited in place) so any mix can be rebuilt. GUESS
5. Measure, phone-check, fresh reviewer; then Sourabh hears the whole scene or reel, never a sample. PROVEN

## Two modes

- **Light:** comic timing, pops and sticker sounds allowed, playful music low under speech. PROVEN
- **Sad:** no pops, dings, whooshes, sticker sounds or comic music; music stops, room sound, then ONE sad cue held
  through the block; real quiet sounds only (bangles, cloth, a switch); no sound on an emotional face hold. PROVEN
  (part 1 v5 scored 2/10 with comic sounds on sad beats)
- Keep one instrument family across blocks (all piano) so a switch is mood, not world. GUESS

## Hook (first 3 seconds)

- **No music in the hook.** A physical sound (clang, crash, curtain rings), real silence, the character's voice; the
  narrator only after. The biggest hit may get 0.2 to 0.5 s of near silence before it. PROVEN (part 1 v C, part 2)
- He hears the hook alone before it is joined. PROVEN

## Ambience and room sound

- **Never a looped tone or steady hum** (a 2.75 s room-tone loop read as "a mixer or some machine running"). PROVEN
- **Room sound is textured and never repeats:** drifting fan, night air, far crickets, a rare far vehicle, from
  fresh seeded noise or long unlooped files, 25 to 35 dB under speech; out if it reads as a machine. GUESS (on trial
  since 2026-10-07; part 2 sound v3 used it and he said "fine")
- **No digital silence in a designed pause:** the room stays under it. True silence is rationed to one moment per
  reel (the hook stop or the hurt beat). GUESS
- Equal-power crossfade room sound at location changes (0.3 to 1.2 s); pre-lap the next place 0.5 to 1.5 s. GUESS
- **Festival or street place** (reel five shop): layers, each its own file and level, all under speech:
  - base crowd chatter and street air, 18 to 25 dB under speech;
  - far music (pandal garba, a dhol now and then) about 6 dB under the base, filtered as far ("other room" row);
  - events with a cause (scooter horn, rickshaw bell, packet rustle, the shop boy's call) 10 to 15 dB under speech,
    in the gaps, never on a word;
  - at most two similar layers at once (two crowds = one mass), five layers in all.
  - With no music track the festival is the music; when a track enters, the bed drops 3 to 6 dB but never
    disappears. GUESS (planned in reel five `SCENES.md`, not yet heard)

## Dialogue and perspective

- Level every line to the scene's speech loudness first (per take, then per phrase). PROVEN (part 2 S2 v7c and v3:
  phrase spread from up to 8.8 LU down to 2 to 4 LU)
- Perspective per line = level + filter + room. Starting rows (chains in `EVIDENCE.md`): narrator and inner voice dry,
  centre; close 0 dB, room wet 18 to 20 dB under; across the room -4 to -6 dB; off screen -6 to -9; behind a door
  -12 to -18 (wet in the LISTENER's room); another room -15 to -22; phone futz -3. GUESS, tune by ear
- One synthesized IR per location (bedroom RT60 0.4 s, hall 0.7, tiled kitchen 0.6), same wet for every close line
  there; never `aecho` for a room tail (metallic). GUESS (recipe: `make_ir()` in part 2 `sound-v3/build.py`)
- A far shout is a SHOUTED take mixed far, never a calm take turned down. Never gate out breaths in the take. GUESS

## Music

- **One continuous reel-wide music mix;** scene previews are sliced from it, so joins never jump. PROVEN
- **Ducks under speech, rises in gaps:** 15 to 18 dB under speech (20 in the hook and key lines), up to about 8 dB
  under in pauses of 2 s or more; dips just before a word, comes back slowly. PROVEN ("music low when people speak,
  higher when they don't", 2026-10-02)
- **Changes are slow equal-power crossfades** (2.5 to 3 s, qsin) on story changes or phrase ends. A hard stop (20 to
  50 ms fade) only at a story turn: the hook crash, a hurt line, a comic button. PROVEN (2026-10-02, 2026-10-07)
- At most three music blocks plus one silence; never switch inside a sad block; end on a resolved note plus about
  1 s of quiet, not an arbitrary fade. Drop the lead instrument under a key line rather than ducking harder. GUESS
- Pick tracks by ear with him on a listening page, previews over the real voice. PROVEN

## Foley and impacts

- **Hits land on the picture event:** skip the file's pre-roll silence (onset align) and put the transient on the
  event's frame; ambience files start at their start. GUESS (whystorio; our cue times: `scripts/collect_sfx.mjs`)
- Build a dropped object from parts: strike, 2 to 4 bounces (gaps shrinking, each 4 to 6 dB quieter and duller), then
  the room tail. GUESS (part 2 clang, `media/sfx/clang/`)
- Duck music and bed 3 to 6 dB for the 150 ms before a big hit; keep a 1 to 3 kHz body so it reads on a phone. Vary
  repeats (pitch +-1 semitone, level +-2 dB): no identical footsteps. GUESS

## Bus, loudness, checks

- Pre-limiter peak at most 3 dB over the ceiling; tame a loud hit on its own stem, not the bus. PROVEN (v2 shaved
  10 dB and the crash became "one tone"; v3 fixed it)
- Bus limiter 4x oversampled, attack 1 ms, release 150 ms. For a joined master, two-pass `loudnorm` with
  `linear=true`, never single-pass. GUESS
- Target -14 LUFS integrated, true peak -1.5 to -2 dBTP, **measured on the final MP4 after AAC** (Meta publishes no
  figure). GUESS (part 2 v3: -14.0 / -1.8, accepted)
- Before any reviewer: phone-sim and mono fold-down (every word clear, hits still read as their material), speech
  across scene joins within 1 LU, a QA note in `SOUND.md` (LUFS, true peak, worst gain reduction, issues). GUESS

## Scripts (read their headers for flags)

- `scripts/build_mix.py` (whole-reel mix from `timing.json`: voice, ducked music envelope, SFX cues) and
  `scripts/collect_sfx.mjs` (each scene's SFX cues into `sfx-cues.json`).
- Part 2's scene path, the best practice so far, in `projects/everyday-ai-mummy-birthday-2-hi/video-p2/`:
  `phrase_level.py`, `bedpos.py` (pinned bed positions), `s*/music.py`, `s*/mix*.sh`, `join_full_v3.sh`, and
  `sound-v3/` (`build.py`, `room.py`, `measure.py`, `NOTES.md`).

## Keeping this skill alive

- After Sourabh hears a mix and comments: his words and the fix go to `EVIDENCE.md`; a new rule gets one line here.
- A GUESS his ear confirms on a second reel becomes PROVEN; one he rejects is retired in `EVIDENCE.md`.
- Keep this file under ~150 lines; if it grows, split by situation (scene mix, reel-wide join, sourcing) and make
  this file the router.
