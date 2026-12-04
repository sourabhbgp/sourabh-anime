# Reel 14 Darwaza: emotion and pacing plan (analysis only, 2026-12-04 night)

Sourabh: "The pacing is fast... to build the emotions we added background music and pacing in a better way." Then:
"Everything should be slow and emotional... When the son leaves, the mother gets emotional, eyes get wet. Wherever
emotion should come out, the background music and the emotion are missing."
Measured: ffmpeg frame-difference transition detector, catching cuts and dissolves (scratch `bench/vid.py`), plus the
voice and music stems of reel 13 and our build JSONs. Reel 4's voice stem does not match its posted cut (correlation 0.27),
so for reel 4 only shots and silences are measured.

## 1. Benchmarks vs ours

| | Reel 4 part 1 (final-instagram-c, 140.8 s) | Reel 13 Poora (poora-final, 129.5 s) | Ours r2 (hook+S2+S3, 31.8 s) |
|---|---|---|---|
| Picture changes per 10 s | 4.3 | 2.6 | 7.2 (S2 alone 12.7, S3 5.3) |
| Median / mean change | 2.0 / 2.35 s | 3.4 / 3.9 s | 1.0 / 1.4 s (S2 median 0.65 s) |
| Shots 4 s or longer | 6 (ending hold 14.6 s) | 12 (longest 14.2 s) | **0** (longest 3.6 s, hook H9f) |
| Speech share | n/a | 33 %: 2/3 of the reel is faces, objects and music | about 55 % of S3 |
| Gap after a key line | n/a | 5.9 / 11.0 / 13.8 / 14.1 / 22.1 s with no speech (score carries them) | -0.02 s ("gale toh", he cuts in), 1.2 s (empty step + slam), -0.25 s (tease, his laugh overlaps), 0.9 s (end) |
| Held face after a beat | box on the table held from morning to evening | key face holds 3 to 6 s | tease face 3.0 s (0.3 s before she speaks), switch smile 1.2 s |
| Silences | hook: dead silence 5 to 8 s and 13 s (spoon drop), then the bed | none: the bed never drops below about -35 dB RMS | hook tail room tone only; S3 has 1.2 s of lane |
| Music | none in the hook; enters after the rewind and runs to the end | in by 1.5 s, one bed to 129 s, -21 to -35 dB RMS; rises at 42, 53-56, 90-92, peak 103-112 (the cry), worst dip 4.5 dB | **none** |

Verdict: the picture changes 3x as often as Poora and 1.7x as often as part 1, no shot is held, and no music carries feeling.
The fix is fewer pictures and longer holds on HER face, not slower lines.

## 2. Where ours rushes (r2 reel clock)

- Hook H1 hope face 0.57 s; H9f floor face 3.17-6.73 s. The hook stays fast by design (Sourabh approved 3.8 s to the thud).
  **Tail needs air:** hold her still floor face 0.7 s after the hand stops, before the bloom (6.73 > 7.43).
- S2 shoes (04) **0.9 s** in the join (the plan said 2.0 s and the script says HOLD 2.0): the join ate it. Her catch (02d) 1.0 s.
  The bell dies at 11.73 and the giggle comes 0.4 s later: no beat for the silence.
- Time-lapse 2.93 s of day/night cycling: rejected (replaced by the 3-step ageing, see 4).
- S3 "gale toh" > "Mummy, flight": he cuts in at -0.02 s (right, it is his rush), but we never see HER face while he refuses.
- S3 shot C (him walking off) 0.67 s; D (her arms open on the empty step) 1.2 s: the scene's main image is the shortest.
- S3 slam > tease 0.3 s: no time for the hurt to land before she covers it.
- S3 switch: smile 1.2 s, then the scene ends: no time to feel what the switch means.

## 3. Sourabh's scene 3 direction, judged

- **Right:** she holds it together in front of him; wet eyes under the tease (the forced-smile-wet-eyes recipe, PROVEN on
  reel 13 S3-04: the voice stays light, the eyes tell the truth). Switch = wet-eyed smile, not a plain smile. Agreed.
- **Wrong place for the long hold:** the cab door shuts at S3 9.2 s and she still TEASES him after it (he answers from the
  window). A long break on the slam spends the cry before the line that pays it ("ungli nahi hataunga" landing on the
  switch), and two long holds 8 s apart stop the scene. Do: a SHORT break on the slam (2.2 s, he is in the cab and cannot
  see her), she swallows it into the tease; the LONG hold goes at the end, after the cab is gone, on the switch.
