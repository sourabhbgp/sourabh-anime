# Darwaza r13: own check (BUILD-R13-BRIEF.md, 2026-12-08)

Video: `video/r13/darwaza-r13.mp4` (copy at `~/Desktop/darwaza-r13.mp4`). Length 166.033 s, 4981 frames at 30 fps
(r12 was 161.967 s: the flight adds 5.67 s, her chair shot loses 1.6 s of listening, net +4.07 s). Loudness and the
checks are at the end.

Build files (r12 and the sound agent's files untouched):
- `video/r13/build_r13.py` (picture, imports r12), `video/r13/h6_r13.py` (the S6 echo boys' in-betweens, 4 frames),
  `video/r13/splice_r13.py` (puts them in and muxes the sound), `video/r13/check_r13.py`, `video/r13/strips_r13.py`
- `video/r13/mix_flight_r13.py`: the sound agent's r13 stems + the airport kit + the plane, on the r13 clock >
  `sound/r13/reel-r13-flight.wav`, `sound/r13/stems-flight/`, `sound/r13/reel-r13-flight.json`
- `video/r13/measure_r13f.py`: Whisper on every line of the final mix > `sound/r13/whisper-r13-flight.json`

Clock: r13 = r12 before 41.167 s (frame 1235, the S3 > S4 cut); the flight 41.167-46.833; r13 = r12 + 4.067 s after.

## Sourabh's r12 notes

| # | Note | Done? | How |
|---|---|---|---|
| 1 | Restore the flight (abroad, not another city) | done | 5.67 s at the S3 > S4 cut: hard cut from her wet face to her at the dusk porch looking up as the plane crosses (0.67 s), a 0.7 s sky-into-sky dissolve, the jet above the clouds sliding (1.3 s), hard cut to the snowy airport (3.0 s: snow falling in two depths, breath puffs, "Mummy! Pahunch gaya!" DIRECT with lip flap from the kit's own line, 1.0 s after the cut), hard cut to her chair: she exhales, hand to her chest, "Aur haan, khaana bhi kha liya!" stays phone voice. The plane's rumble leads the first cut by 0.3 s; the airport bed (gust on the cut) ends with a 20 ms fade; her room comes in on the chair cut. Her keypad ringtone (r12's lead for the old cut) is rebuilt and subtracted (-18 dB in its band). The phone copy of line A is gone (-112 dB left). The score runs under the insert: one 4.07 s repeat, joined at 41.39 s where the score matches best (0.6 s equal-power). |
| 1b | Length: trim set-up, never an emotional hold | partly | Only her chair shot's first 1.6 s (listening to line A, now on the airport; it was a flagged still stretch). Nothing else was trimmed: net +4.07 s. |
| 2 | Beta 30 exhausted (every frame of him in scene 5) | done | art13b's ten drawings (S5-02a/b/c, the colleague walk-in w1-w3, S5-03a/b/i/c) as region patches on the hd plates, gain matched. The 03a/03b mouth swap still works (both carry the same face). |
| 3 | The S9 corridor walk (cut-out, halo, floating) | done | No cut-out and no scaling: art13b re-staged him STANDING by the snowy window (S9-01s, drawn on the corridor). "Mummy, two minute hain bas" flaps on his own mouths (m1 open, m2 half) from the new take. Back on him after her shot: smile for 6 frames, a 10-frame features dissolve to the faded smile (f) as "Seedha ghar aana" starts, then brows up (b) at 106.4 s. Snow falls behind the glass. The r12 walk code is not used. |
| 4 | Sound perspective + new takes | done | sound13's stems and mix as they are (perspective on every line, five new takes). Lip flap re-timed to the new takes on each scene's own clock: "Haan haan" (151 frames), "Suno! ... Tumhare saath" (124), "School ki chhutti" (85, with her new mouths), "Aa gaya!" (88), his "two minute" (73, standing). |
| 5 | Every art13 drawing | done | Table below (12 items, all in). |
| 6 | Blind r12 judges | partly | Code fixes done; art and script items listed below. |

## art13 (ART-R13-BRIEF.md), where qa-visual asked

| # | Item | Done? | How |
|---|---|---|---|
| 40 | S10-15 his sob face + her pallu wipe | done | S10-15-sb is the plate under "Ghar jaiye, Beta" (her mouth keeps flapping: her mouth box is cut out of every patch). Two wipe strokes down his cheek, p1 > p2 > p3 on twos, a 12-frame hold, back up p2 > p1, at the same two moments as r12. (w1-sb / w2-sb are not used: p1-p3 carry the stroke.) |
| 42 | Eye line down the lane | done | S10-16a-e, 16b-e, 17-e replace the plates; the last sobs use 17-sob-e. |
| 22 | S7 "Beta...?" head rise | done | H0 > r1 > r2 > H1 on threes (r12's whole-head Hi swap is gone); the bump is on both. |
| 39 | S7 floor face close, still | done | A slow blink in the hold after "ungli kyun hata li?": k1, k2 held 11 frames, k1, open (on threes). |
| 26 | S9-02 her mouth on "School ki chhutti" | done | Closed (m1) and half (m2) on her own face, the open laugh = the plate, from the new take. |
| 34 | Two-shot: arm and head pops | done | 8 frames before 11b: a1 > a2 > a3 (her arm) and h1 > h2 (his head) on twos, then 11b. |
| 12 | Cab wave | done | w1 > w2 > w3 > w2 on threes through "Bilkul nahi!" (hand region only; his mouth flap stays). |
| 7 | Trolley: one swap then frozen 1.7 s | done | 01a 14 frames > the step (st) 10 frames > the tug (tg) to the cut. |
| 19 | Lane boys' one-frame swaps and plate jumps | done | S6 echo: i1, i2 on twos before the turn (registered to the as-built hook frames, `h6_r13.py`). S8-05: j1, j2 on twos, then 05b-L; S8-06: j1, j2, then 06b-L; every body pasted on its shot's ONE locked hd plate (05a, 06a), so the house no longer jumps. |
| 8, 27 | Grey streaks | done | S3-02f-gr (and the breath drawing -br-gr); S9-04a-d-gr. |
| 4 | The switch | done | S2's switch is the brass box: S2-02a/b-sw (door shots) and S2-03 plate/a/b-sw (the press close-up). |
| 11 | Scene 3 tease and peak faces | done | S3-03b-wet (+ its closed mouth), S3-05c-cu-pk. r12's late lower-lid catch on 05c is dropped (it was drawn on the old face and would undo the peak). |

## Blind r12 judges

| Note | Done? | How, or what it needs |
|---|---|---|
| S9 "treadmill" walk, 95-104 s (judge 1), corridor made me want to skip (judge 2) | done | Re-staged standing (note 3). |
| 146-149 s the bow wide fully frozen (judge 1) | done | The camera is no longer locked on S10-14: r11's slow push again, on top of the drawn bow and sob lifts. |
| 2:00 the doorbell wall holds with nothing moving (judge 2) | done | Two soft moth shadows from the porch lamp cross the wall (10 % dark), with the breathing lamp light. |
| 36-47 s long sad face then the phone (judges 1 and 2) | done | The flight now breaks it; the chair's listening head is cut; the peak face is new. |
| The bruise is gone at the door (117+ s, both judges) | needs art | The scene 10 plates have no bump (an S10 bump ledger). |
| 120-122 s she opens the door onto an empty path (judge 1) | needs art | S10-06 (the rebuilt door from inside) shows no one outside: draw him in the doorway. |
| 105-110 s his close-up nearly still (judge 1) | needs art | A breath or blink pair for S9-04; it has snow and features dissolves only. |
| 0:06-0:12 the schoolboy frozen at the door (judge 2) | needs art | A heel bounce or fidget for S2-02a/b. |
| 2:27 her hand-on-heart close near-frozen (judge 2) | needs art | A blink for S10-16a/b-e. |
| 67 s the hook replayed frame for frame (judge 1 thought it looped; judge 2: a callback, but recycled) | not done (his call) | An edit choice: a different angle of the fall, or a shorter echo. |
| Dementia unclear until "aap kaun" (judge 2: one beat around 1:15); who the kids are (judge 1) | not done (script) | A script beat; his call. |
| The single grey streak looks like a costume (judge 2) | needs art | Also on the new standing S9-01s. |
| "Bhaag bhaag" sounds dubbed (judge 2) | not done (sound) | A new take for the lane boy. |
| Add Hindi captions (judge 1) | not done | House rule: no Hindi subtitles. |
| Cut to about 1:50 (judge 1) | not done | His rule: emotional holds keep their time; only set-up was trimmed. |

## Checks

**Loudness** (final MP4, after AAC): -14.0 LUFS integrated, -1.8 dBTP. No 10 ms hole under -70 dBFS in the mix.
Mix: `reel-r13-flight.json` (phone A removed to -112 dB, the ringtone -18 dB in its band, the score's repeat at 41.39 s,
spectral distance 0.68 against a median 1.36).

**Whisper** (`whisper-r13-flight.json`, large-v3-turbo, every line on the r13 clock: mono, phone band, phone + noise):
- The airport line "Mummy! Pahunch gaya!" (now DIRECT): 1.00 / 1.00 / 1.00.
- Mono and phone: every line the same as the sound agent's `whisper-r13.json` (the splice changed nothing).
- Phone + noise: 30 of 34 the same or better. The 4 lower ones ("ungli" 0.94 > 0.88, "aap kaun" 0.89 > 0.73, the s8 boy
  and s8 m1) are the noise draw: the noise sequence moved when the line list changed (one line out, one in), and their
  mono and phone passes are unchanged. Weak in both, from the takes: the hook, "Beta...?", the crying, s8 per-line rows
  (overlapping windows, as the sound agent wrote).

**Optical flow, push removed** (`check_r13.py`, as r12; `check/motion.log`). Still stretches over 1.5 s (r13 s):

| r13 s | Length | Shot | Why it stays |
|---|---|---|---|
| 48.6-52.1 | 3.5 s | S4 relief hold, tear | Emotion keeps its time (as r12); dust motes. |
| 66.7-68.4 | 1.8 s | S5-05 phone in lap | The dead line is the beat; the screen goes dark. |
| 96.1-97.6 | 1.6 s | S8-07 her alone at the gate | Lamp and moths (below the measure). |
| 103.5-105.0 and 105.9-108.5 | 1.6 s + 2.6 s | S9 standing (new) | The re-stage (his rule): face changes (smile fades, brows up) and snow are below the measure. |
| 110.0-114.5 | 4.5 s | S9-04 his close | Emotional hold; needs a breath/blink drawing (judge 1). |
| 141.3-143.6 | 2.4 s | S10-11 two-shot after "itna sa" | Her small mouth flap; as r12. |
| 156.7-158.6 | 1.9 s | S10-15 after the second wipe | Her mouth flaps under "Ghar jaiye". |
| 162.2-165.0 | 2.8 s | S10-17 the last picture | The designed ma (sobs, moths into the fade). |

Gone from r12's list: her chair listening (cut), the S7 floor face (the slow blink), the S8 boys mid-laugh (in-betweens),
S9-02 her on the phone (her mouths). Identical-frame runs: one, 4 frames at 124.0 s (a locked door shot, moths below the
measure). No 1-frame luma spikes. Cuts: 66.

**Frame by frame at 2x** (`check/strips/`, 28 strips at 360 x 640): every new cut, the flight, every new swap and every
moved lip line. Seen: the S3 > plane and airport cuts are clean; the airport flap opens on "Mummy!" and closes after
"gaya!"; S9 standing flaps on his line; her S9-02 mouth closes and opens; the head rise, the blink, the boys (S6, S8-05,
S8-06), the arm and head in the two-shot, the pallu strokes all step on twos with no ghost. One soft spot: the two-shot's
a3 > 11b step is small but 11b is its own drawing (the face and scarf settle by a few px).

**Pasted edges** (full-resolution crops of the S5 face, the pallu hand, the S8 boy, the S9 mouth, S9-02's mouth, the cab
wave): no halo or seam. The S5-03a/03b exhausted patch covers most of the frame (the drawing was edited whole), so
those two shots are the 941 px drawing upscaled, gain matched: a touch softer than the hd plate, not visible at phone size.

**Time**: over the 3 h box (the render took about 50 min, slower while Whisper ran beside it).

## What he should look at
1. The flight (41.2-46.8 s): her at the porch and the plane, the jet above the clouds, the snowy airport with his
   line direct, then her relief. Is 5.7 s right, and does the score's repeat at 41.4 s sound seamless?
2. Beta 30 exhausted (about 54-66 s): the under-eye lines at phone size.
3. The S9 re-stage (97.7-108.5 s): him standing at the snowy window, talking, then his face changing. Is a still,
   talking figure alive enough there?
4. The pallu wipe and his sob face (154-158 s), and her eyes down the lane (159-166 s).
5. The voices that moved away (the cab line at 33.7 s, "Mera Beta nahi dikha" off screen at 90 s) and the new takes.
6. Still open, needs art: the bruise at the door, him visible when she opens the door (124 s), breaths/blinks for the
   S9 close, the schoolboy at the door and her hand-on-heart close; the hook echo that reads like a loop (his call).
