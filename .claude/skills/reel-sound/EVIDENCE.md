# Sound evidence log (reel-sound)

Raw evidence behind the rules in `reel-sound` and its sub-skills (`sound-ambience`, `sound-sfx-comedy`,
`sound-mix`): Sourabh's words, measured numbers, filter chains, and retired rules. Read on
demand. Tags: PROVEN = his words or 2+ mixes; GUESS = one point or research; OBSOLETE = overturned.
Full research with sources: `docs/research/sound-engineering.md` (2026-10-07), `docs/research/sad-emotion-sound.md`
(2026-10-02). The uninstalled draft `docs/research/sound-skill-draft.md` was folded into this skill on 2026-10-12 and
deleted (git history keeps it).

Changelog:
- 2026-10-12: folded the whystorio sound skill (section E) and the draft into SKILL.md.
- 2026-10-12: research 2026-10-12 merged (caption study of 14 videos: `docs/research/sound-learning/notes-ambience.md`,
  `notes-animation-comedy.md`, `notes-mixing-phone.md`); skill split into a router plus three sub-skills; conflicts in G.

## A. Sourabh's words (newest last)

- 2026-09-29: ElevenLabs credits are for voices only; SFX and music from free sources. BigSoundBank's robots.txt
  forbids automated audio downloads.
- 2026-09-30: music credit in the caption, last line ("if everyone is writing it in caption we should follow it").
- 2026-10-02, reel four S1: "background music sounds like a mixer or some machine running, small noises". Cause: a
  2.75 s room-tone file looped under the scene. Rule: no looped tone or hum.
- 2026-10-02, reel four: "music transitions must be smooth so people don't even notice; otherwise attention goes to
  the music change instead of the emotion"; "music low when people speak, higher when they don't". Rule: one
  reel-wide mix, 2.5 to 3 s qsin crossfades, 15 to 18 dB under speech, about 8 dB under in gaps.
- 2026-10-02: part 1 v5 rated 2/10: comic bed ("Bumbly March"), pops, sparkles, coin sounds, dings and a drip on a
  tear inside the sad beats. Rule: two modes.
- 2026-10-03: part 1 version C hook (his idea): call cut by his shout, spoon slips and clangs, silence, rewind, 1 s
  pause, then the narrator. No music. He asked for more silence than the first cut.
- 2026-10-07: agreed to TRY a varied, never-looping room sound 25 to 35 dB under speech; hard music stops only at
  story turns (hook crash, hurt line, comic button), everything else crossfades.
- 2026-10-07: part 2 sound pass v3 (`video-p2/sound-v3/NOTES.md`, room trial in, two hard stops kept): "fine".
- 2026-10-12, reel five shop: inside the shop during dialogue, no street hits (horns, engines, bells) under or between
  lines unless their source is seen; a punchline pause gets nothing. Lessons are general, for every reel.

## B. Measured (part 2 sound v3, 2026-10-07)

- Final MP4 after AAC: -14.0 LUFS, true peak -1.8 dBTP, LRA 12 LU.
- Bus limiter: pre-limiter peak +7.98 dBFS (10.3 dB over the ceiling) in v2, which turned the clang into "one tone";
  v3 +1.01 dBFS (3.0 dB over -2.0). Windows with more than 6 dB gain reduction: 25 to 0.
- Per-group phrase spread (max minus min LUFS), v2 to v3: S4 thought 8.8 to 2.0; S5 whisper 7.1 to 2.5; S7 talk 7.5
  to 4.0.
- Door line: draft row says -12 to -18 dB; v3 used -10 because the phone band strips most of what a 2 kHz low-pass
  leaves. v2's door used `aecho`, which sounded metallic.
- Hook clang 4.3 dB over the ceiling in v2, turned down 1 dB plus a 4 dB music suck-out 150 ms before the S6 clang.

## C. Reference chains (starting points, tune by ear)

