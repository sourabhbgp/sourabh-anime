# Sound engineering for our reels (researched 2026-10-07)

Why: the creator wants us to mix like a sound engineer, not only pick sounds. This doc adds what
`sad-emotion-sound.md` (sad cues, track shortlist, ducking levels), `sad-music-backup.md` and the
reel skill section 7 do not already cover: perspective, impacts and limiting, music cue craft,
room sound, emotion craft, phone playback. The checklist for agents is the reel-sound skill (`.claude/skills/reel-sound/`).

Tags, as in `sad-emotion-sound.md`: a URL is the source; [obs] is our own inference or physics we
derived, a starting point to test by ear. [summary] means the number came from a search-result
summary, not a page we fetched. Every ffmpeg chain below was parse-tested on our ffmpeg
(2026-10-07) with `ffmpeg -f lavfi -i sine=d=2 -af "<chain>" -f null -`.

## 0. Published agent skills on sound (what exists, what to take)

| Skill | URL | Author, licence | Covers | Quality | Verdict |
|---|---|---|---|---|---|
| audio-mixing-mastering, sound-design-foley, music-supervision-scoring, dialogue-editing-adr | https://github.com/calesthio/generative-media-skills/tree/main/skills/production/audio-craft | calesthio, MIT, 191 stars | Audio contract, loudness specs with verified URLs (EBU, ATSC, AES TD1008, Spotify, WCAG), dialogue first, limiter safety, perspective (close / medium / distant / occluded), impacts, symptom to fix table, final QA note | Best found. Written by someone who knows post: cites standards, separates fact from heuristic, warns that limiting pre-limited generated audio makes it "flat, gritty" | Adopt the stance (contract, evidence tags, symptom table, QA note). Read in full |
| sound-design-film | https://github.com/guia-matthieu/clawfu-skills/tree/main/skills/audio/sound-design-film | ClawFu, MIT, 150 stars | Murch hierarchy, Law of Two and a Half, worldizing, emotion to sound table, phone listen in QC | Marketing level, almost no numbers | Borrow the hierarchy and emotion table only |
| mix-master | https://github.com/gooseworks-ai/goose-skills/tree/main/skills/ads/packs/video-ad-formats/mix-master | gooseworks, MIT, 1234 stars | One-pass ad mix: VO loudnorm, x3 then x2 gain, music 0.13, `sidechaincompress` 20:1 at 0.01 | A recipe tuned to one ad series; gains after loudnorm break the normalisation | Do not adopt; useful only as `sidechaincompress` syntax |
| audio-engineering | https://github.com/Tibsfox/gsd-skill-creator/tree/main/examples/skills/media/audio-engineering | Tibsfox, no licence stated | Loudness table, EQ bands, sox recipes | Generic; its chain runs `loudnorm` after `alimiter`, which undoes the limiter | Do not copy |
| ffmpeg-audio-processing | https://github.com/josiahsiegel/claude-plugin-marketplace/tree/HEAD/plugins/ffmpeg-core/skills/ffmpeg-audio-processing | josiahsiegel, MIT | Two-pass loudnorm, compressor, limiter snippets | Correct but basic | Nothing new for us |
| team-audio | https://github.com/Donchitos/Claude-Code-Game-Studios/blob/main/.claude/skills/team-audio/SKILL.md | Donchitos | Game audio agent orchestration | Process only, no audio knowledge | Skip |

`anthropics/skills` has no audio skill (checked the repo tree). No skill found covers animation
dialogue perspective or a narrative short's music spotting in concrete numbers, so our draft fills that gap.

## 1. Perspective: close, far, behind a door, another room

Physics first:
- Free field: -6 dB per doubling of distance (inverse square law). https://sengpielaudio.com/calculator-distance.htm
- Indoors that rule breaks quickly. Past the critical distance the reverberant field dominates and
  stays about constant; a living room's critical distance is about 0.7 m. https://proav.de/acoustic/criticaldistance.html
  So in a home, a farther voice is NOT mainly quieter: it has less direct sound against the same
  room sound (lower direct to reverb ratio) and more early reflections. [obs from the above]
- Air absorption of highs matters only over long distances (tens of metres). https://www.edn.com/?p=4015866 [summary]
  Inside a 4 m room, a lowpass for "far" is perceptual shorthand, not physics. [obs]
- Early reflections are the main cue for room size and distance; pre-delay keeps a close voice
  upfront. https://sounddesign.irpr.agency/glossary/early-reflections/ , https://www.production-expert.com/home-page/2016/6/2/how-to-create-distance-in-pro-tools-for-dialog-in-audio-post-production
