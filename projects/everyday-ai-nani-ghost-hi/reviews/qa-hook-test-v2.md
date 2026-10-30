# QA: hook-test-v2.mp4 (2026-10-26)

Independent QA, reel-qa skill. Spec: `hook-test/HOOK-TEST.md` (its listed exceptions judged as choices, not bugs).
Timecodes are global in the comparison file (version A hook starts at 1.00, version B at 15.03). Frame numbers at 30 fps.

## 1. Verdict: FAIL

0 critical, 4 major, 3 minor-but-should-fix, 3 nice to have. No unplanned black, frozen or flashing frames; loudness
and peak pass; voice clear and not clipped. v1's complaint is fixed: frame 0 of each version is a plain full-screen dark
room, no card, no UI, no radial glow or vignette anywhere until the push-back (frames 140 to 175 checked one by one).
It fails on more than 3 majors: a still mouth under the whole line, the double exposure in the E3 decay, card UI drifting
under Instagram's UI during the B4 push, and straight shoulder edges on the cutout.

## 2. Issues (by time)

| # | timecode (A / B) | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 1.00-1.50, 1.73-2.30 etc. (f30-44, 54-68) / same in B | nice to have | framing / frame 0 | Between flashes the room is mean luma 25 (limited range, black = 16), and only the candle reaches above 100. On a phone at normal brightness frame 0 and the gaps between flashes read as a black screen, not as a "dark but visible" room. | Lift the dark grade by about +8 to +10 luma in the mids (target YAVG 33 to 36) so the bed and door edge read faintly. Keep the shadows at RGB 10 to 18. |
| 2 | 4.17-4.47 (f125-134) / 18.20-18.50 | **major** | double exposure | The E3 decay is a dissolve: Nani turns translucent over the E4 empty room. E3 and E4 are drawn from different angles (bed and footboard in different places), so for about 0.3 s two rooms and a see-through body overlap. It reads as a cheap ghost fade, not lightning going out. Frames: `f/126.png`, `f/128.png`. | Decay E3 to dark on its own (brightness ramp on E3 only, keep the one flicker), then hard cut to the dark E4 room at near-black (luma under 20), so she is gone in darkness. Same treatment for E1/E2 decays (f76-77 show the same ghosting, less visible because the room matches). |
| 3 | 6.17-6.67 (f185-199) / 20.20-20.70 | should fix | matte | B1's arm inside the card ends in a visible rectangle: a hard vertical edge near x 515 and a hard horizontal edge near y 1185 on the sleeve, inside the card picture. Frame: `full/c3.png` (f186). | Feather the in-card arm piece: a 40 to 60 px alpha ramp on its lower and right edges, or let it fade by luminance into the card's dark room. |
| 4 | 7.07 onward (f212-350) / 21.10-26.10 | **major** | matte | B3 and B4 shoulders end in straight vertical soft edges (left side near x 160, right side near x 880 in B3; same in B4), clearly visible against the plain dark. The spec says "sloping edge, no straight panel sides": not as executed. Frames: `full/c5.png` (f213), `full/safe.png` (f260, f340). | In `matte.py`, make the side fade follow a diagonal (shoulder line going down and out) or a curved mask that follows the arm into the card edge; widen the ramp to 80 to 120 px. Re-run `matte_check.py` and look at it at 100% against #090b0f. |
| 5 | 7.57-11.70 (f227-350) / 21.60-26.13 | **major** | lip / speaker on screen | B4 is one still for about 4.1 s (B: 4.5 s) while she says "Beta... aa jao" / "Beta... is Diwali aa jaun?". The mouth never moves: still mouth under speech. The spec does not list a voice-over or "no lip" exception. | Either (a) add 2 to 3 mouth shapes for B4 (small, ghostly, lips barely parting on "Beta" and "aa jao") cut on the syllables, or (b) write it down as a deliberate "voice in your head" choice and keep the mouth shut and closed (now it is half open, which reads as a frozen mouth). Option (b) is cheaper and scarier; it must go into HOOK-TEST.md. |
| 6 | 7.57-11.70, worst 10.5-11.7 (f300-350) / 21.60-26.13 | **major** | safe zones | The B4 camera push (1.00 to 1.12) is anchored so the card sinks: the caption "is Diwali aa jaun?" reaches y about 1550 and the handle about 1485 (bottom Instagram zone starts at 1500), and the heart / comment / share icons reach x about 940 to 960 between y 1230 and 1420 (right zone). Frame: `full/safe.png` (4th panel, f340). | Anchor the push on her eyes (about x 540, y 420) instead of the frame centre, or end the push at 1.06, so the card bottom stays above y 1500 and the icons left of x 930. |
| 7 | 7.57 and the face rush 11.70-12.37 (f227-370) / 21.60-26.80 | should fix | taste (funny vs scary) | B4's tilted head, raised brows and open mouth read as a worried, pleading grandma, not a threat. The face rush, the only loud hit, lands on that pitiful face at 2.4x. E3 (f114-124) has the same lost look. B3 (hair through the face, flat stare) is the scariest image in the hook and is used for only 0.5 s. Risk: the payoff reads sad or comic, the v1 problem again. | Use B3 as the rush face, or redraw B4 with a flat, unblinking stare, mouth closed or a thin smile, head tilt kept. Make the rush happen on a frame where her eyes are on the lens. |
| 8 | 6.17 (f185) / 20.20 | nice to have | art consistency | B1's hand is a smooth, grey, clay-like claw, bigger and more CG-looking than the realistic hands in B2/B3 two cuts later. The fingers are correct (5, palm to camera, thumb on picture-right). It looks a bit like a Halloween prop. | Redraw B1 in the B2/B3 style (same skin texture, thin wrist, same red bangles). |
| 9 | - / 26.03-26.10 (f781-782) | nice to have | sound | In B the near-silence before the rush fades to digital silence (-inf) for 2 frames. A keeps the room at about -55 to -63 dB. The spec says "room -22 dB". Barely audible, but the bed should never drop out. | In `mix_hook.py`, floor the room duck at the same level for both versions (about -22 dB below its normal level, not a fade to zero). |
| 10 | 12.93, 13.07 (f388, f392) / 27.47 (f824) | nice to have | flashes | The rewind replays the lightning, so it has single bright frames (luma 25 to 74 to 120 for one frame). These are designed (the reversed hook), but they are 1-frame flashes, which the lightning itself avoids. | Optional: hold each reversed flash for 2 frames, or clamp rewind brightness to about 60. |