Perspective rows (levels relative to the scene's normal speech; the voice is the mono beat wav before the mix):

| Row | Level | Chain | Room wet (dB under dry) |
|---|---|---|---|
| inner voice | 0 | `highpass=f=80,bass=g=1.5:f=220:t=s:w=0.8` | dry |
| narrator | 0 | `highpass=f=80` | dry, centre |
| close | 0 | `highpass=f=80` | 18 to 20 |
| across the room | -4 to -6 | `highpass=f=120` | 11 to 13 |
| off screen | -6 to -9 | `highpass=f=150,lowpass=f=6000:p=2` | 8 to 10 |
| behind a door | -12 to -18 | `highpass=f=250:p=2,lowpass=f=2000:p=2` | 12, listener's room |
| another room | -15 to -22 | `highpass=f=300:p=2,lowpass=f=1200:p=2` | 5 to 8 |
| phone | -3 | `highpass=f=300:p=2,lowpass=f=3400:p=2,asoftclip=type=tanh:threshold=0.5` | then room 15 |

- Room wet: `[0:a]asplit[d][w];[w][1:a]afir=irnorm=2[wet];[d][wet]amix=inputs=2:weights='1 0.1':normalize=0`.
  `irnorm=2` is required (the default puts the wet 30 dB under dry). Weight = 10^((-7 - X)/20) for wet X dB under dry
  (0.05 = -19, 0.1 = -13, 0.2 = -7). Verify by rendering the wet path alone and measuring with `ebur128`.
- IR synthesis: `make_ir()` in `projects/everyday-ai-mummy-birthday-2-hi/video-p2/sound-v3/build.py` (exponential
  noise decaying 60 dB over RT60, 5 to 8 ms pre-delay, early taps at 7, 11, 17, 23 ms).
- A door opening mid-line: render muffled and close versions, crossfade 0.15 to 0.3 s on the door frame.
- Bus limiter: `aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000`
  (0.8035 = -1.9 dBFS). Trim its 1 ms lookahead so audio stays sample-exact on the picture.
- Pre-limiter peak: `ffmpeg -i pre.wav -af astats=measure_overall=Peak_level:measure_perchannel=0 -f null -`.
- FX stem shaping: `acompressor=threshold=-18dB:ratio=2:attack=10:release=120`; one spike:
  `asoftclip=type=tanh:threshold=0.7`; an impact that vanishes on phones: `aexciter=amount=1:drive=4:blend=0:freq=2500`.
- Crossfade: `acrossfade=d=3:c1=qsin:c2=qsin`. Hard stop without a click: `afade=t=out:st=T:d=0.03`.
- Two-pass loudnorm: pass 1 `loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json`, pass 2 the same plus `measured_I`,
  `measured_TP`, `measured_LRA`, `measured_thresh`, `offset` and `linear=true`; add `-ar 48000` (loudnorm upsamples).
- Final measure: `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -`.
- Phone sim: `pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4`.

Music cue sheet format (one row per cue in `SOUND.md`; example from the draft):

| Cue | Track, file offset | In at | Entry | Out at | Exit | Under speech | In gaps |
|---|---|---|---|---|---|---|---|
| M01 | Hand Trolley @0:00 | story starts after hook | fade 1.5 s | hurt line | hard stop 30 ms | -18 dB | -8 dB |
| S01 | silence | hurt line | | +1.5 s | | | |
| M02 | Heartbreaking @0:12 | after the silence | fade 2 s | apology | xfade 3 s qsin | -16 dB | -7 dB |

Cut music just before a downbeat after a full phrase (bar = 240/BPM s); beatless pads get a 0.5 s crossfade at an edit.

## D. Symptom to fix

| Symptom | Fix |
|---|---|
| Crash sounds like one tone | Pre-limiter peak too high: lower or compress the FX stem; limiter release 150 ms, oversampled |
| Voice buried | Lower the music or drop its lead under speech; do not raise the master |
| Off-screen voice sounds pasted on | Listener-room IR and lower direct level; a low-pass alone is not enough |
| Room feels dead | Small real sounds and a textured unlooped bed, not a hum |
| Street hit distracts in a talk scene | Remove it unless its source is seen; never in a punchline pause |
| Shop sounds closed | Open front: lowpass 4 to 8 kHz only, not a heavy muffle |
| Joke gets lost | Clear the punch beat: drop other SFX, pops and comic music under it |
| Room sounds like a machine | It is looping or steady: remove it; rebuild from real unlooped recordings with drift (seeded noise only as faint glue) |
| Music change feels jumpy | Move it to a story change or phrase end; 3 s qsin crossfade or a pre-lap |
| Impact has no weight | Pre-hit duck, strike plus body plus tail, keep a 1 to 3 kHz body |
| Music pumps | Slower release (0.7 to 1 s) or a drawn envelope |
| Level step at a scene join | One reel-wide music mix; pinned bed positions (`bedpos.py`); no fade at a scene's end |

## E. Taken from whystorio (Sourabh's other project), 2026-10-12

Sources: `/Users/sourabh/Desktop/whystorio/.claude/skills/sound-artist/SKILL.md`, `pipeline/audio/mix_phase.py`,
`research/notes/pipeline_music_and_sound.md`.

- Taken: AST classifier check per SFX (catches a wrong or mislabelled file before it reaches a mix); onset-aligned hits
  (a file's pre-roll silence otherwise makes the hit land late); no digital silence in designed pauses (reads as a
  dropout); a cue file per mix version (reproducible mixes); two-pass `loudnorm` with `linear=true` and `-ar 48000`;
  -14 LUFS with true peak checked after AAC; the licence facts: ACE-Step 1.5 MIT, Stable Audio Open on the Stability
  Community Licence (not open source), Freesound CC0 only, BBC SFX non-commercial.
- Left out: Stable Audio and audio.cpp as tools (licence; needs his OK); the M&E stem for dub tracks (no dubs here);
  full-video concat recipe (we have `join_full_v3.sh`); Content ID and monetization tables (Instagram only, YouTube
  paused); Sonniss, YouTube Audio Library, Pixabay, Zapsplat (not CC0 or own licences); `sidechaincompress` ducking
  (our word-timing envelope is drawn automation, which research prefers for choppy speech); "hits 3 dB under the
  voice" and the 17 dB / +6 dB duck (Sourabh's own numbers win); the John Law palette (another channel's brand).

## F. Open issues and retired rules

- `scripts/build_mix.py`: the docstring says 20 / 13 / 10 dB under; the constants are `SPEECH, PAUSE, EDGE = -15,
  -12, -9`. Its limiter is `alimiter=limit=0.84` with default 5 ms attack / 50 ms release, no oversampling, and it
  runs single-pass `loudnorm` on the joined voice. Fix when the pipeline is next touched (`docs/PIPELINE.md`).
- OBSOLETE: "never a hard stop" (memory smooth-music, 2026-10-02; reel skill "Reel four lessons"): superseded
  2026-10-07, hard stops allowed at story turns only.
- OBSOLETE: "never any room bed" (memory no-hum-beds, 2026-10-02): narrowed 2026-10-07 to no loop and no steady tone;
  a varied room sound is on trial.
- OBSOLETE: "no sound on a tear" (draft): (the no-tears rule was retired 2026-11-14); read as no sound on an emotional
  face hold.
- `build_mix.py` `prepare_music`: a music file within 1 s of the reel's length plays once as it is (no trim, no
  loop); anything else is silence-trimmed and looped with 3 s qsin crossfades. So build the music as ONE file of the
  reel's exact length and rebuild it whenever the length changes (fridge remake `media/sfx/make/music.sh`), or the
  mixer loops it.

