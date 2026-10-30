# QA: hook-test-v4.mp4 (2026-10-26)

Independent QA (reel-qa skill). Render `out/hook-test-v4.mp4`, spec `hook-test/HOOK-TEST.md`, sound rules
`hook-test/SOUND-PLAN.md`, clock `hook-test/cues.json`. The deliberate choices in the spec (very dark frames,
lightning, hard cuts, face rush filling the frame, upside-down pop-out over the post, F3 hands below y 1500, still
mouth under the line, -16.4 LUFS horror level) are judged as executed, not as bugs.

Frame numbers are global at 30 fps. Version A starts at f30 (1.000 s), version B at f434 (14.467 s).

## 1. Verdict: PASS (0 critical, 2 major, 5 minor)

By the rubric it passes (no critical, not more than 3 majors, no mismatch, no continuity break). Fix the 2 majors before
Sourabh sees it: version B misses the plan's hit target in the phone band, and the bookmark icon shows through her
bangles in every F3 frame. No comic sound is left: no sweep, whoosh, creak, slam, stinger, pumping or loop anywhere
(spectrograms and envelopes below). No small card and no glow around the post. The one round light is the torch
circle inside F1, which the spec asks for (see #5).

## 2. Issues

| # | timecode | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | A 10.73 s (f322), B 24.60 s (f738) | major | sound / hit level | In the phone band (250 Hz to 8 kHz, 200 ms RMS) the hit is -9.9 dBFS. The loudest whisper word ("Beta") is -17.9 in A and -17.4 in B, so the hit is only **+8.0 dB over the whisper in A** (right at the line) and **+7.5 dB in B (misses the 8 dB target)**. The cause is the voice at -3 dB (the plan said -6: whisper about -20 phone, it is about -17.5). The hit cannot go up: it already sits on the limiter (40 samples at -1.4 dBFS). HOOK-TEST.md says "about 10 dB over the loudest whisper word": that holds full band (A +10.3, B +9.7), not in the phone band. | In `mix_hook.py` set `G["voice"] = -5` (2 dB down). That should give about +10.0 (A) and +9.5 (B) in the phone band. Two cautions: (a) `mix_hook.py` raises the whole mix with a plain gain toward -16 LUFS "as far as the limiter allows"; after the re-mix, measure the phone band again and confirm the whisper really moved 2 dB relative to the hit (the margin is what counts, not the absolute level). (b) -5 dB is close to the plan's own -6; the whisper is still about 22 dB over the bed under it, but only Sourabh's phone settles whether it is heard (plan section 6). Re-run `mux_hook.sh` and correct the HOOK-TEST.md line to the phone-band numbers. |
| 2 | A f224 to f321 (7.47 to 10.70 s), B f628 to f737 | major | matte | A white sliver of the drawn **bookmark icon shows through the gap between her bangles** on her picture-right wrist (about x 905 to 920, y 1283 to 1297), on screen for the whole F3 hold (3.2 to 3.6 s). The dark shadow between the bangles is keyed as background, so the UI behind her shows through her wrist. Frames: `full/0270.png`, crop `c270bm.png`. (In F2 the bookmark shows between her fingers, f209 to f223; that is a real gap and correct.) | In `matte.py` (`cut_f` for F3), fill only SMALL enclosed holes, and only on the arms: after the border flood fill, label the enclosed background regions (`scipy.ndimage.label` on the inverted alpha) and make opaque only those under about 2000 px² that lie in the two forearm boxes (about x 120 to 300 and x 800 to 980, y 1150 to 1400 in panel space after placement). Do NOT run a plain `binary_fill_holes` or a morphological close on the whole alpha: the hair is full of enclosed strand gaps and would turn into a solid sheet, losing the caption showing through the hair. After the fix, check f270 at 4x (bangles solid, no white) AND the caption through the hair (still visible between strands). |
| 3 | A 7.91 s, B about 21.33 s | minor | sound / voice | The "B" of "Beta" carries a low plosive thump (20 to 100 Hz, broadband line in the spectrogram, `specA_beta.png` at 0.51 s). It is gone on a phone speaker but on headphones it reads as a mic pop in a dry whisper. The plan's re-render note asked for a 90 Hz highpass. | Highpass the voice at 90 Hz (`ghost_fx.py` or at placement in `mix_hook.py`: `sosfilt(butter(4, 90, 'hp'))`). |
| 4 | A f114 to f124 (3.80 to 4.13 s), also f45 to f52; B f532 to f541 | minor | art / taste | The lamp base on the nightstand is painted with two dots and a curve that **read as a smiley face**, right next to Nani in E3 (her closest lightning frame, `full/0120.png`, crop `c120lamp.png`), fainter in the empty-room flash E4 (f50, `c50.png`). Small (the lamp is about 100 px wide), but a smiley next to the ghost is exactly the kind of cheap note to remove. | Paint the lamp base plain (one flat dark vase tone) in the E3 and E4 source panels; one batched art fix, no regeneration of the figure. |
| 5 | A f179 to f208 (5.97 to 6.97 s), B same offsets | minor | taste (creator check) | F1's torch circle is a large bright oval of light inside the post's image. It is in the spec ("a torch circle") and it is diegetic, not a glow around the card, but it is the only round light in the hook and Sourabh rejected "a round glow" in v1. | No change unless he objects. If he does: make the beam an irregular, off-centre torch spill with a soft falloff on one side (not a centred ellipse). |
| 6 | A f322 to f341, B f738 to f757 | minor | art / taste | In F4 at 1.3x her nose has two small hoops or drops at the nostrils (`full/0335.png`, about x 455, 800 and 685, 740). Upside down they read as runny-nose drips, and the very round, catch-lit eyes read a bit "surprised". Most viewers will only see the eyes for 0.6 s, so this stays minor. | If the F4 panel gets any other fix, paint out the two nostril hoops and drop the eye catchlights (flat dark pupils read colder). |
| 7 | version A, F1 to F3 | minor | text | The drawn post caption says "nani_ki_diwali is Diwali aa jaun?" in both versions, but A's line is "aa jao". It is fine for a comparison file, but if A wins the caption should not quote B's line. | If A is chosen, render A's caption as `nani_ki_diwali aa jao, beta?` (or keep a neutral caption). |

Not flagged (by design, per spec): the near-black dark room, the hard cuts, the lightning double pulse, the 5 pure-black
frames before each rewind (f342 to f346, f758 to f762), the face rush filling the frame, the still mouth, F3 hands below
y 1500 and out to x 7 and 1067, the -16.4 LUFS level, and the silent label cards.

## 3. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| A 7.47 to 9.13 s | "Beta... aa jao" (voice audible 7.62 to 8.89) | F3: her inverted face and hands, still mouth (spec: the voice is in your head) | MATCH |
| B 20.93 to 24.00 s | "Beta... is Diwali aa jaun?" (audible 21.10 to 23.38) | F3, same | MATCH |

The voice ends 0.24 s (A) and 0.15 s (B) before the hard cut at line_end, so no word is clipped. The voice starts at
line + 0.15 s (no pre-swell left). Dry: no echo tails in the spectrogram.

## 4. SFX on picture

Onset = first 5 ms window 15 dB over the floor, phone band.

| cue | time (A) | visual event | offset |
|---|---|---|---|
| thunder 1 | 1.50 s (f45) | flash, empty room (E4) | +0.02 s, same frame |
| thunder 2 | 2.30 s (f69) | flash, doorway (E1) | +0.02 s, same frame |
| thunder 3 | 3.10 s (f93) | flash, near bed (E2) | +0.02 s, same frame; second crack lands on the second pulse |
| thunder 4 | 3.80 s (f114) | flash, leaning in (E3) | +0.02 s, same frame; roll gone by 5.2 s (-41 full band at local 4.2, rain + room only after) |
| F2 hands burst | 6.97 s (f209) | forearms pop out + shake | no sound (plan: near quiet is the scare) |
| rain + bed hard cut | 10.13 s (f304) | she holds still | cut clean, 0.6 s of room tone at -55.4 full / -59.9 phone |
| hit_rush | 10.73 s (f322) | hard cut to F4, face rush | -0.005 s (the planned 5 ms pre-roll); onset jump about 50 dB |
| rewind | 11.57 s (f347) | VHS rewind | quiet (FTPK about -14 to -19), no whirr |

Version B: identical offsets (thunder at f449, f473, f497, f518; hit at f738).

Phone band levels (200 ms RMS):

| | A | B | target |
|---|---|---|---|
| loudest thunder | -19.3 | -19.3 | at least 6 dB under the hit: met (9.4 dB) |
| loudest whisper word | -17.9 | -17.4 | |
| hit | -9.9 | -9.9 | at least 8 dB over the whisper: **A +8.0, B +7.5** (#1) |
| gap before the hit | -59.9 | -59.8 | about -59: met |
| floor after "3 din pehle" | -59.5 | -59.6 | never digital silence: met |

## 5. Comic-sound and loop check

- Spectrograms of each whole version (`specA.png`, `specB.png`), the tail (`specA_end.png`) and the first word
  (`specA_beta.png`): no tonal line that moves in pitch anywhere. The only steady tonal parts are the hit's fixed 52 Hz
  thump and its fixed harmonics (allowed by the plan). The voice has natural speech intonation only.
- No whoosh before any cut, no swell before the line or the hit, no creak, slam, stinger, static or whirr.
- Room tone after "3 din pehle": level within 1.6 dB over 1.3 s (std 0.4 dB): no breathing or pumping. Rain before
  the first flash: std 0.2 dB. The dread bed rises smoothly from -47 to -40 dB (full band) into F3, with no wobble.
- No loop: a 0.5 s rain and room slice of A (1.2 s) has its 5 best correlation matches only at its own position;
  it does not repeat anywhere else in A.
- The rewind is reversed rain and thunder sped up: noise only, no tonal sweep, quiet.
- **Not checked by ear (spectrograms rule out tonal sweeps, not every comic shape):** (1) the rewind is reversed
  thunder, so it rises into its crack by construction; it is short and quiet, but one listen should confirm it does
  not read as a "whoosh". (2) The hit is pinned on the limiter (40 samples at -1.4 dBFS in A); confirm it sounds like
  a crack, not a crunch. (3) Whisper intelligibility on a phone speaker. One listen on Sourabh's phone covers all three.

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 27.333 s = cues.json total. PASS.
- blackdetect (pix_th 0.02, d 0.03): only 11.40 to 11.57 and 25.27 to 25.43 s, the 5 planned black frames per version. PASS.
- freezedetect (n 0.003, d 0.5): none. The holds move (F1 push, F3 push 1.00 to 1.04, grain). PASS.
- flicker_scan: 12 flash frames: the 8 lightning first pulses (designed) and 4 lightning frames inside the two rewinds
  (f359, f363, f775, f779; designed). No unplanned flash.
- dropout_scan: 23 suspects (45, 69, 93, 114, 333 to 336, 359, 360, 363 and the B twins): all looked at: lightning
  pulses, rush scale frames, rewind frames. No missing layer.
- ebur128: integrated -16.4 LUFS, LRA 17.4 LU, true peak -1.4 dBTP. Matches the spec's horror level; true peak PASS.
- silencedetect (-45 dB, 0.3 s): only the two silent label cards (0 to 1.0, 13.12 to 14.47 s) and 26.58 to 26.99
  (room tone at about -55 on the end card: designed floor, not digital silence). -80 dB check: digital silence only on
  the label cards. PASS.
- Text: "Version A: aa jao", "Version B: is Diwali aa jaun?", "3 din pehle...", the post UI: Latin only, spelled
  right, no em-dash. "3 din pehle..." on screen 1.3 s (39 frames).
- Feed-post UI: our own drawing (round avatar, `nani_ki_diwali`, three dots, outline heart, comment, share, bookmark,
  "3,108 likes", caption). No Instagram logo or wordmark, no real name. The avatar ring is a dark red ring, not
  Instagram's gradient.
- Safe zones (measured): header top y 304 (over 230), caption bottom y 1421 at rest and 1444 at the end of the F3
  push (under 1500), bookmark right edge x 912 then 926 (under 940). F3 hands go to y 1726 and x 7 to 1067: the
  accepted exception.
- Not run: `check_framing.py` and `safe_zone_sheet.sh` need a storyboard this test does not have; safe zones measured on
  the frames instead.

## 7. Cuts, frames, hands

- Every cut stepped frame by frame (strips `s1.png` to `s9.png`, `b1.png` to `b4.png`): label to dark room (f29/30),
  each lightning in and out (f44 to f60, f68 to f84, f92 to f108, f113 to f133), push back and UI fade-in
  (f140 to f178), F1 (f179), F2 (f209), F3 (f224), F4 (f322), black (f342), rewind (f347 to f364), "3 din pehle"
  (f365), label B (f404), and B's twins. Clean hard cuts, no leftover strip, no double exposure.
- F4 first frame (f322, smallest scale) checked at full size: top-left, top-right and bottom corners are drawn
  fabric and hair, with no straight panel edge or matte falloff. Nothing changes until 1.3x, so no box shows at any
  moment.
- E1 (`full/0074.png`) and E2 (`full/0097.png`) at full size: E1 is small in the doorway, both hands down with
  bangles; E2 has one hand limp at her chest (4 fingers hanging, thumb hidden behind, plausible) and one at her side.
  No broken anatomy.
- Hands at full size: F2 (`full/0215.png`) and F3 (`full/0270.png`): 5 digits per hand, palms to camera, thumbs toward
  the centre (correct for an upside-down figure with palms out and fingers down), bangles on both wrists. F1 hands
  (`full/0195.png`): 5 digits each. E3 (`full/0120.png`): both hands with bangles, cut by the frame edge.
- Layering: in F2 and F3 her hands and hair are in front of the action row, likes and caption (the icons and text
  pass behind her fingers and hair). In front everywhere except #2.
- Bangles are bright red in the lightning panels and dark maroon in F1 to F4. The light is different (lightning vs
  torch and dark), so this is not counted as a continuity break.

## 8. What is good (keep it)

- The sound is finally horror, not comedy: real thunder with a crack on the flash frame, a steady room floor, a dry
  close whisper, and one hit after 0.6 s of near quiet (a jump of about 50 dB). Nothing sweeps, pumps or loops.
- The hit lands on the F4 cut to the frame and is the loudest event in both bands; the thunder stays 9.4 dB under it.
- The full-width post reads as a real feed post but is clearly our own drawing; it sits inside the safe zones even at
  the end of the F3 push.
- The upside-down pop-out works: F1 (on the ceiling), then F2 (forearms only), then F3 (head out, hair over the
  caption), with the image dropped to near-black behind her. Each step is bigger, and nothing reads as a card.
- The 5 black frames, the VHS rewind and "3 din pehle..." run to the frame in both versions.

Frame and analysis files: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/9cba8ade-d0a0-4a18-8871-a8abd408e89f/scratchpad/v4/`
(`f/` every frame 360x640, `full/` every frame full size, strips, crops, spectrograms) and the scripts in
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/9cba8ade-d0a0-4a18-8871-a8abd408e89f/scratchpad/qa/`.
