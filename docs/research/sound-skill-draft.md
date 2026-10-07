---
name: sound
description: DRAFT, not installed. Use when designing or mixing the sound of a reel scene or the full reel (voice perspective, foley, impacts, music cues, limiting, loudness, phone check) in our ffmpeg/numpy pipeline.
---

# Sound (draft for review; lives in docs/research until Sourabh approves)

Research and sources: `docs/research/sound-engineering.md`. Sad cues and track shortlist:
`sad-emotion-sound.md`. Project rules always win: ElevenLabs for voices only; SFX from Commons,
Kenney or synthesized; music CC BY (or Lyria instrumental); no hook music; no hum beds (see
open decision D2); narrator dry and centre; sad mode has no comic sounds.

## Order of work (per scene, then the full reel)

Dialogue first, then key story sounds, then music, then the rest. Never fix a balance problem
with the limiter.

### A. Write the sound sheet before touching audio (`video-p2/<scene>/SOUND.md`)

1. Audio contract: emotion of the scene (light / sad / tense / warm), what must be heard (every
   word, plus the one or two story sounds), where silence is.
2. Perspective per line: a table of beat id, who, where the listener is, perspective row (table
   in step B), room IR.
3. Spotting list: every visible contact with story weight gets a sound or a written reason for
   silence. Material and location for each (steel on tile, kitchen, heard from the bedroom).
4. Music cue sheet (see C). Layer count: at most two similar sounds at once (Murch 2.5); at most
   five layers total, spread across voice, music and different effect kinds.

### B. Dialogue

1. Level every beat to the scene's speech LUFS (per-take match, as `mix_v7.sh` does). If using
   `loudnorm`, use two-pass with `linear=true`, never single-pass on a joined file.
2. Apply the perspective row to each line (levels relative to normal speech; tune by ear):

| Row | Level | Chain | Room wet (dB under dry) |
|---|---|---|---|
| inner | 0 | `highpass=f=80,bass=g=1.5:f=220:t=s:w=0.8` | dry |
| narrator | 0 | `highpass=f=80` | dry, centre |
| close | 0 | `highpass=f=80` | 18 to 20 |
| across-room | -4 to -6 dB | `highpass=f=120` | 11 to 13 |
| off-screen | -6 to -9 dB | `highpass=f=150,lowpass=f=6000:p=2` | 8 to 10 |
| behind-door | -12 to -18 dB | `highpass=f=250:p=2,lowpass=f=2000:p=2` | 12, listener's room |
| other-room | -15 to -22 dB | `highpass=f=300:p=2,lowpass=f=1200:p=2` | 5 to 8 |
| phone | -3 dB | `highpass=f=300:p=2,lowpass=f=3400:p=2,asoftclip=type=tanh:threshold=0.5` | then room 15 |

3. Room: one synthesized IR per location, same wet for every close line there. Bedroom RT60 0.4 s,
   kitchen 0.6 s, hall 0.8 s. Never `aecho` for a room tail (metallic).

```python
# make_ir.py RT60 PREDELAY_MS OUT.wav  (run with .venv-voice python; level is set by afir irnorm=2)
import sys, numpy as np, wave
rt, pre, out, sr = float(sys.argv[1]), float(sys.argv[2]) / 1000, sys.argv[3], 48000
n = int(sr * (pre + rt * 1.2)); t = np.arange(n) / sr; rng = np.random.default_rng(7)
tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
ir = np.zeros(n); p = int(pre * sr); ir[p:] = tail[:n - p] * 0.35
for d, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(d * sr)] += g
ir = ir / np.abs(ir).max() * 0.9
w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((ir * 32767).astype("<i2").tobytes()); w.close()
```
```
[0:a]asplit[d][w];[w][1:a]afir=irnorm=2[wet];[d][wet]amix=inputs=2:weights='1 0.1':normalize=0
```
`irnorm=2` is required: the default puts the wet 30 dB under dry (inaudible). With it, weight =
10^((-7 - X)/20) for wet X dB under dry (0.05 = -19, 0.1 = -13, 0.2 = -7). Verify: render the wet
path alone, `ebur128` it against the dry line.

4. Shouts from far away are shouted takes mixed far; never a calm take turned down.
5. A door opening mid-line: render muffled and close versions, crossfade 0.15 to 0.3 s on the door frame.
6. Keep breaths from v3 tags; do not gate them out.

