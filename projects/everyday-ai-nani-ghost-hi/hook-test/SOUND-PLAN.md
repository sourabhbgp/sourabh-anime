# Hook sound plan v2 (horror, not comedy), 2026-10-26

Written by an independent horror sound pass. New set: `media/sfx/hook-v2/` (built by `make_sfx_v2.py`, credits in
`media/sfx/hook-v2/CREDITS.md`, all public domain, no caption credit). Level check of this cue sheet:
`sound_plan_check.py` (a mock, not the mixer). `mix_hook.py` is untouched; the builder plugs this in.

**This cue sheet supersedes the Sound column of `HOOK-TEST.md`.** Gone on purpose: the slam at B1, creak at B2,
stinger at B3, the voice pre-swell, the rewind whirr, the sub pulse. The floor is about -55 dBFS RMS, deeper than the
spec's "about -45": deliberate, for a bigger jump into the hit. QA should not flag these as misses.

## 1. Findings (short)

- **Quiet carries the fear; the hit is earned by the silence before it.** Designers say the drop into silence or
  room tone is often scarier than the sound, and that the hit doesn't need to be very loud if the quiet before it
  is deep. ([A Sound Effect, jump-scare interview](https://www.asoundeffect.com/?p=650669);
  [IRPR guide](https://sounddesign.irpr.agency/guides/how-sound-design-improves-horror-films/))
- **What reads cheap or comic:** a stock stinger on every beat, predictable hits, and the same familiar grab-bag of
  sounds ([Wikipedia: Jump scare](https://en.wikipedia.org/wiki/Jump_scare); A Sound Effect above). Adding to that
  from cartoon practice: pitch sweeps and drops ("boing", "doink"), whooshes on transitions, pure sine or
  square tones, pumping or wobbling noise. These are the exact sounds our comedy reels used.
- **Dread beds never resolve and never move in pitch:** a near-still low texture under a room makes it feel
  occupied; a drone that "goes nowhere" can sit under a whole sequence
  ([Morphic horror sounds](https://morphic.com/resources/sounds/horror-sound-effects); IRPR above).
- **Real thunder:** the close part of the channel arrives first as a sharp crack, the far parts follow as a long
  low rumble; reflections stretch it ([ScienceABC](https://www.scienceabc.com/nature/why-does-thunder-sound-the-way-it-does.html);
  [Birds Outside My Window](https://www.birdsoutsidemywindow.org/2014/08/25/why-does-thunder-rumble/)). So: crack and roll,
  uneven, never a white-noise "pssht". A real recording beats any synth here.
- **Whisper:** one mouth close to the mic, breath and sibilance intact, is the intimate threat
  ([Morphic whispers](https://morphic.com/resources/sounds/horror-whispers-sound-effects)); dry, dead dialogue
  feeds a silence theme ([Gearspace thread](https://gearspace.com/goto/post?id=9509966)).
- **Phone speakers** are weak below about 500 to 800 Hz and above 9 to 10 kHz
  ([Audiokinetic phone measurements](https://blog.audiokinetic.com/en/loudness-and-frequency-response-on-popular-smart-phones/);
  [Waves](https://www.waves.com/tips-for-great-mixes-on-small-speakers);
  [Sonarworks](https://www.sonarworks.com/soundid-reference/blog/learn/make-your-mix-sound-great-on-small-speakers)).
  Anything that lives only under 150 Hz (sub booms, a "subliminal" 40 Hz drone) does not exist on a phone.

## 2. Audit of the old set (`media/sfx/hook/`, measured)

Headline: **in the v4 mix the scare has no sound on a phone.** In the 250 Hz to 8 kHz band (phone) the face hit at
local 10.6 to 10.8 s is -24.7 to -30.3 dBFS while the whisper at 7.6 s is -10.8: on a phone the whisper is 15 to 20 dB
LOUDER than the jump scare. `hit_face.wav` has 82% of its energy under 60 Hz (peak bin 47 Hz). Same for B1's
`sub_pulse` (-22.6 full band, -49 phone: silent on a phone).

| File | Measured | Verdict |
|---|---|---|
| `room.wav` | lowpass 300 Hz noise times a 0.13 Hz sine: level swings -30 to -44 dB over 6 s; the mixer plays it forward, reversed, forward | **Fake.** It breathes and pumps (audible wobble), the palindrome repeats, and on a phone it is nearly gone. Replace. |
| `thunder1-4.wav` | 29 to 38% of energy above 5 kHz in the "crack" (highpassed white noise, peak bin 10 to 20 kHz), only 4 to 5% in 400 to 1500 Hz, rumble 28 to 180 Hz | **Fake.** On a phone: a hiss burst ("pssht", TV static) and then nothing; no crack, no roll. Replace. |
| `hit_face.wav` | 82% under 60 Hz, fixed 47 Hz sine plus a 35 ms noise burst | **Thin, not comic.** On a phone it is a small "pff". The biggest moment is the quietest on a phone. Replace. |
| `sub_pulse.wav` | pure 40 Hz sine, 0.35 s | Inaudible on a phone, a synth "boom" on headphones. Drop. |
| `slam.wav` | sine falling 120 to 40 Hz | **Comic.** A pitch drop is a cartoon "doink". Drop. |
| `thud.wav` | sine falling 70 to 32 Hz | **Comic**, same reason. Drop. |
| `stinger.wav` | five fixed sine partials (220/233/311/466/659 Hz) rising, a spectral peak 38 dB above the noise | **Cheap.** The stock synth stinger; obvious tones. Drop. |
| `creak.wav` | square wave, 75% of energy 60 to 150 Hz, 3 Hz pitch wobble | **Comic.** A buzzy wobbling scrape, cartoon door. Drop. |
| `tear.wav` | bitcrushed saw sweeping 1800 to 60 Hz | **Comic/game.** A video-game glitch zap. Drop. |
| `static.wav` | 79% above 5 kHz, gated | TV hiss, a transition effect. Drop. |
| `tick.wav` | 2.6 kHz sine click | Unused; a clock tick is a comedy-reel prop here. Drop. |

v4 already removed creak, stinger, slam and the whirr from the mix; what was left (wobbling room, hiss thunder,
inaudible hit) still sounds fake and flat on a phone.

Voice (`ghost-aajao.wav`, `ghost-diwali.wav`, made by `ghost_fx.py`): it bakes in a slap echo (120 and 260 ms), a
dull wet layer and a 0.6 s reversed-echo pre-swell. Echo on a ghost voice is the classic "spooky voice" cliché.
**Recommendation (builder's call, I did not touch it):** re-render dry and close: keep the -1 semitone and 0.9 tempo,
no `aecho`, no reverse swell, highpass 90 Hz, keep breath and "s" sounds; at most a very short dark room reflection
(under 30 ms, -18 dB). If the pre-swell goes, the voice starts 0.6 s later in the file, so `line` must move 0.6 s
earlier or the line end shifts.

## 3. New set: `media/sfx/hook-v2/` (48 kHz mono, 24-bit)

Every file passes "phone band (250 Hz to 8 kHz) within 3 dB of full band" in its first 300 ms (was -12 to -27 dB
for the old hit and thunder). Each thunder and the hit starts 20 ms (hit 5 ms) before its crack, so sample 0 goes
on the flash frame.

| File | What | Length |
|---|---|---|
| `room_tone.wav` | steady air, slope about -4.5 dB/octave, nothing under 40 Hz or over 6 kHz, no modulation (level flat within 1 dB), 30 s of fresh noise: never loops in a 13 s version | 30 s |
| `rain_window.wav` | real rain heard through a closed window (PD storm, a stretch with no thunder; lowpass 2.6 kHz) | 34 s |
| `thunder1.wav` | real, farther, rolling crack: the false scare | 3 s |
| `thunder2.wav` | real crack, mid distance | 3 s |
| `thunder3.wav` | real, nearer, two-part crack | 3 s |
| `thunder4.wav` | real, closest, hardest crack, long roll that carries under the push | 5 s |
| `dread_bed.wav` | thunder4's own rumble time-stretched 4x (Paulstretch, 0.75 s windows, spectrum smoothed): real air texture, no pitch, no whoosh; 60 to 900 Hz so a phone hears it; level flat, the cue sheet makes the rise | 12 s |
| `hit_rush.wav` | the hardest real crack in the recording + a short noise body (90 to 1800 Hz) + a FIXED 52 Hz thump driven into odd harmonics (156/260/364 Hz, heard on phones) + a 6 ms click, saturated dense. No sweep. | 1.2 s |

Each thunder has a low noise layer that follows its own envelope (no tone), for headphones; phones ignore it.
Not made, on purpose: no cloth/breath at the hands (a synthesized cloth sounds fake; silence there is stronger),
no rewind whirr, no stinger, no swell.

## 4. Cue sheet (per version, local time; names = `cues.json`)

Gains are placement gains on the file (dB). Resulting level in brackets (200 ms RMS, full band). Values checked in
`sound_plan_check.py`.

| Cue (local s) | Sound | Gain | Notes |
|---|---|---|---|
| 0.00 to `line_end` | `room_tone` | -22 (about -55 dBFS) | steady from frame 0 to the END of the version (it IS the floor; never digital silence) |
| 0.00 to `line_end` | `rain_window` (start reading 2 s into the file) | -10 (about -43), then -6 dB more from `push` to `push_end` (dB-linear ramp) | the room recedes into the phone with the picture. **Hard cut (30 ms fade) at `line_end`**: the rain stopping is the silence event |
| `flash0` 0.50 | `thunder1` | -12 | cut its tail with a 0.15 s fade ending at `flash1`+0.03 (the next crack masks it) |
| `flash1` 1.30 | `thunder2` | -10 | tail cut the same way at `flash2` |
| `flash2` 2.10 | `thunder3` | -8 | tail cut at `flash3` |
| `flash3` 2.80 | `thunder4` | -5 (peaks about -18 RMS: the loudest thunder) | full roll to `push`, then fade (dB-linear) to -40 dB at `B1`-0.05 and stop. Gone by B1 |
| `push` 3.67 to `line_end` | `dread_bed` | -14, envelope: -30 dB at `push`, -18 at `push_end`, -12 at `B1`, 0 at `B4`, settles to -4 by `line`+0.6, holds | barely there (about -50 at the push, about -37 at B4, about -41 under the line). **Hard cut (30 ms) at `line_end`** with the rain |
| `B1` 5.17, `B2`, `B3` | nothing new | | only rain, room tone and the rising bed. Her hand coming out in near-quiet is the scare; no slam, no creak, no pulse |
| `line` 6.57 | voice | -6 dB vs the current file | whisper peaks about -20 dBFS (200 ms) on a phone. The viewer leans in |
| `line_end` to `rush` (0.6 s) | room tone only | | about -55 dBFS full band, -59 phone band. Nothing else. No pre-hit swell, no reverse, no breath |
| `rush` | `hit_rush` | 0 | the ONLY hit. Trim at `rewind` with a 0.05 s fade (it is already down about 30 dB by then) |
| `rewind` (0.6 s) | this version's own pre-line audio (rain + thunder, local 1.0 to 4.6 s) reversed, squeezed to 0.6 s, lowpass 3 kHz | -14 below its own peak | diegetic, quiet. No whirr, no static, no tape-stop |
| `din` to `end` | room tone only | | |

Master: **no loudness normalisation to -14 LUFS** (it would lift the room and whisper and crush the hit). Fixed
gains as above, then only a true-peak limiter (ceiling about -1.5 dBTP, oversampled; `sound_plan_check.py` uses
`aresample=192000,alimiter=limit=0.84,...`). The result is about -20 LUFS integrated, LRA about 18 LU: a horror
level. If Sourabh finds it too quiet in the feed, raise everything together by at most 3 dB; never compress the gap.

## 5. Targets (from the mock, version A; B matches)

| Check | Target | Mock result |
|---|---|---|
| Hit vs loudest whisper word, phone band | hit at least 8 dB above | -11.4 vs -20.2: **+8.8 dB** |
| Quiet before the hit (0.6 s) | about -55 full / -59 phone | -55.6 / -59.3 |
| Jump into the hit | 40 dB or more | about 46 dB |
| Loudest thunder vs hit, phone band | thunder at least 6 dB under | -20.6 vs -11.4 |
| Rumble gone by B1 | at bed level by 4.2 s | -45 at 4.2 s (rain + room) |
| Floor at the end | never digital silence | -55 dBFS |
| True peak | under -1 dBTP | -1.4 |

## 6. Two A/B renders for Sourabh's phone (only a phone settles these)

- **Whisper level:** voice at -3 dB and at -6 dB. The hook is Nani speaking to the viewer; if the line is lost on a
  phone speaker in a normal room, it fails. Rule: the hit stays at least 6 dB above the loudest word (phone band).
- **Dread bed:** the envelope above, and the same +5 dB (still about 25 dB under the hit). On a phone speaker the
  push-to-line stretch is near the edge of audible at the base level; on headphones both work.

Crack placement checked on the output files: each thunder's crack is inside the first 25 to 75 ms (1 to 2 frames
at 30 fps), the hit's is at sample 0.

Rules for anyone touching this sound: (1) one loud hit only, earned by 0.6 s of near silence; (2) no sound may
move in pitch, sweep, wobble or loop; beds are steady and real; (3) check every hit in the 250 Hz to 8 kHz band:
if a phone can't hear it, it isn't there.
