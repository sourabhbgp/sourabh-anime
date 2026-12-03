---
name: sound-mix
description: Use when mixing a reel scene or the whole reel for @sourabh.anime: voice leveling and perspective (close, across the room, off screen, behind a door, phone), music cues, ducking under speech, rises in gaps, crossfades and hard stops, bus limiter, loudness targets, phone and mono checks, joining scenes, or running or fixing scripts/build_mix.py; also when a voice is buried, music pumps or jumps, a crash sounds like one tone, or the reel is too quiet or too loud.
---

# Mixing: voices, music, loudness, phone

Load `reel-sound` first. Filter chains, ffmpeg recipes and measured numbers: `../reel-sound/EVIDENCE.md` (C, B).
Raw evidence: `docs/research/sound-learning/notes-mixing-phone.md`.

## Dialogue first

- Level every line to the scene's speech loudness first (per take, then per phrase); phrase spread 2 to 4 LU. PROVEN (part 2 S2 v7c and v3: 8.8 LU down to 2 to 4)
- Whispers and mumbles are the lines people miss: lift them to the scene level, not left at performance level. GUESS (uB6niANrvEo 25:21)
- Do not over-clean voices: no blanket de-click or de-ess, light compression only (about 3 dB). GUESS (uB6niANrvEo 26:22, 39:00)
- Never cut 500 Hz from voices by reflex; intelligibility lives in about 100 Hz to 2 kHz, clarity above. GUESS (uB6niANrvEo 38:00)
- Never gate out breaths in a take. GUESS

## Perspective per line