## 3. Say-see table

| time (A) | words | on screen | verdict |
|---|---|---|---|
| 8.33-9.16 | "Beta..." | B4 close, mouth half open and still | MATCH (speaker on screen), lip fails (#5) |
| 9.95-10.68 | "aa jao" | B4, slow push | MATCH, lip fails (#5) |
| time (B) | | | |
| 22.39-23.15 | "Beta..." | B4 | MATCH, lip fails (#5) |
| 23.87-25.24 | "is Diwali aa jaun?" | B4 | MATCH, lip fails (#5) |

The voice is the whispered take with its 0.6 s pre-swell; it is clear (about -11 dB per frame in the mix, room and
stinger below it), and the wav has silent tails on both ends, so the line is not clipped. Hindi is plain and short.

## 4. SFX table (A; B identical in offset)

| cue | time | visual event | offset |
|---|---|---|---|
| thunder 1 | 1.50 (f45) | flash0, empty room | 0 frames |
| thunder 2 | 2.30 (f69) | flash1, doorway | 0 (second peak at f72 on the second pulse, good) |
| thunder 3 | 3.10 (f93) | flash2, near bed | 0 |
| thunder 4 | 3.80 (f114) | flash3, leaning in | 0 |
| slam (low) | 6.17 (f185) | B1 hand bursts out | 0 |
| creak | 6.67 (f200) | B2 grip | 0 |
| stinger | about 6.75 to 7.6 | B3 then B4 | the swell already sits at a flat -17 dB from f203, before the B3 cut at f212; it fades at B4 instead of cutting off (the spec says cut off). Minor. |
| slam (full) | 11.70 (f351) | face rush starts | 0 |
| whirr | 12.53 (f376) | rewind | 0 |

Lightning reads as lightning: a double pulse (bright, dark, bright), a lit hold of 4 to 10 frames, a decay with one
flicker, and cold grading. Thunder sits on the first bright frame every time.

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 28.467 s (854 frames) = cues.json total. PASS.
- Pure black (Y = 16): only f371-375 and f804-808, exactly the 5 planned frames per version. blackdetect at
  pix_th 0.10 also flags the dark room and the text cards (designed dark, not black). PASS.
- freezedetect (n 0.003, d 0.5): none; the grain keeps every hold moving. PASS.
- flicker_scan: 5 flash frames: 2.30 and 16.33 (lightning, designed), 12.93 / 13.07 / 27.47 (rewind, see #10).
- dropout_scan: 25 suspects, all checked: lightning pulses (45, 69, 93, 114 and the B equivalents), face-rush scale
  frames (358-369, 790-800), rewind (388, 392, 824, 825). None is a missing layer.
- ebur128: integrated -14.9 LUFS, true peak -1.4 dBTP, LRA 11.5. PASS (target about -14, at most -1).
- silencedetect (-45 dB): digital silence only on the label cards and "3 din pehle..." (designed for this comparison
  file), A 11.2-11.7 near silence (designed), B f781-782 (#9).
- Text: "Version A: aa jao", "Version B: is Diwali aa jaun?", "3 din pehle...", "@nani_ki_diwali", "is Diwali aa jaun?":
  Latin only, spelled right, no em-dash, no Instagram logo, no real names.
- Hands at full size: B2/B3/B4 grips show 4 fingers over the edge and the thumb on the correct side (her right hand is
  picture-left, fingers down, thumb toward picture-right; mirrored on the other hand); red bangles on both wrists, the
  same in every pose. B1: 5 digits, palm to camera, bangles match.
- Not run: `check_framing.py` and `safe_zone_sheet.sh` (they read a storyboard this hook test does not have). The safe
  zones were measured by hand on f186, f213, f260, f340 (`full/safe.png`).

Frame files: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/9cba8ade-d0a0-4a18-8871-a8abd408e89f/scratchpad/f/NNN.png`
(every frame, 360x640) and `.../scratchpad/full/` (full-size crops).

## 6. What is good (keep it)

- The opening is now a normal full-screen scene: no card, no UI, no bubble glow. The push-back (f140-175) is clean:
  a slight backward tilt that settles, a thin edge, plain dark with grain around it, no radial glow.
- Lightning timing and the thunder sync are exact; she gets closer in each flash. That escalation works.
- The hard cuts B1 to B4 are clean (no leftover strips, no double exposure at the cuts), and the curled fingers sit
  over the card's top edge as intended.
- The face rush, its 5 pure-black frames and the VHS rewind run to the frame on the cue sheet, and the full slam is
  the loudest hit as planned.
- Card UI: own design, icons at x about 880 to 925 while the card is at rest, and the caption is readable.