- **End on the break, not on the smile:** the wet smile at the switch fails into pressed lips (05c). Scene 4 opens on her
  back looking at the plane: from a breaking face that cut aches; from a smile it is just a transition.
- **No falling tear in scene 3:** eyes brim (lower lids full, glistening), no drop. Scene 4's planned one tear (S4-03b,
  relief on the call) becomes the reel's first tear, and the later scenes (calls stop, the door at the end) need room to
  grow (heartbreak memory: one small drop only at the end of a beat). If brimming does not read at phone size, one small
  drop at the very end of 05c, and drop S4-03b's tear instead (one tear per 20 s at most).
- **Push-back on "everything slow":** HIS shots stay short (memory: he gets short shots, she gets long ones); scene 2's
  happy beats stay brisk; slowness goes only where her feeling is. Padding a giggle is junk.

## 4. Beat by beat: where emotion comes out, her face, hold, music (new reel clock)

| # | Beat | New time | Emotion? Her face | Hold | Music under it |
|---|---|---|---|---|---|
| H1-H5 | hope, fall, thud | 0-3.17 | hope (H1, approved), pain | as approved | none (script rule, part 1 did the same) |
| H9f | on the floor, hand to the light | 3.17-7.43 | YES: approved face; +0.7 s still before the bloom | 4.3 s | none; the score's first note in the bloom (6.4), from nothing, very soft |
| S2-a | empty young hall, the same bell | 7.43-8.23 | no | 0.8 s (two dings: "the same bell") | theme starts warm, low (memory, not happy-music) |
| S2-b | her to the door, bolt | 8.23-10.03 | light (half cross half laughing) | as drawn | -15 dB under the bell |
| S2-c | "Ghanti tod doge kya! Ungli hatao!" over her shoulder on him | 10.03-13.03 | no (his grin) | 3.0 s | ducked 15-18 dB |
| S2-d | switch: press, lift, bell DEAD | 13.03-14.33 | no | +0.6 s of silence after the bell dies (14.33) | music holds one soft note through the silence |
| S2-e | jump into her arms, her laugh (02c, 02d) | 14.33-16.53 | YES, joy: 02d her laughing face with him in her arms 2.0 s (the love we will lose) | 2.0 s | up a little after the chuckle |
| S2-f | his school shoes on the tile | 16.53-19.53 | YES (object): 3.0 s push | 3.0 s | **rise 1**: up to about 8 dB under dialogue level |
| T | the hall ages: S2-00-plate-up 1.0 s > 0.7 s dissolve > S2S3-a2 1.0 s > 0.7 s dissolve > S2S3-a3 0.6 s | 19.53-23.53 (4.0 s) | YES (objects): shoes grow, his photo appears, paint dulls | 4.0 s, not 3: each state needs about 1 s to read the photo at phone size, each dissolve 0.7 s so nothing pops | **rise 2**: the theme alone, the years; no bell, no whoosh; under it the cab idle fades in at 23.0 |
| S3-1 | over her shoulder: trolley, honks, "Beta, ek baar gale toh..." (01a) | 23.53-26.73 | her back (hopeful in the voice) | 3.2 s (0.5 s more lane before the line) | ducked; held low under the honks |
| S3-2 | NEW front: her arms open as he says "Mummy, flight chhoot jayegi!" (S3-02f) | 26.73-28.73 | YES, level 1: smile stalls, brows lift, eyes glisten | 2.0 s | ducked |
| S3-3 | her feet, his hand barely touches ("Pahunch ke phone karta hoon") | 28.73-30.73 | no (the gesture) | 2.0 s | ducked |
| S3-4 | her back, arms open on the EMPTY step (03a); shot C cut | 30.73-33.23 | YES (body): arms open on nothing, wheels fading | 2.5 s (was 1.2) | rises in the gap, 2.5 s ramp |
| S3-5 | SLAM > front: her face breaks (NEW S3-03c) | 33.23-35.43 | YES, level 2: arms half down, brows up and together, lips pressed, chin up, lower lids filling | 2.2 s, lane + idle only | **rise 3**: one held soft phrase |
| S3-6 | she covers it: "Aaoge toh ghanti aaram se bajana!" (03b CHANGED: wet eyes) | 35.43-38.43 | YES: tease smile small, eyes wet the whole line (8-frame features dissolve from 03c) | 3.0 s | ducked 15 dB |
| S3-7 | cab window: laugh, "Bilkul nahi! Jab tak daantogi nahi," (04f/04g > wide 04c, the cab goes) | 38.43-41.73 | no (his rush, his shots short) | 1.5 + 1.8 s | ducked, the cab pulls the lane away |
| S3-8 | "ungli nahi hataunga!" lands on the switch: 05a (CHANGED: wet) > 05b (CHANGED: wet-eyed smile) | 41.73-44.73 | YES, level 2: eyes to the switch, then the smile with wet eyes | 1.0 + 2.0 s | up as the line ends |
| S3-9 | the smile fails (NEW S3-05c + catch) | 44.73-48.23 | YES, level 3 (peak of the act): lips press, brows up hard, eyes brim to the edge; ONE mouth open-close on a breath catch, then still | 3.5 s, slow push only | **swell (scene 3 peak):** solo line opens, no drums; carries over a 12-frame dissolve into scene 4's sky shot |