- Hollow interior door: STC 24 to 32 ("STC 20 to 25 allows most conversations to be heard clearly").
  https://commercial-acoustics.com/case-studies/door-flanking-demising-walls-stc-test/ , https://www.nicksbuilding.com/blog/?p=1417 [summary]
  Walls and doors block highs much more than lows, so speech through a door keeps its rhythm and
  pitch but loses consonants.
- Through-wall recipe from post-audio practitioners: highpass 800 Hz, lowpass 3500 Hz, "a little
  reverb"; filtering alone is not enough, the reverb is what sells it. https://www.dvinfo.net/forum/archive/index.php/t-140250.html
  Typical lowpass by barrier: open doorway 4 to 8 kHz, thin wall 2.5 to 5 kHz, closed interior door
  1.5 to 4 kHz, floor or heavy wall 0.8 to 2.5 kHz. https://macmyths.com/how-to-make-audio-sound-like-its-coming-from-another-room/ [summary]
- Perspective controls credibility: close = transient detail, dry; distant = less high end, more
  reverb, softer transients; occluded = lowpass, muffled attack. https://github.com/calesthio/generative-media-skills (sound-design-foley)
- Contrast of the same sound far then close is "a very powerful element". Randy Thom, http://filmsound.org/articles/designing_for_sound.htm

Our perspective table. Levels are relative to the scene's normal speech level; the voice is the
mono beat wav before the mix. Starting points [obs], tune by ear.