## G. Research 2026-10-12: conflicts and how they were resolved

Sources: 4cGCL4KVXhA, GHlnEhnvXQc, XBsPONPk0LY, eyH-a964kAs, -t0KxVOyAX0, NtalWiwYiYA (ambience); VK2tsL4tQKo,
NhKTP5_LfU8, sbUrWuyJ43Q, r3dmywRy3ns, 4cbE9RPHJh8 (animation and comedy); uB6niANrvEo, 7q1PeGsmhn8, lB0F6nO1Heo
(mixing, phone). Captions only except one ebur128 measurement of 4cGCL4KVXhA.

- Duck timing: ours dips before the word; Boykin dips after the line starts. Kept both as If/Do rows in sound-mix
  (soft bed and small dip: early; dense track or big dip: on the first syllable), the late dip to test.
- Gap rise: Sourabh's "higher when they don't" (up to 8 dB under) stands; a 4 to 6 dB cap in short gaps is a GUESS to test.
- Room sound: the noise-built room he called "fine" stays the accepted trial; recorded layers (Boykin: "skip noise")
  are a GUESS to A/B.
- Loudness: our -14 LUFS (accepted on part 2) stands over the mixer's web -16; his short-term ceiling added as GUESS.
- Crossfade law: equal power for different rooms, equal gain when the same file continues (If/Do in sound-ambience).
- Density arc: pros start dense on an establishing wide; our reels open on a hook with no music, so an If/Do row.
- Cartoon "sound every movement" vs comedy "clear the joke": both kept; the punch beat is cleared (and Sourabh's own
  rule, 2026-10-12, makes the punchline pause PROVEN empty).
- Causeless comic cues (motif, sting) vs our cause rule: the cause rule stands; one causeless cue per reel, light mode,
  to test.
- Pass order: dialogue first (ours, Boykin) kept; Thrasher's SFX-first noted as to test.
- Festival bed: 18 to 25 dB under became 22 to 25 while people talk (measured pros 22 to 28).
- Open front: research says light top cut only (4 to 8 kHz); the heavy "just the bass" muffle is for walls and cars.
