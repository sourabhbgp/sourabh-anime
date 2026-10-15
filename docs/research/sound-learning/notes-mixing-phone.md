# Mixing dialogue, ambience and music for phones: notes from captions

Method: `blender-experiments/learning/PLAYBOOK.md` steps 2 to 5, captions only (no audio, no frames).
Captions in `captions/<id>.en.vtt` (auto subs, so numbers were checked against context). Read 2026-10-12.

## Videos

| id | Length | Channel | Title | Why |
|---|---|---|---|---|
| uB6niANrvEo | 65:37 | Thomas Boykin (working re-recording mixer, dialogue editor) | Audio Post: Loudness War (LUFS, dialogue level, final mix level for TV and film) | Dialogue anchor, music rides, loudness, small-speaker checks |
| GHlnEhnvXQc | 65:23 | Thomas Boykin | Room Tone vs Ambience vs Dialogue Fill | How backgrounds behave, gaps, layers, mono vs stereo, fades |
| 7q1PeGsmhn8 | 6:19 | Audio University (Paul "Willie Green" Womack, mix engineer) | Mixing For Smartphones, Laptops and Small Speakers with Saturation | Low end on phone speakers |
| lB0F6nO1Heo | 9:17 | VideoEditOz | Mix Dialogue and Music with EQ Carving and Audio Ducking | Creator-level ducking and EQ carving, numbers for YouTube |

Not covered by any of the four: an Instagram or Shorts loudness figure (none of them name one), and true sidechain
(auto-duck) settings. The search found only software how-tos for auto-ducking, no engineer comparing it with rides.

## Rules

### Dialogue is the anchor

1. **Level the dialogue first, before any fader or plugin** (clip gain per clip), then build everything around it.
   Music from composers "comes in too hot": clip-gain it down too. uB6niANrvEo 24:22, 21:24
2. **Dialogue average about -27 LUFS short-term in a -24 LUFS program**, so dialogue sits about 3 dB under the
   program and loud moments get 6 to 8 dB over the -24 program. Yells may blip to -14 to -12 for short moments, whispers about
   -31. uB6niANrvEo 21:40 to 22:24, 27:41 to 28:00
3. **Dialogue loudness range under 20 LU, better 12 to 15.** "Dialogue is King": a wide spread means viewers
   ask "what did they say" or reach for the volume. uB6niANrvEo 23:21 to 23:43, 27:41
4. **Whispers and mumbles are the lines people miss**: clip-gain them up, do not leave them at performance level.
   uB6niANrvEo 25:21 to 26:22
5. **Do not over-clean dialogue.** Blanket de-click removes consonant starts (t, p, b) and kills clarity; de-esser
   bypassed unless needed (some languages need the sibilance); compression light (about 3 dB gain reduction on a bus
   is fine). In a busy scene ease the dialogue compressor, it fights your fader. uB6niANrvEo 26:22 to 27:01,
   39:00 to 41:41
6. **Intelligibility lives in about 100 Hz to 2 kHz, clarity above that.** Do not reflexively cut 500 Hz from
   voices: much of dialogue loudness and vowel shape is there. Loudness on small speakers comes from the midrange.
   uB6niANrvEo 38:00 to 38:40, 58:20

### Music under dialogue: rides vs ducking

7. **Ride the music by hand (one fader for all music) around the dialogue**, listening to how it interacts, sometimes
   dipping, sometimes lifting. uB6niANrvEo 42:20 to 43:01
8. **Do not "Mickey Mouse" the mix**: the viewer must not hear "the music went down, someone is about to talk".
   Let the dialogue start, then bring the music down; the front of a sentence is loud and hides the move, and the
   speaker runs out of breath later. uB6niANrvEo 43:01 to 44:23
9. **How big the ride can be depends on the music**: soft, dynamic (orchestral, piano) music hides bigger rides;
   dense, compressed electronic or rock music shows every move. uB6niANrvEo 43:40 to 44:01