| Perspective | Level | EQ chain | Space | Notes |
|---|---|---|---|---|
| Inner voice / thought | 0 | `highpass=f=80,bass=g=1.5:f=220:t=s:w=0.8` | dry | Already our S2 recipe |
| Narrator | 0 | `highpass=f=80` | dry, centre | Not in the room (project rule) |
| Close, face to face (under 1 m) | 0 | `highpass=f=80` | room wet 18 to 20 dB under dry | The default for on-screen talk |
| Across the room (2 to 4 m) | -4 to -6 dB | `highpass=f=120` | wet 11 to 13 dB under, plus ER | Lower direct, same room |
| Off screen, same room | -6 to -9 dB | `highpass=f=150,lowpass=f=6000:p=2` | wet 8 to 10 dB under | Lowpass is shorthand [obs] |
| Behind a closed door (listener's side) | -12 to -18 dB | `highpass=f=250:p=2,lowpass=f=2000:p=2` | listener's room, wet 12 dB under | The reverb is OUR room, not theirs |
| Another room down a hall / open door | -15 to -22 dB | `highpass=f=300:p=2,lowpass=f=1200:p=2` | wet 5 to 8 dB under | Sound arrives mostly by reflections |
| Phone / speaker futz | -3 dB | `highpass=f=300:p=2,lowpass=f=3400:p=2,asoftclip=type=tanh:threshold=0.5` | none, then place it in the room | Futz definition: https://sounddesign.irpr.agency/glossary/futz/ |

Rules [obs unless sourced]:
- Perspective is per line, not per scene: when Mummy calls from the kitchen and then walks in,
  the first line uses the "another room" row and the line after she enters uses "close".
- Distance is level plus filter plus room; effort is performance. A shout from another room is a
  SHOUTED take (loud, strained timbre) mixed far and muffled, never a calm take turned down.
  (Our learning: loud calls to another room need a context line in Text to Dialogue.)
- A door opening mid-line: render the line twice (muffled and close) and crossfade 0.15 to 0.3 s
  on the door frame, with the door sound on the same frame.
- Foley follows the same table: steps in the next room get the door row; the clang in the
  kitchen heard from the bedroom is lowpassed and quieter, with the kitchen's tail.
- Never use `aecho` for room sound: its few long taps sound metallic. Use `afir` with a short
  synthesized room IR (recipe below). `aecho` with taps under 30 ms is acceptable as early
  reflections only: `aecho=1.0:0.7:7|13|19|29:0.3|0.25|0.2|0.15`.

Room reverb with our tools. A bedroom has RT60 about 0.3 to 0.5 s (cited in `sad-emotion-sound.md`).
Synthesize the IR with numpy (exponential noise decaying 60 dB over RT60, 5 to 8 ms pre-delay,
four early taps at 7, 11, 17, 23 ms), then mix wet beside dry:

```
ffmpeg -i line.wav -i room_rt04.wav -filter_complex \
 "[0:a]asplit[d][w];[w][1:a]afir=irnorm=2[wet];[d][wet]amix=inputs=2:weights='1 0.1':normalize=0" out.wav
```
Calibration (measured 2026-10-07 on the S2 thought take, dry -24.4 LUFS, RT60 0.4 and 0.6 s IRs):
`afir` at its default `irnorm=1` put the wet path 30 dB under dry, which is inaudible; with
`irnorm=2` the wet alone measured -17 LUFS, about 7 dB ABOVE dry. So with `irnorm=2` the weight is
about 10^((-7 - X)/20) for wet X dB under dry: 0.05 for -19 dB, 0.1 for -13, 0.15 for -9.5, 0.2 for
-7. Always confirm by rendering the wet path alone and measuring it against dry with `ebur128`.
Keep ONE IR per location (bedroom, kitchen, hall) and the same wet amount for every close line in
that room, so the voice does not jump between lines. Kitchen with tiles: RT60 0.5 to 0.7 s [obs].

## 2. Dialogue first

- Level the dialogue before anything else; clip-gain phrase by phrase, then gentle compression.
  "Do not solve a balance problem only with a limiter." https://github.com/calesthio/generative-media-skills (audio-mixing-mastering)
- Murch hierarchy: dialogue, key story sounds, music, effects, foley; each layer yields to the ones
  above. https://github.com/guia-matthieu/clawfu-skills (sound-design-film)
- Speech is "encoded" sound (centre, mono), music is "embodied" (wide). Murch, https://transom.org/2005/walter-murch/
  For us: voices dual mono centre, music stereo, foley mostly centre or slightly panned to the
  on-screen side (pan under 30%) [obs].
- Single-pass `loudnorm` (what `scripts/build_mix.py` runs on the joined voice) is dynamic mode:
  it rides gain through the file and can breathe. Two-pass with `linear=true` applies one gain:
  pass 1 `loudnorm=I=-17:TP=-1.5:LRA=11:print_format=json`, pass 2
  `loudnorm=I=-17:TP=-1.5:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true`.
  https://ffmpeg.org/ffmpeg-filters.html#loudnorm . Our scene mixes already match per-take LUFS
  (`revoice_line.py`, `mix_v7.sh`), which is the better path [obs].
- Note: the `build_mix.py` docstring says 20/13/10 dB under; the constants are 15/12/9. Fix the docstring.
- Accessibility bar: background at least 20 dB under foreground speech, except sounds of one to two
  seconds. https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio.html . Our reel
  rule (music 15 to 18 dB under speech) is close; for the hook and key story lines go to 20.

## 3. Music: placement, entries, exits

Already in our docs: score by emotion block, one sad cue held, hard stop on the hurt line, sad
cue fades in 1.5 to 2.5 s, music rises in gaps. New here:
- Spot every cue: ID (M01, M02), type (score, sting, silence), entry and exit point, sync point,
  emotional change, duck notes. "Spot silence deliberately. If music starts at frame 1 by default,
  the film may lose contrast." "Put music exits on story changes, not only on scene cuts."
  https://github.com/calesthio/generative-media-skills (music-supervision-scoring)
- Edit music on phrase boundaries: cut just before a downbeat after a full 4 or 8 bar phrase; a
  bar lasts 240/BPM seconds (72 BPM: 3.33 s). https://www.foximusic.com/blog/?p=597 [summary]
  For beatless pads use a 0.5 s crossfade over the edit. https://www.filmeditingpro.com/quick-tips-for-cutting-music-cues/
- Pre-lap (J-cut): the next scene's music or room starts 0.5 to 1.5 s before the picture cut,
  to carry the feeling across; post-lap holds the old sound after the cut.
  https://filmdaft.com/the-l-cut-and-j-cut-how-film-editors-use-audio-to-control-time/ (lengths [obs])
- Equal-power crossfade in ffmpeg: `acrossfade=d=3:c1=qsin:c2=qsin` (curve names checked with
  `ffmpeg -h filter=acrossfade`). Between two different tracks a linear crossfade (`tri`) dips about 3 dB in the middle [obs].
- Hard stop without a click: `afade=t=out:st=T:d=0.03` (20 to 50 ms). [obs]
- A button: end a cue on its own resolved note or a sting, then about 1 s of silence, rather than
  an arbitrary fade. calesthio: "Avoid ending on arbitrary fade-outs when a musical button or
  resolved cadence is available"; their trailer example ends "full ensemble hit, 1-second silence".
- Ducking: SOS starting point is ratio 2:1, attack 15 to 20 ms, release 600 to 700 ms; prefer drawn
  automation when speech is choppy with short gaps. https://www.soundonsound.com/techniques/duck-tales
  Our envelope release (0.8 s) matches this; our attack is slower (0.25 s) but starts 0.1 s before the word. `sidechaincompress`
  equivalent if ever needed: `sidechaincompress=threshold=0.05:ratio=4:attack=20:release=700`.
- Remove lead instruments under important speech when possible, instead of ducking harder. calesthio.
- Do not let music, foley, ambience and effects all peak at once unless that is THE moment. calesthio (sound-design-foley).

## 4. Transients, impacts, limiting, loudness

Facts:
- A limiter that cuts into "the body of the sound, anything that lasts more than a fraction of a
  second" becomes audible; aim for 1 to 3 dB of gain reduction. https://www.audio-issues.com/music-mixing/what-is-a-limiter-how-to-make-better-mixes-mastering/ [summary]
- "For ads and trailers, impact comes from contrast and transient clarity, not constant maximum
  density. Preserve short-term dynamics around hits." "If the mix reaches target only by crushing
  impacts, lower music/SFX density or create more space." calesthio (audio-mixing-mastering)
- Generated music and SFX often arrive pre-limited; more bus limiting makes them "flat, gritty, or
  fatiguing". calesthio.
- "Impact lacks weight: add pre-silence, transient, low body, debris tail, and duck competing layers
  briefly." "Reserve the largest impacts for the few moments that truly need them." calesthio (sound-design-foley)
- Leave space and quiet before an impact so it has contrast. https://sounddesign.irpr.agency/guides/how-to-add-weight-to-impacts/
- Impact layers: transient (short bright click), body (material: metal ring, wood knock), sub (felt
  weight), tail (decay, debris, room). https://sounddesign.irpr.agency/glossary/layering/ , https://violetrecording.com/how-to-make-impact-sounds/ [summary]

Why our clang went to "one tone" [obs]: the scene mixes raise voice plus foley by a static gain G
(about 13 dB) and then limit at -1.9 dBFS. A metal crash peaking well above the speech gets its
transient and first 50 ms shaved; what survives is the ringing partial. `build_mix.py` is worse:
`alimiter=limit=0.84` at the default attack 5 ms and release 50 ms, no oversampling.

Rules [obs, built on the above]:
- Headroom budget: the pre-limiter mix should peak no more than 3 dB above the limiter ceiling.
  Measure it (`astats=measure_overall=Peak_level:measure_perchannel=0` on the pre-limiter render);
  peak minus ceiling = worst gain reduction. More than 3 dB on an impact: turn the impact down or
  shape it, do not let the bus limiter do it.
- Shape the FX stem, not the bus: a 2:1 compressor with a slow attack lets the transient through
  and tames the body: `acompressor=threshold=-18dB:ratio=2:attack=10:release=120`. For a single
  spiky peak, a soft clip on the FX stem only: `asoftclip=type=tanh:threshold=0.7`.
- Bus limiter settings: oversample 4x and release 100 to 300 ms, linked channels:
  `aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000`
  (0.8035 = -1.9 dBFS). Our S2 mix already oversamples; `build_mix.py` should copy it.
- Contrast before the hit: duck music and bed 3 to 6 dB over the 100 to 200 ms before an impact
  (a "suck-out"), or drop to near silence for 0.2 to 0.5 s for the biggest one per reel.
- Build a dropped steel object (spoon, plate, lid) from parts, not one file: strike (transient plus
  ring), 2 to 4 bounces whose gaps shrink by a factor of about 0.5 to 0.7 each (coefficient of
  restitution) and whose level drops about 4 to 6 dB each and gets duller (lowpass each bounce lower),
  then a rattle or wobble for round objects, then the room tail of that location. [obs, physics]
- Loudness: Meta's Reels spec gives AAC, 48 kHz, 1 or 2 channels, 128 kbps and NO loudness figure.
  https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media
  The -14 LUFS for Instagram comes from tool vendors only (https://openclip.app/learn/audio-normalization [summary]).
  Working target: -14 LUFS integrated, true peak -1.5 to -2 dBTP, because the 128 kbps AAC encode can
  add overs; "Re-measure after encoding/transcoding". calesthio.
- Measure the final MP4's audio, not only the wav: `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -`.

## 5. Foley and room sound without a hum

- Room tone and ambience exist so silences "do not feel dead" and cuts blend; keep ambience low and
  specific to the place. https://morphic.com/ai-glossary/ambience [summary]
- "Keep a very low-level continuous bed under scenes unless the intended effect is silence.
  Generated video often feels synthetic when every sound is an isolated one-shot with no air around
  it." "AI-generated ambience often loops too obviously": use a longer loop, crossfade, randomized
  one-shots. calesthio.
- Murch Law of Two and a Half: the mind tracks about two and a half similar sounds; at three it
  hears one mass. Up to five layers stay clear only when spread across dialogue, music and
  different kinds of effects. https://transom.org/2005/walter-murch/
- Design ambience in layers: base bed, details, perspective, motion (passing elements). calesthio.

CONFLICT for Sourabh to decide: every source says keep a quiet continuous bed; our rule (memory
"No hum beds") says no looped room tone, because ours sounded like a machine. Proposed reading
[obs]: the failure was a STEADY LOOPED tone, not air. Allow a textured, non-repeating bed with no
steady tone: wall clock tick with slight timing jitter, fan with slow level drift, distant traffic
or a far pressure cooker or temple bell as rare one-shots, 25 to 35 dB under speech, never a
seamless loop shorter than the scene. Until he agrees, the rule stands.

Foley rules [obs]: every visible contact that carries story gets a sound or a reason for silence
(calesthio QA list); vary repeated sounds (no identical footsteps: pitch +-1 semitone, level +-2 dB);
material first (steel rings, wood knocks, cloth is broadband and soft).

## 6. Emotion

New relative to `sad-emotion-sound.md`:
- Sound is "a heart thing" (Alan Splet, quoted by Randy Thom). Leave "useful pauses"; let the
  character hear the world: "If there are no moments in which our character is allowed to hear the
  world around him, then the audience is deprived of one important dimension of HIS life."
  http://filmsound.org/articles/designing_for_sound.htm
- Contrast of distance: the same sound far, then close, is a strong emotional device (Thom, same page).
  For us: her footsteps or bangles heard from the next room, then close as she enters. [obs]
- In near silence "these small sounds become really big sounds": breath, cloth, a heartbeat.
  True silence was rationed to three moments in a whole feature. A Quiet Place, https://nofilmschool.com/sound-designers-quiet-place-silence
  For us: at most one true silence per reel; elsewhere "quiet" means room air plus small sounds. [obs]
- Subjective sound as a lens that turns on and off: muffled world, narrow bandwidth, close breath for
  shock; warm room, soft cloth, close breath for intimacy. calesthio (sound-design-foley).
- Saving Private Ryan's sudden loss of hearing (Rydstrom) shows a POV dropout; Luxo Jr. built a
  character voice from one small real sound. https://news.northeastern.edu/?p=95229 [summary], https://en.wikipedia.org/wiki/Gary_Rydstrom
- Emotion to sound (ClawFu table): tension = sustained tones, fewer elements; intimacy = close
  perspective, less ambience; melancholy = sparse, room tone; release = fuller spectrum, exhale.
- Breath: ElevenLabs v3 tags ([sighs], [gulps]) give it in the take; do not gate breaths out, and
  for an intimate line raise the voice's own breath rather than adding music. [obs]

## 7. Phone speakers

- Phone speakers lose most content below about 500 to 600 Hz and above 6 kHz, with a peak around
  6 kHz. https://johnnycopland.com/how-to-mix-bass-for-smartphone-speakers/ [summary], https://www.audiokinetic.com/en/loudness-and-frequency-response-on-popular-smart-phones/ [summary, page blocked our fetch]
- Bass translates on phones only through its harmonics; saturation adds them.
  https://blog.faderpro.com/mixing/mixing-bass-for-all-speaker-sizes/ [summary]
- Small speakers hide sub-bass and exaggerate upper-mid harshness; "a mix that feels full only
  because of sub energy may feel thin on phones." Keep speech and key cues robust in mono. calesthio.
- Many phones play near-mono; wide pads can cancel. Check the mono fold-down. calesthio.

Rules [obs]:
- Phone-sim render before any review: `pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4`.
  Every word must be clear, the clang must still read as metal, and music must not cover speech.
- An impact whose weight is all below 200 Hz disappears on a phone: give it a 1 to 3 kHz body or
  add harmonics on the FX stem only (`aexciter=amount=1:drive=4:blend=0:freq=2500`).
- Do not add sub boosts for "weight"; they eat headroom and phones drop them.

## 8. Reconcile items for our docs

1. Hard stop vs "never a hard stop": `sad-emotion-sound.md` says stop hard on the hurt line; the
   reel skill's "Reel four lessons" say slow crossfades, never a hard stop. Proposal: the hurt beat
   (or a comic button) is the one place for a hard stop with a 20 to 50 ms fade; every other
   transition is an equal-power crossfade. Needs Sourabh's call.
2. Room bed vs "no hum beds": section 5.
3. `build_mix.py`: docstring vs constants; limiter without oversampling and with a 50 ms release;
   single-pass loudnorm. Fix when the pipeline is next touched (PIPELINE.md owner).