- Perspective = level + filter + room; every voice at one level in every room "sounds so fake". GUESS (VK2tsL4tQKo 03:31)
- Starting rows (chains in EVIDENCE C): narrator and inner voice dry centre; close 0 dB, room wet 18 to 20 under; across the room -4 to -6; off screen -6 to -9; behind a door -12 to -18 (wet in the LISTENER's room; v3 used -10); another room -15 to -22; phone -3. GUESS, tune by ear (part 2 v3)
- One synthesized IR per location (bedroom RT60 0.4 s, hall 0.7, tiled kitchen 0.6), the same small wet on every close line there; never `aecho` (metallic). GUESS (part 2 v3 `make_ir()`; XBsPONPk0LY 45:08)
- A far shout is a SHOUTED take mixed far, never a calm take turned down. GUESS

## Music

- One continuous reel-wide music mix; scene previews are sliced from it, so joins never jump. PROVEN (Sourabh 2026-10-02)
- 15 to 18 dB under speech (20 in the hook and key lines), up to about 8 dB under in pauses of 2 s or more. PROVEN (Sourabh 2026-10-02 "low when people speak, higher when they don't")
- If a short gap (2 to 3 s) rise reads as pumping, cap it at 4 to 6 dB. GUESS, to test (uB6niANrvEo 43:01)
- Duck timing, If/Do: soft piano bed and a dip under 6 dB: dip just before the word (current). GUESS (our mixes)
- Duck timing, If/Do: dense or rhythmic track, or a dip over 6 dB: start the dip on the first syllable, 100 to 300 ms in, so the move is not heard. GUESS, to test on one scene (uB6niANrvEo 43:01, 43:40)
- Come back slowly after a line; our drawn envelope from `timing.json` is a ride, keep it over sidechain, shaped per line. GUESS (uB6niANrvEo 42:20)
- Carve a 2 to 3 dB wide dip around 1 to 4 kHz in music and festival beds under speech. GUESS (lB0F6nO1Heo 06:20 carves 100 to 500 Hz; the higher band is our phone reasoning)
- Drop the lead instrument under a key line rather than ducking harder. GUESS
- Changes are slow equal-power crossfades (2.5 to 3 s, qsin) on story changes or phrase ends. PROVEN (Sourabh 2026-10-02)
- A hard stop (20 to 50 ms fade) only at a story turn: the hook crash, a hurt line, a comic button. PROVEN (Sourabh 2026-10-07)
- At most three music blocks plus one silence; never switch inside a sad block; end on a resolved note plus about 1 s of quiet. GUESS
- Cut music just before a downbeat after a full phrase (bar = 240/BPM s). GUESS
- Build the music as ONE file of the reel's exact length, rebuilt when the length changes, or `build_mix.py` loops it. PROVEN (fridge remake)
- Pick tracks by ear with him on a listening page, previews over the real voice. PROVEN (reel four)
- **Sad reels: one continuous bed, louder in the gaps** (reel six: a spotted in-and-out score felt off). At the climax
  release the tension layer and let the melody ring one note out over the silence; a hard music cut there felt odd.
- **Sad music starts at the first helpless beat** (the struggle), not later, then builds scene by scene to the cry.
  A climax "explosion" means emotionally open and intimate, never drums, percussion or an orchestra hit. In gaps it sat
  10 to 13 dB under speech level and stayed audible. PROVEN (reel eight, 2026-11-05 to 11-09)
- **Music must sit over the room bed where it should be heard:** measure the music stem against the bed stem in the
  300 Hz to 4 kHz band, not the full mix. Reel eight's Scene 1 music sat 0 to 10 dB under the fan bed for 10 s and
  entered for the viewer 10 s late (`projects/everyday-ai-totli-zabaan-hi/render/new1-qa/SOUND-QA.md` issue 1). PROVEN
- **Never two musics overlapping at a scene join:** the same track may run through a dip; a new track waits until the
  old one has faded out in the dip, then a beat of room tone, then the next. PROVEN (Sourabh, reel eight 2026-11-09)

- **Music never drops** (Sourabh 2026-12-02, reel 13: "lower it, but never drop it, else it looks broken"): between
  scenes, at transitions, white flashes and held beats it stays within about 8 to 10 dB of its running level, slow ramps.
  A track's own rests (a quiet bar under a key line) count as drops: bridge each with a held copy of the chord before
  it (averaged spectrum, soft pad, 3 dB under, crossfaded in under the decay and out under the next chord;
  `projects/reel13-story-copy/sound/half1/build_half1.py`). Check: a dip table of the music stem in 1 s windows vs its
  10 s running median, no dip over 6 dB except planned ones. PROVEN (reel 13, worst dip 4.5 dB)

## Bus and loudness

- Pre-limiter peak at most 3 dB over the ceiling; tame loud hits on their stems. PROVEN (part 2 v2 vs v3)
- Optional glue compressor before the limiter (about 2:1, slow attack, 100 ms release, at most 2 to 3 dB reduction) so the limiter only catches peaks. GUESS (uB6niANrvEo 35:02)
- Bus limiter 4x oversampled, attack 1 ms, release 150 ms; for a joined master, two-pass `loudnorm` with `linear=true`. GUESS (whystorio; part 2 v3)
- Target -14 LUFS integrated, true peak -1.5 to -2 dBTP, measured on the final MP4 after AAC. PROVEN, once (part 2 v3 -14.0 / -1.8 accepted); a mixer's web target is -16, keep ours (uB6niANrvEo 47:40)
- No 3 s window louder than about -10 LUFS short-term; too dynamic makes viewers ride the volume. GUESS (uB6niANrvEo 30:40, 45:21)
- Speech across scene joins within 1 LU. GUESS

## Replacing one line

- Lock each speaker's gain and the music reference to the approved version, so a new take changes only its own line;
  every hard-coded time after it shifts by the length difference (reel five v6.6 to v6.7). GUESS

## Checks before any reviewer

- Phone sim and mono fold-down (EVIDENCE C chain): every word clear, hits still read as their material. GUESS
- One real-phone pass with a fan or room noise on, before Sourabh hears it: what gets lost, what pokes out. GUESS (uB6niANrvEo 32:02)
- Judge relative level on speakers or the phone, not headphones. GUESS (uB6niANrvEo 64:01)
- Check on the tiny speaker, then on full range: never crank bass until the phone plays it. GUESS (7q1PeGsmhn8 04:41)

## Scripts

- `scripts/build_mix.py` (whole-reel mix from `timing.json`: voice, ducked music envelope, SFX cues) and `scripts/collect_sfx.mjs` (scene SFX cues into `sfx-cues.json`).
- Part 2's scene path, best so far, in `projects/everyday-ai-mummy-birthday-2-hi/video-p2/`: `phrase_level.py`, `bedpos.py`, `s*/music.py`, `s*/mix*.sh`, `join_full_v3.sh`, `sound-v3/`.
- `build_mix.py` known flaws, fix when next touched (`docs/PIPELINE.md`): docstring says 20 / 13 / 10 dB under but constants are -15 / -12 / -9; limiter `limit=0.84`, default 5 ms / 50 ms, no oversampling; single-pass `loudnorm` on the joined voice; a music file within 1 s of the reel plays as is, anything else is trimmed and looped.
