# QA: hook-test-v4.1.mp4 (2026-10-26)

Independent QA (reel-qa skill). Render `out/hook-test-v4.1.mp4`, spec `hook-test/HOOK-TEST.md`, sound rules
`hook-test/SOUND-PLAN.md`, clock `hook-test/cues.json`. Deliberate choices in the spec (very dark room, hard cuts,
lightning, face rush filling the frame, F3 hands below y 1500, still mouth under the whisper, 1.2 s planned black,
-16.5 LUFS horror level, a non-Nani laugh on purpose, no sound on the rewind) are judged as executed, not as bugs.
Frame numbers are 0-based at 30 fps (frame N = N/30 s).

## 1. Verdict: PASS (0 critical, 0 major, 5 minor)

All four v4 issues that were asked about are fixed (section 2). The face hit is the single loudest event in the phone
band, +10.0 dB over "Beta" and +5.7 dB over the first laugh. The laughs step down. Nothing sweeps in pitch. The only
pure-black frames are the planned 36 (9.20 to 10.37 s). The card holds 1.77 s.

## 2. v4 issues: re-check

| v4 # | what | v4.1 result |
|---|---|---|
| 2 (major) | bookmark showing through the bangle gap, F3 | **Fixed.** f194, f231 and f255 at 3x to 4x: both bangle stacks are solid, with no white anywhere. The bookmark is fully behind her right forearm. The hair is unchanged: strand gaps still show the dark behind it, not a solid sheet (compared side by side with v4 f270). |
| 1 (major) | hit margin over the whisper, phone band | **Fixed.** Hit -9.9 dBFS, "Beta" -19.9 (200 ms RMS, 250 Hz to 8 kHz, mono): **+10.0 dB** (target at least 8). |
| 3 (minor) | "B" plosive | **Mostly fixed.** The 120 Hz highpass took the low burst in the file down 9 dB. A small residue remains, see #1 below. |
| 4 (minor) | lamp-base "smiley" E3/E4 | **Fixed.** f20 (E4) and f90 (E3) at full size: the vase base is plain, with no dots and no curve. |
| 6 (minor) | F4 nostril hoops | **Fixed.** f270 nose at 2x next to v4 f335: both hoops are gone, and the painted patch is clean with no smudge or seam. The eye catchlights are still there (optional, #3). |

## 3. Issues

| # | timecode | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 7.48 to 7.52 s | minor | sound / voice | A short low burst is left on the "ta" of "Beta" (voice file 0.43 s). In the 20 to 110 Hz band it is -36 dBFS for about 40 ms, 16 dB above the floor around it and about 17 dB under the word. A phone does not play it. On headphones it may be a faint thump in a dry whisper. | Optional: in `mix_hook.py` raise the voice highpass to 150 Hz, or highpass only the voice's 0.40 to 0.47 s at 200 Hz with 10 ms crossfades. Check by ear on headphones first. If it can't be heard, leave it. |
| 2 | doc | minor | doc / numbers | The level numbers in HOOK-TEST.md do not match this render as measured (200 ms RMS max, phone band, mono mix of the MP4's audio): "Beta" -19.9 (doc -16.8), hit -9.9 (doc -6.7), laughs -15.6 / -21.3 / about -32 (doc -12.8 / -20.2 / -38.9). The margins agree (hit over "Beta" +10.0 vs doc +10.2), so this is a measuring-method or file difference, not a mix fault. | Re-measure on the final MP4 and write the method next to the numbers (window, band, file), so the next QA compares like with like. |
| 3 | 8.53 to 9.17 s (f256 to f275) | minor | art / taste | F4's eyes still have round white catchlights. With the nostrils fixed this is the last "surprised cartoon" note on the face, but the face is only on screen 0.6 s. | Optional, only if F4 gets any other fix: flatten the catchlights (dark pupils read colder). |
| 4 | 9.50 to 12.6 s | minor | taste (creator check) | The laugh is a young woman's breathy giggle at untouched pitch (fundamental about 480 to 500 Hz). It is Sourabh's pick and a different voice on purpose. A giggle that high can read as playful rather than menacing on a phone speaker. Spectrogram: natural intonation only, with no sweep, loop or swell (laugh 3b is built without the reversed swell). | No change unless he hears it as light on his phone. If he does, the deeper laugh-4 or laugh-5 triple is already built in `media/sfx/hook-v2/laugh/`. |
| 5 | 9.20 to 10.37 s | minor | taste | The planned black is digital 0 (RGB 0, no grain), while every other frame carries the animated grain. In a feed, 1.2 s of dead black can read as "the video ended" for a moment. The laugh under it covers this, so it is not a fault. | Optional: keep the grain layer over the black at a very low level (RGB 2 to 4) so the frame still feels alive. Skip it if pure black is the point. |

Not flagged (by design): the torch circle in F1 (v4 #5, unchanged; diegetic). The rewind opens on 3 frames of the F4
face out of the black (10.40 to 10.47 s): this is the hook playing backward, and it works as a small second sting.
The 7 flash frames are the 4 lightning first pulses plus 3 reversed lightning frames in the rewind, all designed.
There is no sound on the rewind (spec: the laugh plays there).

## 4. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| 7.22 to 7.90 s | "Beta..." (whisper; cue 7.07 plus the file's lead-in) | F3 (f194 to f255): her inverted face, hands and hair, still mouth (spec: the voice is in your head) | MATCH |

The word ends 0.03 s before line_end (7.93). Rain and bed cut clean at 7.93 to 7.95. The gap 7.98 to 8.51 is -54.9
full band and -59.3 phone band: only room tone.

## 5. SFX on picture

| cue | time | visual event | audio onset vs picture |
|---|---|---|---|
| thunder 1 | 0.50 s (f15) | flash, empty room (E4) | +0.04 s (1 frame) |
| thunder 2 | 1.30 s (f39) | flash, doorway (E1) | +0.04 s |
| thunder 3 | 2.10 s (f63) | flash, near bed (E2) | +0.04 to +0.06 s |
| thunder 4 | 2.80 s (f84) | flash, leaning in (E3) | +0.02 s |
| F2 hands burst | 5.97 s (f179) | forearms out | no sound (plan: near quiet is the scare) |
| rain + bed hard cut | 7.93 s | F3 held | clean |
| hit_rush | 8.53 s (f256) | hard cut to F4, face rush | -0.003 s (5 ms pre-roll), jump of about 50 dB from the gap |
| hit tail | 9.20 to 9.50 s | cut to black | -23 at 9.2, -46 phone by 9.4, then a 0.1 s fade at the laugh |
| laugh 1 / 2 / 3 | 9.50 / about 10.45 / about 11.4 s | black / rewind / rewind end | phone band 200 ms max **-15.6 / -21.3 / about -32**: each step down 6 then 11 dB; tail -40 at 12.2, room floor -60 by 13.4 |
| "3 din pehle..." | 12.20 s (f366) | card | only the laugh's last tail and the room tone |

Phone band (250 Hz to 8 kHz, 200 ms RMS):

| event | level | margin to the hit |
|---|---|---|
| hit | -9.9 | |
| laugh 1 (loudest after the hit) | -15.6 | 5.7 dB under |
| loudest thunder | -19.3 | 9.4 dB under |
| "Beta" | -19.9 | **10.0 dB under** |
| rewind window (laugh 2) | -21.3 | 11.4 dB under |

The hit is also the loudest by momentary loudness: M -6.7 LUFS vs laugh 1 at -13.0. The sample peaks are close (hit
-1.5, laugh -2.0 dBFS), but that is peak, not loudness.

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 13.967 s = cues.json total (419 frames). PASS.
- blackdetect (pix_th 0.02): only 9.20 to 10.40 s, 1.2 s. Per-frame luma: frames 276 to 311 are 0; every other frame
  has a mean of 10.6 or more (the dimmest are the lightning fade tails f26 to f29, f50 to f53, f74 to f77, f99 to
  f102, about 10.6 mean with visible detail). PASS.
- freezedetect (0.5 s): only the planned black. PASS.
- flicker_scan: 7 flash frames (0.5, 1.3, 2.1, 2.8 lightning; 11.57, 11.73, 12.03 reversed lightning in the
  rewind). All designed. Under 3 per second.
- dropout_scan: 15 suspects (15, 39, 63, 84 lightning; 262 to 267 rush scale; 347 to 362 rewind). All looked at. No
  missing layer.
- ebur128: -16.5 LUFS integrated, LRA 16.4 LU, true peak -1.4 dBTP. Matches the spec's horror level.
- silencedetect: none at -45 dB over 1 s, and no digital silence (-80 dB) anywhere. The floor stays under the black and
  the card.
- Text: "3 din pehle..." white Baloo on near-black, x 287 to 793, y 920 to 1001 (about 80 px letters, centred, inside
  every safe zone), on screen 1.77 s (f366 to f418), push about 1.5%. The post UI is unchanged from v4. Latin only, no
  em-dash.
- Safe zones: same layout as v4 (header top y 304, caption bottom about 1444 at the end of the push, bookmark now
  hidden behind her forearm in F3). F3 hands below y 1500 are the accepted exception.
- Not run: `check_framing.py` and `safe_zone_sheet.sh` (no storyboard for this test); measured on the frames instead.

## 7. Cuts, frames, hands

- Every frame was looked at in 7 strips (f0 to f418, brightened 1.5x to 3x for the dark). Clean hard cuts at f15/39/63/84
  (lightning in), each fade-out and cut back, the push (f110 to f149), the UI fade-in, F1 (f149), F2 (f179), F3 (f194),
  F4 (f256), black (f276), rewind (f312), card (f366). No leftover strip, no double exposure, no overlay on the wrong
  shot.
- F4 first frame (f256) at full size: the corners are hair and sari fabric, with no panel edge.
- Hands at full size: F2 (f185) and F3 (f231): 5 digits per hand, palms to camera, thumbs toward the centre. That is
  consistent for arms hanging "overhead" from an inverted body with the palms forward. The bangles are solid.
- Continuity: bangles bright red under lightning and dark maroon in F1 to F4 (different light, as in v4). The post
  caption still reads "nani_ki_diwali is Diwali aa jaun?". That is fine as post text with "Beta..." as the only line.

## 8. What is good (keep it)

- One loud hit after 0.6 s of near quiet. It is clearly the top of the hook in the phone band, and nothing else comes
  within 5.7 dB.
- The ending works as a design: hard cut to black, 0.3 s of the hit's tail, then the laugh. It moves farther away in
  real steps (-15.6, -21.3, about -32) across the rewind into the card, and ends on room tone, never digital silence.
- The fixes are surgical: the bangles, lamp and nostrils changed, and nothing around them moved (hair gaps, caption
  layering and the F4 edges are all as in v4).
- No comic sound anywhere: real thunder on the flash frame (within 1 frame), a dry whisper, a natural laugh with no
  sweep or swell, and no whoosh on the rewind.

Frames and analysis: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/9cba8ade-d0a0-4a18-8871-a8abd408e89f/scratchpad/v41/`
(`full/` every frame, `s1.png` to `s7.png` strips, crops `c230_bm.png`, `c270nose.png`, `c90lamp.png`, `c20lamp.png`,
`cmp_f3.png`; scripts `lv.py`, `plos.py`, `luma.py`).
