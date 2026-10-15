---
name: reel-sound
description: Use when designing, sourcing or mixing the background sound of a reel or one scene for @sourabh.anime (ambience, room sound, festival or street layers, foley, SFX, impacts, music cues, ducking, voice perspective, limiter, loudness), or when a mix sounds flat, jumpy, buried, too loud or like a machine.
---

# Sound for a reel (router)

Sound carries the place and the feeling. This file holds the order of work, sources, the sound sheet and the two
modes; the situation rules live in three sub-skills. Each rule: one line, a source, PROVEN (his words, our tested
mixes, 2+ reels) or GUESS (one point or research only). Our tests and Sourabh's words win over videos; a video rule
that conflicts stays as an If/Do row or a GUESS "to test". Raw evidence: `EVIDENCE.md`; research notes:
`docs/research/sound-learning/notes-*.md`, `docs/research/sound-engineering.md`, `sad-emotion-sound.md`.

## Which skill to load

| Situation | Load |
|---|---|
| Backgrounds, room sound, a street or festival heard from inside, cuts between places, what may sit in a pause | **sound-ambience** |
| Foley, impacts, how much to sound, comic timing, whooshes, cartoon vs real | **sound-sfx-comedy** |
| Voice levels and perspective, music cues and ducking, gap rises, phone check, loudness, `build_mix.py` | **sound-mix** |

A full scene pass needs all three, in the order of work below.

## Sources and licences (hard rules)

- ElevenLabs is for voices only, never its SFX or music endpoints. PROVEN (Sourabh 2026-09-29)
- SFX: Wikimedia Commons (CC0, PD, CC BY), Kenney CC0, Freesound CC0 only, or synthesized; never BigSoundBank (robots.txt) or BBC SFX (non-commercial). PROVEN (Sourabh 2026-09-29)
- Music: Kevin MacLeod, Scott Buckley (CC BY 4.0); Gemini Lyria in his Chrome, instrumental only; ACE-Step 1.5 (MIT). Stable Audio Open only with his OK (not open source). PROVEN (CLAUDE.md, 2026-10-02)
- Every file's source and licence in the reel's `media/sfx/CREDITS.md`; the music credit is the caption's last line. PROVEN (Sourabh 2026-09-30)
- Check every new SFX with the AST classifier (`MIT/ast-finetuned-audioset-10-10-0.4593`, in `.venv-voice`); keep it only if its top labels match. GUESS (whystorio)
- Search what the exact place really sounds like (Indian market at Navratri: two-wheelers, rickshaw bells, shop calls; no sirens or western horns). GUESS (4cGCL4KVXhA 09:56, 25:08)

## Order of work

1. Sound starts after the audio approval (voices final), with the storyboard; `SCENES.md` names each place. PROVEN (reel five)
2. Write the sound sheet per scene (below) before touching audio. PROVEN (reel five)
3. Mix dialogue first, then key story sounds, music, ambience, the rest; never fix balance with the limiter. GUESS (uB6niANrvEo 24:22; one editor does SFX first, sbUrWuyJ43Q 08:45, to test)
4. One cue file per mix version (`music.py` or cue JSON, never edited in place) so any mix rebuilds. GUESS (whystorio)
5. Measure, phone check, fresh reviewer; then Sourabh hears the whole scene or reel, never a sample. PROVEN (CLAUDE.md)

## The sound sheet (`video*/<scene>/SOUND.md`)

- **Place and mode:** where, time of day, light or sad; is the front open, closed, a window.
- **Layers:** each named with its job (tone bed, interesting mono, wide human, nature, far music) and level under speech. GUESS (GHlnEhnvXQc 50:13)
- **Spotting list:** every visible cause (pot, door, packet, cut, pose swap, sticker pop) gets a sound or a written reason for silence. PROVEN (reel five) + GUESS (NhKTP5_LfU8 03:31 for cuts and pops)
- **Cleared beats:** mark each punchline, punchline pause and story-turn pause: nothing new enters there. PROVEN for punchlines (Sourabh 2026-10-12); GUESS for story turns (4cGCL4KVXhA 28:12)
- **Music cues:** one row each: id, track and offset, in at, entry, out at, exit, under speech, in gaps; silences are cues. PROVEN (part 2)
- **Perspective per line:** who speaks, where the listener is, which row (sound-mix).
- **QA note** after the mix: LUFS, true peak, worst gain reduction, issues. GUESS

## Two modes

- **Light:** comic timing, pops and sticker sounds allowed, playful music low under speech. PROVEN (reels 2, 3)
- **Sad:** no pops, dings, whooshes, sticker sounds or comic music; music stops, room sound, then ONE sad cue held; real quiet sounds only; nothing on an emotional face hold. PROVEN (part 1 v5 scored 2/10)
- Sad plays close and dry, comedy can play wider and roomier ("tragedy is a close-up, comedy a long shot"). GUESS (VK2tsL4tQKo 05:00)
- One instrument family across blocks (all piano) so a switch is mood, not world. GUESS

## Hook (first 3 seconds)

- No music in the hook: a physical sound, real silence, the character's voice; the narrator only after. PROVEN (part 1 v C, part 2)
- The biggest hit may get 0.2 to 0.5 s of near silence before it. PROVEN (part 1 v C)
- He hears the hook alone before it is joined. PROVEN (Sourabh 2026-10-03)

## Keeping these skills alive

- After Sourabh hears a mix: his words and the fix go to `EVIDENCE.md`; a new rule gets one line in the right sub-skill.
- A GUESS his ear confirms on a second reel becomes PROVEN; one he rejects is retired in `EVIDENCE.md`.
- Raw evidence stays in the notes; skill files hold only rules. Any sub-skill past ~150 lines splits again by situation.
