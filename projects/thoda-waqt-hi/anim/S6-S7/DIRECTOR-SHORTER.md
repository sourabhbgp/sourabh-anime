# Thoda Waqt, Scene 7: a shorter ending (director part 2, dir7b, 2026-11-17)

Clock = `audio/S6-S7/timing-v3.json` (t 0 = Scene 5 > S6-01 dissolve centre; music source = t + 167.22 after the walk
edit). Looked at: DIRECTOR-ENDING.md, timing-v3.json, SOUND.md, `mix_s67.py` (music section), and Simple Duet itself
(source 166 to 199 s: level, note onsets, chord per 0.5 s, chroma match for every splice pair in the last phrase).

## 1. Verdict

**He is right. Cut it.** The number is smaller than "10 s" (v3: the laugh ends 13.70, the film ends 20.99, so 7.3 s
of tail), but the feeling is correct. After the head lands on his shoulder nothing new happens: 5.5 s of pull plus a
1.8 s still hold. On a reel that reads as "it's over" and people swipe (the same drop the narrator caused). Option A
kept 20.99 only because the cadence was stuck at 19.19. It is not stuck: the track's last phrase has a clean place to
splice (section 3).

**How short (honest floor, about 4.3 s, not 3):** three things must stay, and they add up to about 4 s:
- **1.4 s on the head on his shoulder.** His own rule from S1: after an emotional action lands, hold it 1 to 2 s
  before the picture changes. The lean lands at 13.6. This is the "thoda waqt" moment: the son stays a little.
- **About 1.8 s of moving away into the house.** This is what makes it an ending and not a cut.
- **About 1.2 s on the last frame while the chord rings.** Ending the music the moment it lands sounds chopped.

At 3 s you would have to give up either the hold on the shoulder or the cadence. I would not drop either. **4.3 s
is my pick.**

## 2. The shorter ending, beat by beat

Unchanged: everything up to 13.70 (both laughs as in v3, lean 13.3, P5 settled 13.6). **P6 (the kitchen wide) is
dropped.** Three plates in 4 s would be busy. P5 is the same pose, and the pull itself gives the "wide".

| t (s) | picture | sound |
|---|---|---|
| 13.6 | P5 settled: head on his shoulder, his closed smile, her soft smile. **Still.** | her laugh tail ends 13.70; bangle 13.9 as now |
| 14.0 | **pull back starts on P5**, crop 92% > 100%, 14.0-15.8, ease in (first 0.5 s nearly invisible) | music rising -19 > -15 |
| 14.84 | (inside the pull) | **music splice** (section 3), unheard under the rise |
| 15.0-16.0 | **dissolve P5 > X** (`S7-03x-v2`, the house from across the lane, warm window): the house fading = the inside melting into the outside | kitchen sizzle and voices thin 15.0-16.0; rain and eave drips come up through the same 1 s |
| 15.0-16.78 | X pulls 90% > 100%, easing out to **stop on the cadence** | music -12 at 16.0 |
| **16.78** | the wide reached, camera stops | **the last chord lands** (-10 > -7 by 17.1) |
| 16.78-17.98 | **last hold 1.2 s**, window light on, drips; 6-frame fade on the last frame | 17.38 one eave drip (0.6 s after the chord, as before); music 0.5 s fade 17.48-17.98 |
| **17.98** | **end** | |

Tail after the last laugh: 13.70 > 17.98 = **4.28 s (was 7.29)**. Scene ends **17.98 (was 20.99): 3.01 s saved**. The
full film is 3.01 s shorter too.

## 3. The music: one more splice, inside the last phrase (no fade, no hard cut)

Simple Duet's ending (source, after our walk edit): the descending last phrase 180.9-186.4, the drop into the soft
chord at **186.41**, the chord rings to ~190, the final C chord 190.3-197. The descent repeats one bar later on the same
harmony (C-E-F, then the chromatic step down): **source 182.06 and 184.47 both sit on a note onset, in a quiet trough
(-26.3 / -26.6 dB), chroma match 0.85.** That is better than the walk edit already in the film (0.72).

- **Splice:** source **182.06 > 184.47** (removes **2.41 s** = one bar of the descent), 0.30 s equal-power crossfade
  centred 0.05 s before the two onsets. In the scene: **t 14.84**, after both laughs, under the rising pull. No line or
  effect sits on it.
- **Result:** the cadence (source 186.41) moves from t 19.19 to **t 16.78**. The phrase still ends on its own chord.
  Nothing is faded or cut mid-phrase.
- **End:** cadence + 1.2 s = **17.98** (was + 1.8). The chord is still ringing at -31 dB re the track, so the last
  0.5 s is a fade (17.48-17.98) under the 6-frame picture fade. It does not stop on a sample.
- Runner-ups if the ear hears a seam: 182.60 > 185.21 (cut 2.61, match 0.84) or 182.90 > 185.59 (2.68, 0.83). Both put
  the cadence about 0.2 s earlier.
- Mix changes (`mix_s67.py`, V4):
  - Add the second splice (`mB` > `mC`, source + 2.41 after t 14.84).
  - `WIDE = 16.78`, `END = 17.98`.
  - Music envelope: -19 at 13.8, -15 at 14.8, -12 at 16.0, -10 at 16.73, -7 at 17.08, fade out from 17.48.
  - `OUTSIDE_UP = qs(15.0, 16.0)`. `AWAY_DB` falls 15.0 > 16.78.
  - Eave drip 17.38.
  - Check the cloth/bangle cue for the head onto his shoulder: it should sit at the v3 lean, about 13.4.
  - Run `check_s67.py`: loudness, clicks at 14.84, and the join with Scene 5, which is unchanged.

  He hears the new audio before any picture work.

## 4. Options (pick first)

**A (pick): 4.3 s tail, P5 > X.**
1. Hold 1.4 s on the head on his shoulder. The pull starts 14.0, P5 > X dissolve 15.0-16.0, X lands on the chord at 16.78.
2. Music: one-bar splice 182.06 > 184.47 at t 14.84. The cadence moves to 16.78, the chord rings 1.2 s.
3. End **17.98**. **Saves 3.01 s** (tail 7.29 > 4.28). No new art; P6 drops out.
4. Risk: the splice is in a quiet, exposed passage. If he hears it, use a runner-up pair. A fade is not the fix.

**B: 3.6 s tail, end in the kitchen (no house exterior).**
1. Same splice and cadence (16.78). Pull on P5 from 14.0, dissolve P5 > P6 (kitchen wide) 15.2-16.0, P6 stops on the chord.
2. Last hold 0.6 s, then a 0.5 s music fade with the picture fade. End **17.38**.
3. **Saves 3.61 s** (tail 3.68 s).
4. Costs the bookend (the film began outside this gate in rain) and leaves the chord barely rung. Not my pick: it ends
   on a room, not on the house at rest.