Totals: hook 7.43 s (+0.7), scene 2 12.10 s (was 7.9), time jump 4.0 s (was 2.93), scene 3 24.7 s (was 14.2): **48.2 s** vs
31.8 s. Camera shots without the hook: 14 in 40.8 s = 3.4 per 10 s, between Poora and part 1; four holds of 3 s or more.
Lines keep their recorded speed: every added second is a face, an object or the score breathing.

## 5. Music plan (one continuous score, reel-wide)

- **Track:** default = Sourabh's own 2026-11-22 pick for Darwaza: "bansuri, raga Bhairav alap, by Prithoo" (Wikimedia
  Commons, public domain; reel six's music, his override of the no-reuse rule for this story). A free alap has no beat
  and no drums (explosion-is-emotional) and sits under held faces. Fallback if he wants a fresh track: one Gemini Lyria
  instrumental (solo bansuri over tanpura and soft low strings, about 60 BPM, no percussion, builds at about 0:20 and 0:45).
- **Map:** no music 0-6.4 (hook) > first note in the bloom > warm and low under scene 2 (it plays memory, not fun) >
  rise 1 on the shoes > rise 2 carries the time jump alone > ducked under scene 3's lines > rise 3 on the slam break >
  ducked under the tease and his laugh > swell on the switch and 05c > on into scene 4 (its sky shot is a continuation,
  not a new cue).
- **Mix rules (smooth-music, reel 13):** one bed, one mix for the whole reel, scene previews sliced from it; duck 15-18 dB
  under speech, about 8 dB under dialogue level in gaps; changes on 2.5-3 s qsin ramps; never a hard stop and never more
  than 8-10 dB below its running level (bridge the alap's own rests with a held note 3 dB under, as `reel13
  sound/half1/build_half1.py`); a measured dip table before he hears it. The bell, the slam and the cab stay on top.

## 6. Frames (ids, one line each)

NEW (all on plate B, the front porch camera of 03b/05a; features-only edits on a locked head where noted):
- **S3-02f**: Mummy 48 in the doorway, arms wide open, his shoulder soft at the near edge; hopeful closed smile stalling, inner brows up softly, eyes glistening (shine only, lids not yet wet).
- **S3-03c**: features-only edit of S3-03b (same body, arms half down): brows up and together, lips pressed, chin pushed up, lower lids filling and glistening, eyes on the cab off-frame.
- **S3-05c**: features-only edit of the new S3-05b: smile gone into pressed lips, inner brows up hard, eyes brimming to the edge with one bright line on each lower lid, no falling tear.
- **S3-05c-catch**: S3-05c with the lips parted a little (one breath catch, open-close once).

CHANGED (approved frames whose emotion must change):
- **S3-03b** and **S3-03b-m-closed**: add wet eyes (lower lids wet, glistening) under the same tease smile; mouth and pose unchanged (his direction: eyes wet while she smiles).
- **S3-05a**: add the same wet eyes (continuity: her eyes cannot go dry between 03b and the switch).
- **S3-05b**: wet-eyed smile: keep the mouth small and closed, push the inner brows up harder (a smiling mouth makes eyes read happy at phone size).
Every crying prompt carries "no red rims, no red under the eyes, no blush" and the age line (about 48).

UNCHANGED: hook (all), scene 2 (all: timing only, 02d held 2.0 s and the shoes 3.0 s), S3-01a, S3-02b/02c (feet),
S3-03a (empty step), S3-04f/04g/04c (cab), S2-00-plate-up / S2S3-a2 / S2S3-a3 (the ageing, already briefed). DROPPED from
the cut: shot C (him walking off, 0.67 s).

Next, in order: he approves this plan > draw the 4 new + 4 changed frames (one Studio round) > retime builds S2/S3 from
the new clock > the score mixed over the whole joined cut > he watches.