### C. Music cue sheet (one row per cue, in SOUND.md)

| Cue | Track, start offset | In at (event) | Entry | Out at (event) | Exit | Under speech | In gaps |
|---|---|---|---|---|---|---|---|
| M01 | Hand Trolley @0:00 | story starts after hook | fade 1.5 s | hurt line | hard stop 30 ms (D1) | -18 dB | -8 dB |
| S01 | silence | hurt line | | +1.5 s | | | |
| M02 | Heartbreaking @0:12 | after the silence | fade 2 s | apology | xfade 3 s qsin | -16 dB | -7 dB |

Rules: entries and exits on story changes, not only on cuts; pre-lap the next scene's music or room
0.5 to 1.5 s before the cut; cut tracks just before a downbeat after a full phrase (bar = 240/BPM s);
beatless pads get a 0.5 s crossfade at an edit; crossfades `acrossfade=d=3:c1=qsin:c2=qsin`; end on a
resolved note or button plus about 1 s of silence, not an arbitrary fade; at most three music
blocks plus one silence; no music in the hook; hold one cue through a sad block.

### D. Foley, impacts, room

1. Impacts are built, not dropped in: strike (transient plus ring), 2 to 4 bounces with gaps
   shrinking by 0.5 to 0.7 each and level falling 4 to 6 dB each, each duller (lower lowpass),
   a rattle or wobble for round objects, then the location's room tail.
2. Contrast: duck music and bed 3 to 6 dB for the 100 to 200 ms before an impact; the reel's
   single biggest hit may get 0.2 to 0.5 s of near silence before it.
3. Shape loud FX on their own stem: `acompressor=threshold=-18dB:ratio=2:attack=10:release=120`, or
   `asoftclip=type=tanh:threshold=0.7` for one spike. An impact must keep a 1 to 3 kHz body so it
   reads on phones; add `aexciter=amount=1:drive=4:blend=0:freq=2500` on the FX stem if it vanishes.
4. Vary repeats (pitch +-1 semitone, level +-2 dB). No identical footsteps.
5. Room: no steady looped tone (current rule). Pending D2: textured non-repeating bed 25 to 35 dB under speech.
6. Sad mode: no pops, dings, whooshes or sticker sounds; no sound on a tear.

### E. Bus, limiter, loudness

1. Render the pre-limiter mix and measure its peak:
   `ffmpeg -i pre.wav -af astats=measure_overall=Peak_level:measure_perchannel=0 -f null -`.
   Peak minus ceiling must be 3 dB or less. If an impact exceeds it, lower or shape the impact.
2. Limiter (4x oversampled, linked, slow enough release):
   `aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000`.
3. Target -14 LUFS integrated (working target; Meta publishes none), true peak -1.5 to -2 dBTP.
4. Measure the final MP4 too, after the AAC encode: `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -`.

### F. Checks before any reviewer or Sourabh hears it

1. Phone-sim render and listen (`pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4`):
   every word clear, impacts still read as their material, music under speech.
2. Mono fold-down: nothing disappears.
3. Background at least 20 dB under speech in the hook and key lines (WCAG level).
4. Perspective sanity: a sound's level, filter and room match where it is on screen, line by line.
5. Joins: scene-to-scene speech level within 1 LU; music continues with no restart click.
6. Write the QA note in SOUND.md: LUFS, true peak, worst gain reduction, phone-sim verdict, known issues.

## Symptom to fix

| Symptom | Fix |
|---|---|
| Crash sounds like one tone | Pre-limiter peak too high: lower or compress the FX stem; limiter release 150 ms, oversampled |
| Voice buried | Lower music or remove its lead under speech; do not raise the master |
| Off-screen voice sounds pasted on | Add the listener-room IR and lower direct level; lowpass alone is not enough |
| Room feels dead | Small real sounds and a textured bed (D2), not a hum |
| Music change feels jumpy | Move the change to a story change or a phrase boundary; 3 s qsin crossfade or a pre-lap |
| Impact has no weight | Pre-hit duck, transient plus body plus tail, keep 1 to 3 kHz body |
| Pumping music | Slower release (0.7 to 1 s) or drawn envelope |

## Open decisions for Sourabh

- D1: hard stop (30 ms fade) allowed only on the hurt beat or a comic button; everything else crossfades.
- D2: textured non-repeating room bed allowed, or keep "no beds" strictly.
