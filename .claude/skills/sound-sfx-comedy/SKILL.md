---
name: sound-sfx-comedy
description: Use when spotting, choosing, timing or fixing foley, impacts or sound effects in a reel for @sourabh.anime: dropped objects, clangs, pops, sticker sounds, whooshes, transitions, a gag or punchline's sound, comic timing, cartoon vs real sizing, or when a hit lands late, sounds thin on a phone, too real, too scary, or the joke gets lost under sounds.
---

# Foley, SFX and comic timing

Load `reel-sound` first (order of work, sound sheet, two modes). Sad mode overrides everything here (no pops,
whooshes, stings, comic music). Raw evidence: `docs/research/sound-learning/notes-animation-comedy.md`.

## Real recordings, not synthesized hits

- Click- or impulse-built synthesized sounds (curtain rings, dandiya sticks, rattles) read as "something clicking" and
  get noticed: use a real CC0/PD recording, AST-classified, or leave the sound out. PROVEN (Sourabh 2026-10-12, reel
  five S1 draft 4)

## How much to sound

- No visible cause, no sound: an action we never see (a curtain cut from closed to open) gets no sound. PROVEN
  (Sourabh 2026-10-12, reel five S1 curtain)
- Every visible cause gets a sound or a written reason for silence; for still panels a cut, pose swap, sticker pop or prop appearing counts as a movement. GUESS (NhKTP5_LfU8 03:15, 03:31)
- But the joke line and the punch pose are cleared: under them every other sound and the comic music drop out. GUESS (sbUrWuyJ43Q 06:17)
- A punchline pause gets nothing. PROVEN (Sourabh 2026-10-12)
- One funny thing per beat: no funny SFX on a funny line or a funny face; move one to its own beat. GUESS (sbUrWuyJ43Q 14:01, 18:32)
- Sound can say what the picture only hints (a tiny "shing", a small yelp under a covering hand). GUESS (sbUrWuyJ43Q 03:02, 19:16)
- Causeless comic cues (a character motif, a re-entry sting, a voice given to an object): light mode only, at most one per reel, to test. GUESS (sbUrWuyJ43Q 02:55, 14:30, 19:33)

## Comic timing

- Music cuts hard the instant a character does something he should not; the stop is the joke. PROVEN (Sourabh 2026-10-07 hard stops at story turns; sbUrWuyJ43Q 15:49)
- Stretch the sound that carries the joke (a squeak made much longer became the punch). GUESS (sbUrWuyJ43Q 11:17)
- A callback repeats the exact same cue so the repeat reads. GUESS (sbUrWuyJ43Q 12:00)
- Silence only lands after energy: build sound so there is something to remove. GUESS (r3dmywRy3ns 52:56, 54:26)
- End on the biggest laugh; the button sound before the narrator's ask stays short. GUESS (sbUrWuyJ43Q 21:46)

## Hits and foley

- Hits land on the picture event: skip the file's pre-roll silence (onset align), transient on the event frame. GUESS (whystorio; cue times `scripts/collect_sfx.mjs`)
- A dropped object is built from parts: strike, 2 to 4 bounces (gaps shrinking, each 4 to 6 dB quieter and duller), then the room tail. GUESS (part 2 clang, `media/sfx/clang/`)
- Duck music and bed 3 to 6 dB for the 150 ms before a big hit. GUESS (part 2 v3 S6 clang)
- Tame a loud hit on its own stem, never on the bus (v2 shaved 10 dB on the bus and the crash became "one tone"). PROVEN (part 2 v2 vs v3)
- Keep a 1 to 3 kHz body on every hit so it reads on a phone. GUESS (sound-engineering.md)
- Low hits (dhol, thud): add a parallel saturated copy (about 25% blend) so a phone plays the harmonics; check it does not boom on headphones. GUESS (7q1PeGsmhn8 00:21, 03:41)
- Short hits may be loud; sustained sounds (engine, drone, rumble) stay low, they tire the ear. GUESS (uB6niANrvEo 44:23)
- Vary repeats (pitch +-1 semitone, level +-2 dB): no identical footsteps. GUESS
- Layers into one impact each own a band: low boom, sharp mid hit, long noisy tail. GUESS (r3dmywRy3ns 54:45)

## Cartoon vs real: real WHERE, cartoon WHAT

- Space is real: distance, side and room follow the camera; a sound 10 m away never sounds next to us. GUESS (VK2tsL4tQKo 01:28, 02:47)
- Size, weight and softness follow the drawing, not the real object. GUESS (NhKTP5_LfU8 00:45, 01:32)
- Mouth and mess sounds (eating, slurps, splats) go a step wetter and bigger; footsteps are played up. GUESS (NhKTP5_LfU8 05:45, 07:31)
- One layer carries each quality: never double wetness or crowd in two layers. GUESS (NhKTP5_LfU8 05:39)
- Family audience: cute, not scary; use only the onset and body of a heavy impact and drop its tail when the full one is too heavy. GUESS (4cbE9RPHJh8 02:36, 05:46)

## Transitions (light mode only)

- A whoosh only under a real camera move or fast pan, never on a plain cut. GUESS (sbUrWuyJ43Q 06:46, 10:17)
- Into a hit: two whooshes of different lengths (one short, one long). GUESS (r3dmywRy3ns 62:26)
- Never whooshes, pops or stings in sad mode. PROVEN (part 1 v5 scored 2/10)
