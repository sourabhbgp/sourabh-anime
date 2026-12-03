# First half v2: audio and technical QA (AUDIO+TECH reviewer, 2026-12-02)

Render: `media/half1/HALF1-v2.mp4` (80.0 s: Scene 1 0 to 28.0, transition 28.0 to 29.0, Scene 2 29.0 to 55.5,
Scene 3 55.5 to 80.0). Skills: `reel-qa`, `sound-mix`. Times are half time; Scene 3 scene time in brackets
(half = scene + 55.5). Frames are 0-based at 30 fps. Evidence (temporary, rebuildable from the frame numbers):
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel13/46ec2358-d503-4b48-9212-147a05350c77/scratchpad/m/`
(mouth every frame with a green bar where the voice stem is on: `s2-02.png`, `s2-03.png`, `s3-02.png` to `s3-06.png`)
and `.../scratchpad/z/` (`koibaat.png`, `sachmein.png`, `s03cmp.png`, `hands05.png`, `cheek06.png`, `door01.png`,
`door07.png`, `kid.png`).

I cannot listen. Every sound finding is measured (stems, LUFS, band levels), so Sourabh's ear is the final check.

**Verdict: PASS** (0 critical, 0 major, 8 minor, no MISMATCH, no continuity break in my checks). The v2 audio is
bit-identical to v1 (sample diff 0.0) and sample-aligned to `HALF1-mix.wav`, so every v1 sound measurement still holds.
The fix round fixed every v1 technical item it took on and broke nothing I could find. What is left is the Scene 3
reaction beat (not done, timing was locked), two boy mouths that still read closed at phone size, and the placeholder
music's own rests.

## v1 issues: status

| v1 # | Item | Status in v2 | Evidence |
|---|---|---|---|
| 1 | White flash held at 255 then hard cut to the dark kitchen | FIXED | Ramp 55.00 to 55.40 (luma 74 to 231), 2-frame hold at 232 (1663 to 1664), 6-frame fade to the kitchen (1665 to 1670, luma 221 to 53). No white-to-dark snap. |
| 2 | S3-01 door opens in 3 jumps | FIXED | Six drawings at 57.70, 57.83, 57.97, 58.07, 58.17, 58.30 (on 3s and 4s); largest step in the door area 8.3 vs 12.9 in v1. The squeak peak (58.0) sits mid-swing. Still a limited-animation step every 3 to 4 frames, which reads as a swing. |
| 3 | Maa "Le beta, tera tiffin" mouth (major) | FIXED (two small leftovers, #3 below) | Opens with the voice at 60.47 (1 frame early), closed in the 60.83 dip, big opens on "te-ra" and "ti", closed from 62.13. |
| 4 | S3-03 late flaps on "-khein" and "nahi" | FIXED | Open 66.60 to 66.80 under the loud "-khein"; open from 68.27 on "nahi". Mouth closed in all three breaths (63.70 to 64.10, 65.30 to 66.00, 67.03 to 67.17). |
| 5 | Scene 3 reaction beat rushed before "Koi baat nahi" | NOT DONE (timing locked this round) | Unchanged: cut at 68.60, 0.15 s after Maa's last word, he speaks at 69.20. See #1 below. |
| 6 | Boy S3-04 mouths small, "Mummy" closed | PARTLY | The "aa" open is much bigger now (good, 2082 to 2085, 2089 to 2090). "Mu-" is only a dot about 12 px wide at 1080 (2095 to 2098) and "-my" is a closed line under -12 dB voice (2100 to 2104). See #4. |
| 7 | "Sach mein" one open for two syllables | NOT FIXED at phone size | The new "-ein" shape (ee inside the forced smile) is a thin line, the same as closed at phone size (2174 to 2176, voice -13 dB). Only "Sach" visibly opens (2166 to 2168). See #2. |
| 8 | Maa's hands release in two jumps (S3-05) | FIXED | Three steps 2189, 2192, 2195 (73.0 to 73.17); the box-settle SFX (peak 73.20) lands on the last step. |
| 9 | "Thank you, Mummy" barely moves | FIXED | Distinct opens on Thank (73.37), you (73.70), Mu (73.97), my (74.13 to 74.27); closed from 74.30. |
| 10 | Cloth cue with nothing moving | FIXED | His grip changes at 2184 (72.80), on the cue start 72.80. |
| 11 | S3-07 door close jumps | FIXED | Eased swing 78.20 to about 79.35, one leaf texture; the squeak peak is on the swing start. |
| 12 | Music rests (placeholder) | NOT DONE (sound pass) | Same audio. Plus one more rest I measured this round, see #6. |
| 13 | Music masked under the class laughs | NOT DONE (his call) | Same audio. See #7. |

v1 VISUAL #16 (dissolve lengths), checked here because they are cut timing: S2-05 to 06 is now 3 frames
(48.50 to 48.57), S3-02 to 03 and S3-04 to 05 are 2 frames (62.23 to 62.27, 72.73 to 72.77). Clean.

## Issues (ranked)

| # | Time (frames) | Sev | Category | What is wrong | Exact fix | Who |
|---|---|---|---|---|---|---|
| 1 | 68.45 to 69.20 (2054 to 2076) [12.95 to 13.70] | minor (the most important one left) | pace / emotion | Sourabh asked whether Scene 3 now feels rushed. In one place it does: Maa's cloudy-eye line ends at 68.45, the cut to the boy is 0.15 s later and he says "Koi baat nahi, Mummy" 0.6 s after that. The moment his heart breaks has the shortest gap in the scene, so his tears fill while he talks, not in a silence. Everywhere else the flow is good: no long pauses, every line in order, the one held beat (0.9 s before "Achha tha") now shows the wet eyes and the forced smile together. | Add 0.5 s before "Koi baat nahi" (keep the cut at 68.60; move his lines and everything after by +0.5; Scene 3 becomes 25.0 s). The music is one continuous read, so it only needs extending. Needs Sourabh's yes because the timing was locked. | sound + build |
| 2 | 72.13 to 72.60 (2164 to 2178) [16.63 to 17.10] | minor | lip sync (phone size) | "Sach mein": only "Sach" opens (2166 to 2168). The "-ein" shape is a thin line inside the smile, so "mein" looks closed under -13 dB voice (2174 to 2176). | Give "-ein" the small open smile shape (the "fs-aa" at about 60% height) for 2174 to 2176, then the line. | drawing |
| 3 | 60.67 (1820); 62.00 to 62.13 (1860 to 1864) [5.17; 6.50 to 6.63] | minor | lip sync | Maa S3-02: the mouth stays open through the "b" of "beta" (1820, a voice dip to -22 dB), so "Le be-" is one long open (11 frames). At the end the mouth is closed for 4 frames under "-ffin" (-15 to -18 dB). Both are much smaller than in v1. | One closed or half frame at 1820; hold a small open to 1863 and close at 1864. | drawing |
| 4 | 69.83 to 70.17 (2095 to 2104) [14.33 to 14.67] | minor | lip sync (phone size) | Boy S3-04 "Mummy": "Mu-" is a 12 px dot (about 3 px on a phone) and "-my" is a closed line under -12 dB voice. The word reads as a closed mouth on a phone. | Make the "o" for "Mu-" about 1.5x bigger, and give "-my" a small open (2101 to 2103) before closing at 2105. | drawing |
| 5 | 66.03 to 66.13 (1981 to 1984); 67.40 to 67.57 (2022 to 2026) [10.53; 11.90] | minor | lip sync | Maa S3-03: the "slight" shape (lips parted, a dark line) holds 4 to 5 frames under the start of "Meri" and "theek se" (voice up to -9 dB). Not closed (I checked at full size, `s03cmp.png`), but the opens land 2 to 3 frames late there. | Optional: start the open 2 frames earlier on both. | drawing |
| 6 | 68.00 to 68.50; 75.50 to 76.05 [12.5 to 13.0; 20.0 to 20.55] | minor | music (placeholder) | The mix never drops the music: the drawn gain is smooth everywhere (no point more than 6 dB under its running level). But the track itself rests twice in Scene 3. At 68.0 to 68.5 (the end of "dikhta nahi") the music falls to 16 dB under the room bed in 300 Hz to 4 kHz, then a new chord enters on the cut to his face. At 75.5 to 76.05, while Maa holds his cheek after "Thank you, beta", a note decays to -41 dB (9 dB under its running level, 3 dB under the bed) before the next chord at 76.1. On a listen these may sound like "the music stops" at the two most emotional moments, which is the thing he asked never to happen. | For the placeholder: slip the music read by about 0.5 to 1 s, or bridge each rest with a held note (a 0.6 s crossfade from a sustained chord of the same track). For the real score: check that no rest falls under 67.8 to 68.6 or 75.4 to 76.1. | sound |
| 7 | 17.0 to 19.0; 23.0 to 26.5; 37.5 to 40.5 | minor | music masked | Unchanged from v1: under the class laughs the music sits 7 to 20 dB under the laugh beds (300 Hz to 4 kHz) for 2 to 3.5 s, so the viewer will not hear it there. The music level itself never drops. | Ask Sourabh: accept (the laughs are the story) or ride the music up 3 to 4 dB under the 37.5 to 40.5 roar. | sound |
| 8 | whole | minor | loudness | Integrated -14.6 LUFS (target about -14), true peak -1.8 dBTP, LRA 10.7. In spec for a half that will be re-normalised when joined to the second half. The pre-limiter peak of +1.75 dBFS at 16.5 s (the approved Scene 1 laugh) is still 3.65 dB over the ceiling. | Nothing for this half. On the full join: two-pass loudnorm to -14, and tame the 16.5 s laugh on the voice stem. | sound (full join) |

## Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, H.264, 30 fps, 2400 frames; AAC 48 kHz stereo; video and audio 80.000 s. PASS |
| Audio | Bit-identical to v1 (max sample diff 0.0); 0-sample offset to `HALF1-mix.wav`. PASS |
| ebur128 (final MP4) | -14.6 LUFS integrated, LRA 10.7 LU, true peak -1.8 dBTP. PASS (#8) |
| Speech per scene (voice stem, from v1, unchanged) | S1 -11.2, S2 -11.2, S3 -11.3 LUFS: within 0.1 LU. PASS |
| blackdetect (d 0.2, pix_th 0.10) | none. The Scene 1 fade dips below luma 10 for 4 frames (837 to 840) only. PASS |
| freezedetect (n 0.003, d 1.5) | none. PASS |
| silencedetect (-45 dB, 1 s) | none; the beds stay under every pause. PASS |
| flicker_scan | 0 flash frames. PASS |
| dropout_scan | 2 suspects (2158, 2159) = the boy's designed blink in S3-04. PASS |
| check_framing | "ok (all camera scales <= 1.1)". The scenes are python-built, so I checked the frames by eye; no text or overlay in the half, so the safe-zone sheet has nothing to flag. |
| v1 vs v2 picture diff | Changes only where the fix notes say: the fans in S1 (02, 04, 05, 07) and S2, S2-02 and S2-03 mouths, S2-04 ceiling fan, the flash, S3-01 door and latch, S3-02 mouth, S3-03 matte mouths (tiny), S3-04, S3-05 hands and face, S3-06 hand and gold eye, S3-07 door. Nothing else moved. |

## Music continuity (his rule: never drops, only lowers)

- One read of "At Rest" (placeholder, CC BY) from 0.7 s for the whole 80 s; no fade to silence at 28.0, 29.0, 55.2 or
  55.5; no two tracks overlap anywhere. The drawn envelope only lowers (deepest: the Scene 2 lid, 4 dB over 2 s;
  Scene 3 cheek at -18 under speech).
- Measured on the music stem in 0.5 s windows against its own running median: dips over 8 dB only at 8.5 (approved
  Scene 1), 68.0 and 75.5. All three are the track's own rests, not the mix (#6).
- Music over the room bed (300 Hz to 4 kHz): over it in Scene 3 wherever there is no line (74.0 +6 dB, 76.25 +6.9,
  77.0 +3.0); under it at the laughs (#7) and the two rests (#6).

## Cuts and joins (detected)

| Join or cut | Detected | Note |
|---|---|---|
| S1 cuts | 1.70 d, 5.53, 11.80, 15.47 d, 19.93, 22.80 d | as v1 |
| S1 fade, transition | fade 27.70 to 28.00, black 839, up 28.03 to 28.23 | music held across; no audio step |
| Transition > S2 | dissolve 30.0 to 30.9 into S2-01, cut 31.20 | clean |
| S2 cuts | 31.20, 33.93 (bench scrape), 36.20, 44.27, 48.50 to 48.57 (now 3 frames) | clean |
| S2 > S3 | flash ramp 55.00 to 55.40, hold 2 frames, fade into the kitchen 55.50 to 55.67 | FIXED (v1 #1) |
| S3 cuts | 59.20, 62.23 to 62.27 (2 f), 68.57 to 68.67, 72.73 to 72.77 (2 f), 74.53 to 74.60, 76.97 to 77.07 | on plan |

No clicks at the joins (same audio as v1, scanned then).

## Say-see sync

Mouths closed in every silence in every changed shot (S2-02, S2-03, S3-02 to S3-06). The only open mouth in a
silence is the boy's slight open for the planned in-breath in S3-05 (73.13 to 73.40).

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 3.18 to 17.37 | Scene 1 lines | approved drawings, only the fans changed | MATCH (approved) |
| 31.27 to 34.15 | BULLY: Abey, teri mummy ne phir koyla bhej diya? | S2-02; open shapes on "teri" and "phir koyla bhej diya", closed in the dips 31.67 to 31.73 and 32.80 to 32.87 | MATCH |
| 34.07 to 38.5 | KID2: Oye, sab dekho! Iska khaana phir jal gaya! (laugh) | S2-03; opens with the voice on "Oye" (33.93), closed in the 35.47 to 35.67 dip | MATCH |
| 60.43 to 62.13 | MAA: Le beta, tera tiffin. | S3-02, she turns and holds it out | MATCH (#3 small) |
| 62.60 to 68.45 | MAA: Maaf karna beta... kal bhi jal gaya tha na? ... Meri aankhein... ab theek se dikhta nahi. | S3-03 close; opens 1 frame before the voice; eyes down (03b) at 65.57 before "Meri aankhein" | MATCH (#5 small) |
| 69.20 to 70.24 | BOY: Koi baat nahi, Mummy. | S3-04, tears filling, gold eye picture left | MATCH (#4, #1) |
| 71.14 to 72.60 | BOY: Achha tha. Sach mein. | S3-04, eyes close flat 70.33, reopen 70.77, forced smile 70.90, a tear on the lid from 72.10 | MATCH (#2) |
| 73.40 to 74.47 | BOY: Thank you, Mummy. | S3-05, he holds the bundle | MATCH |
| 75.03 to 75.87 | MAA: Thank you, beta. | S3-06, her left hand reaches 74.55 to 75.50 and cups his cheek; mouth opens 1 frame late (75.10) | MATCH |

## SFX on picture (Scene 3)

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| burner, sizzle high then down | 56.6 to 58.4 | flame high, then calmer | OK |
| door squeak (open) | 58.0 peak | the swing runs 57.70 to 58.30 | OK, mid-swing |
| gamchha rustle | 59.45 to 60.75 | she turns and holds it out | OK |
| sizzle off | 68.6 | cut to the boy | OK |
| cloth on the knot | 72.80 | his grip changes at 72.80 | OK (fixed) |
| tiffin settles | 73.20 peak | her palms finish sliding out at 73.17 | OK (fixed) |
| bangles | 74.80 | her left hand rising (74.75 to 74.95) | OK |
| sizzle back | 77.0 | cut to the doorway | OK |
| door squeak (close) | 78.20 peak | the leaf starts its eased swing at 78.20 | OK |

## What is genuinely good (keep it)

- The music never drops in the mix: one read, a smooth lowering-only envelope, no join holes.
- The file is clean: no black, frozen, flash or dropout frames, audio exact, speech level equal in all three scenes.
- The flash into the kitchen now ramps and fades like the reference.
- Every mouth is closed in every silence, and Maa's S3-02 and S3-03 sync is now on time.
- The door swings, the hand release, the cloth grip and the box settle all land on their sounds.

## Top fixes in order

1. +0.5 s before "Koi baat nahi" so his tears fill in a silence (#1). Ask Sourabh first (timing was locked).
2. Bridge or slip the placeholder music so it does not rest at 68.0 to 68.5 and 75.5 to 76.05 (#6).
3. Boy mouths at phone size: an open on "-ein" (#2), a bigger "Mu-" and an open on "-my" (#4).
4. Maa S3-02: close on the "b" of "beta", hold the "-ffin" open to 62.10 (#3).
5. Laugh masking and the 16.5 s pre-limiter peak at the full join (#7, #8).

**Score: 8/10.** On sound and file it is ready; a first-time viewer would stay and feel it. What keeps it from a 9 is
the cloudy-eye to tears beat still coming too fast, and two of the boy's words that look closed on a phone.