10. **Creator-level numbers** (one editor, Final Cut): dialogue peaks -12 to -6 dBFS (up to -3 for YouTube);
    "quick fix" background music meter -30 to -40, so music peaks about 18 to 34 dB under dialogue peaks.
    lB0F6nO1Heo 03:01 to 03:20. A search snippet for short PUXFxDdqPgo gave music 12 to 20 dB under dialogue
    (captions not downloaded, weaker).
11. **Lift the music in the gaps with keyframes**, only where nobody speaks. lB0F6nO1Heo 07:40 to 08:20
12. **EQ carve as well as level**: cut in the music the band where the voice is strong, small amounts ("a little
    bit is too much"). He carves about 100 to 500 Hz. lB0F6nO1Heo 06:20 to 07:22. Caution: his voice-range figures
    are fundamentals; per rule 6 the intelligibility band runs to 2 kHz and above, which matters more on a phone.
13. **What audiences complain about is never the dialogue, it is music and effects over it.** Short hits (a punch:
    impact, tail) can be loud; **sustained** sounds (engine, drone, rumble, droney music) raise program loudness and
    tire the ear. uB6niANrvEo 07:02 to 07:21, 44:23 to 45:21

### How backgrounds behave (ambience and gaps)

14. **Separate two jobs.** Dialogue fill makes cuts inaudible (consistent, flat); ambience (BGs) makes the world feel
    alive and tells the story. Do not mix them up. GHlnEhnvXQc 03:40 to 04:20, 42:01 to 42:41
15. **Head to tail, no audible change in background** inside a scene. GHlnEhnvXQc 29:43 to 30:20
16. **A room-tone track laid under everything is wrong**: it doubles the noise and only masks bad edits.
    GHlnEhnvXQc 31:41 to 33:40
17. **Backgrounds must ebb and flow, never "a brick of sound".** The worst background edits are "just different
    flavors of noise, pink, brown, white": the mixer mutes them. GHlnEhnvXQc 45:20 to 45:41, 41:00 to 41:20
18. **Density, not only level, moves with dialogue.** Dense at the top of a scene (directors ask for backgrounds up
    front), then thin out when people talk. In a dialogue-heavy scene no chattering birds. A loud background "gets
    dropped 20 dB". GHlnEhnvXQc 42:41 to 43:42
19. **Every layer tied to the action and the place**: traffic, birds, wind, water, walla, the fridge, a clock,
    neighbours. Birds, crickets and sirens are country-specific: pick local ones. A character at a window gets a
    special layer (a bird). GHlnEhnvXQc 41:20 to 42:01, 44:21 to 45:02, 50:20 to 51:00
20. **Layer recipe**: one mono bed matching the dialogue's tone, one mono "interesting" layer that ebbs and flows,
    one or two stereo layers (human walla or traffic, plus nature). Minimum 2 mono + 1 to 2 stereo even for an empty
    flat; never several layers doing the same job. GHlnEhnvXQc 40:21 to 42:01, 50:00 to 51:00
21. **Fades**: background fade-ins reach full level before the line starts and hide under the dialogue of the
    neighbouring shot; noisy beds need long fades (he shows 12 s), quiet ones can hard-cut on the first loud sound.
    GHlnEhnvXQc 28:03 to 29:21
22. **Scene change**: never a flat cut (it ticks); a hard cut gets a 2-frame crossfade centred on the cut, a
    dissolve gets as long a crossfade as wanted. A background that continues into the next scene goes on A/B tracks so
    each scene has its own fader. Loop short files only with fades at every join. GHlnEhnvXQc 53:21 to 54:00,
    58:05 to 59:00
23. **Crossfade law**: equal gain at scene transitions, equal power inside one file; not equal power on heavy low
    end. GHlnEhnvXQc 57:41 to 58:05

### Phone speakers, mono, low end

24. **Mono for broadband beds** (traffic, wind, crickets that should read as "on location"); stereo only where it
    adds something (moving traffic, reverb). Pure noise, if used at all, in mono; better skip it. Record or choose
    stereo that folds to mono without phasing (XY). GHlnEhnvXQc 47:40 to 48:40, 15:42 to 16:02
25. **Phones cannot play the fundamental of low sounds; add harmonics.** Saturation adds overtones (his example
    120, 240, 480) that the phone can play, and the ear infers the missing low note. Subtle: about 25% wet, or a
    parallel distorted copy blended in, which can then be EQd on its own. 7q1PeGsmhn8 00:21 to 02:40, 03:41
26. **Check on a tiny speaker, then on full range.** Do not just crank the bass until the phone plays it: it will
    overload full-range playback. Deep sub "special effects" will not translate; the key elements must.
    7q1PeGsmhn8 04:41 to 06:00
27. **Phone test with real-world noise**: play the mix on the phone, outside the studio, with a fan or other
    room noise on. One pass shows what is too quiet (lost under the noise) and what pokes out. Skywalker did the
    same with popcorn sounds in the theatre. uB6niANrvEo 32:02 to 34:00
28. **Headphones lie about relative level** (is this sound louder than the last?): check balance on speakers.
    uB6niANrvEo 64:01 to 64:20

### Loudness

29. **Web target about -16 LUFS integrated, true peak -2 dBTP**, TV -24. He leaves 2 dB below -14 on purpose so
    peaks have room, and does not care if YouTube normalises by 2 dB. uB6niANrvEo 47:40 to 48:22, 59:03 to 59:21
30. **Whole-program loudness range**: quiet scenes not below about -31, loud scenes not above about -14 short-term
    (beyond -14 "verging into painful"). uB6niANrvEo 45:21 to 46:02, 58:20
31. **Too dynamic is the worst outcome**: the viewer rides the volume, turning up for dips and down for peaks.
    uB6niANrvEo 30:40 to 31:42, 18:41 to 19:40
32. **Make a louder web version by compression, not by chopping peaks with a limiter.** His bus from -24 to -16:
    threshold -17 dB, ratio 2.3:1, medium knee, slow attack, 100 ms release, 100% wet, makeup 3.2 dB. Get loudness
    right in the session, not with a mastering tool afterwards. uB6niANrvEo 35:02 to 36:22, 48:42 to 49:01

### Most common mistakes (from the four)

- Music and effects over the dialogue, especially sustained beds and drones (rule 13).
- Audible ducking: music drops before the line, viewer hears the move (rule 8).
- Background as a constant noise bed or a room-tone layer under everything (rules 16, 17).
- Backgrounds with no story link, or the same density while people talk (rule 18).
- Too wide a dynamic range, so the viewer rides the volume (rule 31).
- Over-processing dialogue: blanket de-click, de-ess, heavy compression (rule 5).
- Judging balance only on headphones or studio speakers, never on a phone in a noisy room (rules 26 to 28).

## Versus our reel-sound skill (`.claude/skills/reel-sound/SKILL.md`)

| Topic | Skill says | Videos say | Verdict |
|---|---|---|---|
| Order of work | Dialogue first, then story sounds, music, ambience; never fix balance with the limiter | Same (rules 1, 32) | Confirms. Promote toward PROVEN on the next reel |
| Music under speech | 15 to 18 dB under, 20 in hook and key lines | 18 to 34 dB under dialogue peaks for a "quick fix" (rule 10); no figure from the mixer | Consistent. Keep |
| When the duck moves | "Dips just before a word, comes back slowly" | Let the dialogue start, then dip; never let the viewer hear the move (rule 8) | **Conflict.** If: soft piano bed, dip under 6 dB: dip early is fine. If: dense or rhythmic track, or a dip over 6 dB: start the dip on the first syllable (about 100 to 300 ms after). Test both on one scene by ear |
| Rise in gaps | Up to about 8 dB under speech in gaps of 2 s or more | Lift in gaps (rule 11) but no Mickey Mousing (rule 8) | Partial. An 8 to 10 dB swing each gap may read as pumping; cap rises in short gaps (2 to 3 s) at about 4 to 6 dB. GUESS, test |
| Sidechain vs manual | Envelope from `timing.json` (scripted ride) | Manual rides by a person, shaped per line | Our scripted envelope is a ride, not a sidechain compressor: good. Add per-line shaping (late dip on line start) rather than one global rule |
| EQ carve | Not in skill | Carve the voice band out of the music, small amounts (rule 12) | **Add**: a 2 to 3 dB wide dip around 1 to 4 kHz on music and festival beds under speech (phone presence band). GUESS (the video carves 100 to 500 Hz; the higher band is our phone reasoning) |
| Sustained sounds | Festival bed 18 to 25 dB under speech | Sustained beds drive loudness and fatigue (rule 13) | Keep the bed at the quiet end (22 to 25) whenever people talk |
| Room sound | Textured, never looped, from seeded noise or long files, 25 to 35 dB under | Never a brick of noise; pure pink/brown noise gets muted; every layer tied to a cause (rules 17, 19) | **Tighten**: build room sound from recorded, identifiable layers (fan, far crickets, a far vehicle) rather than shaped synthetic noise. Seeded noise only as the faint glue layer |
| Density in gaps | Events with a cause in gaps, never on a word | Dense at scene head, thin while talking (rule 18) | Confirms. Add: open each scene with its densest 1 to 2 s of place sound, then thin |
| Layer count | At most two similar layers, five in all | 2 mono + 1 to 2 stereo minimum, each a different job (rule 20) | Consistent. Add the job labels (tone bed, interesting mono, wide human, nature) to the `SOUND.md` sheet |
| Location crossfades | Equal-power, 0.3 to 1.2 s; pre-lap 0.5 to 1.5 s | 2-frame crossfade on a hard cut; equal gain at scene transitions (rules 22, 23) | Keep equal power when the two rooms are different recordings (uncorrelated); use equal gain when the same file continues. Never a flat cut |
| Digital silence | No digital silence in a designed pause | Head to tail no audible change (rule 15) | Confirms |
| Mono | Mono fold-down check before review | Beds mono or mono-safe stereo (rule 24) | **Add**: make broadband beds mono or near-mono at the source, not just check the fold-down |
| Low end on phones | Keep a 1 to 3 kHz body on hits | Saturation adds harmonics the phone can play (rule 25) | **Add**: for dhol, thuds and low hits, a parallel saturated copy (about 25% blend) so they read on a phone; check it does not boom on headphones |
| Phone check | Phone-sim and mono before any reviewer | Real phone, with room noise on (rule 27) | **Add**: one real-phone pass with a fan running before Sourabh hears it |
| Dialogue spread | Phrase spread 2 to 4 LU after leveling | Dialogue range 12 to 15 LU in film (rule 3) | Ours is far tighter, right for a phone in a noisy room. Keep |
| Whispers | Level per phrase | Clip-gain whispers up (rule 4) | Confirms |
| Loudness target | -14 LUFS, true peak -1.5 to -2, measured after AAC | Web -16, true peak -2 (rule 29); above -14 short-term is "painful" in a film mix (rule 30) | Keep -14 (phones play quiet, Instagram is a loud feed, and part 2 at -14 / -1.8 was accepted). Add a short-term ceiling: no 3 s window louder than about -10 LUFS. GUESS |
| Making it loud | Bus limiter, two-pass loudnorm | Get loudness by gentle bus compression, not the limiter (rule 32) | **Add** an optional glue compressor before the limiter (about 2:1, slow attack, 100 ms release, at most 2 to 3 dB reduction) so the limiter only catches peaks |

Sources: https://www.youtube.com/watch?v=uB6niANrvEo, https://www.youtube.com/watch?v=GHlnEhnvXQc,
https://www.youtube.com/watch?v=7q1PeGsmhn8, https://www.youtube.com/watch?v=lB0F6nO1Heo
