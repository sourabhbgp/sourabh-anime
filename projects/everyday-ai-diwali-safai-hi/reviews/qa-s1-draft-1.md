# QA: s1-draft-1.mp4 (S1 hook, 8.95 s, sad quiet mode)

Reviewer: independent QA (reel-qa skill), 2026-10-21. Render: `out/s1-draft-1.mp4`. Inputs: `STORYBOARD-S1.md`,
`media/sound/s1/SOUND-S1.md` and stems, `video/compositions/s1-hook.html`, `media/voice/s1/`. First scene, so no
scene-join check. Accepted by design (not faulted): Mummy hands-only with her line over her hands and phone, no music,
no stickers.

Evidence frames (full-size, all 269 frames extracted):
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/427672b8-731d-4a41-8a39-8ef976a0928d/scratchpad/qa1/ev/`
(re-create any frame with `ffmpeg -i out/s1-draft-1.mp4 -vf "select=eq(n\,N)" -frames:v 1 fN.png`; frame N = t x 30).

## 1. Verdict: FAIL

Three continuity breaks (critical, each one blocks). 3 critical, 3 major, 10 minor. Everything technical passes.

## 2. Issues (by time)

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 2.10 to 2.65 (f63 to f79) | major | safe zone | Shot 2: the phone (the "left alone, still glowing" beat) sits at about x 740 to 925, **y 1440 to 1780**: most of it is under Instagram's caption zone (y > 1500). Frame: `ev/M1-shot2-phone-under-caption-f070.png` | Move shot 2's camera so the phone's bottom edge ends at or above y 1480: translate `cam-2` up about 300 px (the railing can leave the top; the parcel and bucket stay) or re-crop P2 higher. The storyboard asked only for x 120 to 880 on P2; add the y limit to it. |
| 2 | 2.65 to 4.05 (f80 to f121) | **critical** | continuity (prop) | The tin basin has **no damp cloth** in the tilt (image M, f80): open wet clay with a cord over the rim. In shot 4 (f122) and shot 5 (f240+) a cloth hangs over the same basin. Frame: `ev/C2-basin-cloth-f080-f122-f255.png` | Edit image M only (reel-art, one inpaint of the basin area, bottom-left): drape the same beige damp cloth over the basin rim, half covering the clay, as in P4/P5. Batch with fix 3. |
| 3 | 4.05 to 8.00 (f122 to f239) | **critical** | continuity (costume/hands) | Nani's hands carry **grey wet clay** in the tilt (f121, both hands) and in the thumb insert (f240+), but are **clean brown** in shot 4 while she holds the phone. Clay, no clay, clay across three cuts. Frame: `ev/C1-clay-hands-f121-f122-f255.png` | Edit P4 hands only (inpaint the two hands and the phone grip, keep the face untouched so mouth set D and `check.png` stay valid): grey wet clay on fingers and palms as in M and P5. Zoom the result at full size (finger count, thumbs) before the rebuild. |
| 4 | 8.10 to 8.90 (f243 to f267) | major | text | "2025" is fully visible only 8.30 to 8.65 (0.35 s), about 0.8 s in all: under the 1.2 s minimum. It is also small (digits about 30 px tall) and white on the beige cloth and grey basin (weak contrast). Frame: `ev/M2-2025-f255.png` | Either (a) fade it in with the cut at 8.00 (0.12 s) and hold it to the hard cut at 8.95, and lengthen the HOLD by 0.3 s (scene 9.25 s) so it is up 1.2 s; or (b) move it into shot 4, top-left over the wall (x 80, y 270, clear of her face), 4.40 to 5.80. Either way: about 44 px, Baloo 2 700, a soft dark shadow (0 2px 8px rgba(0,0,0,.5)) so it reads on the cloth. |
| 5 | 8.43 (foley peak f253 to f254) | major | SFX | The jute sack rustle peaks at **8.43**, not 8.08 (SOUND-S1 says 8.08; the file's body is about 0.35 s in), and nothing on picture moves the sack: a sound with no visible cause. | In `media/sfx/make/s1_mix.py` place the rustle so its peak is at 8.02 to 8.06 (offset the file by -0.35 s), tucked under the clay press where the hand action motivates it, or drop it. Re-run the mix and the loudness checks. |
| 6 | 2.65 to 8.00 | minor | screen direction | Nani faces and looks **picture-right** in the tilt (eyes to picture-right, f121) and in shot 4 (body turned right, camera reads as her right-front, not her left-front). The storyboard's sides say she faces a little picture-left, so the two ends of the call face each other (Mummy reaches up-right). With Mummy hands-only a viewer will barely feel it. | Accept and note it in STORYBOARD-S1 (cheapest), or, if M is edited anyway (fix 2), ask for eyes off to picture-left in the same edit. |
| 7 | 3.50 to 4.05 (f105 to f121) | minor | expression | The tilt ends on a **warm smile** (f121) while the call is still ringing; the storyboard asks for a patient waiting face, mouth closed. The turn "will she pick up" to "she covers for her" is pre-empted: shot 4 opens on the same smile. | If M is redrawn for fix 2, batch the face: patient, waiting, slight hope, no smile. Otherwise accept. |
| 8 | 4.37 to 7.73 | minor | lip flap taste | The open mouths (states 1 and 2, f140, f145, f190, f200) show teeth in a wide smile and read as laughing, against "a small private closed-mouth smile" in sad quiet mode. Sync itself is right. | Map state 2 to 1 for all but the two strongest syllables (or redraw mouth1/mouth2 smaller and less toothy in the next D batch). |
| 9 | 4.10 (f123 to f126) | minor | blink | The first blink starts 1 frame after cut 4 (4.067) and the eyes are drawn downcast, so it barely reads and can look like a cut glitch. | Move it to 4.24 (before her first syllable at 4.37) or drop it; keep 6.50. |
| 10 | 7.0 to 8.0 (f210 to f239) | minor | framing | As shot 4's drift reaches 1.04, her pallu crosses into the 60 px left margin by about 20 px (y 1250 to 1600). | Move the drift origin a little right (442 to about 520 px) or end the drift at 1.03. |
| 11 | 6.30 to 7.73 | minor | storyboard | The "tiny nod on honge" is not there (a nod needs a drawn pose; no part warps). | Accept, or strike it from the storyboard. |
| 12 | 2.10 (cut 1 to 2, f62 to f63) | **critical** | continuity (costume) | Mummy's bangles change across the cut: **one** gold bangle per wrist in shot 1 (f000, both wrists), **two thin stacked** gold bangles per wrist in shot 2 (f070). The storyboard state list asks for two thin per wrist, so P2 is right and P1 is wrong. Frame: `ev/C3-bangles-f000-f070.png` | Edit P1 only (inpaint the two wrists): two thin gold bangles on each wrist, matching P2. Re-pin nothing (the phone is untouched). Batch with fixes 2 and 3 in one image round. |
| 13 | 0.00 to 2.65 | minor | prop spec | Nani's parcel shows the jute cross and a bow, but **no round postmark** (state list and frame 0 note ask for one). Matters only if a later scene shows the postmark. | Add it in the next balcony edit, or drop it from the state list. |
| 14 | 0.00 to 2.10 | minor | motion taste | Mummy's right hand rests flat on the tiles and never moves; "hesitating, not reaching" is carried only by the line. The drift, buzz marks, ring pulse and drops keep the shot alive, so it is not a dead still. | Optional: a second drawn hand pose (fingers lifting off the tile) swapped at about 1.6 on "karti hoon". |
| 15 | 2.65 to 2.85 (f80 to f86) | minor | direction | The tilt's start window shows her shoulders, both arms and the phone at her ear, not "plank, basin and her lap only". Her face is hidden, so the reveal still works, but part of the surprise is spent. | Accept, or start the window about 150 px lower (`cam-3` start y about -1415) if M has the room at its bottom edge. |
| 16 | n/a | minor | docs | `media/sound/s1/levels.json` and `SOUND-S1.md` disagree (buzz "-7 LU" vs "9 / 14 under"; Mummy "-1.5 LU" vs "1.0 LU under Nani"). | Make the sheet quote levels.json (or say what each number is relative to). |

## 3a. Say-see sync

Voice onsets measured on `stems/voice.wav` at 30 fps.

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.27 to 1.73 (tail to 2.0) | MUMMY "Baad mein karti hoon..." | Shot 1: her hands, the phone ringing "Amma" (hands-only by design) | MATCH |
| 4.37 to 5.43 | NANI "Kaam mein hogi..." | Shot 4: Nani, phone lowered in her lap, lip flap opens 4.37 (f131, on the first syllable), closes 5.43; inner dip 5.10 to 5.23 closed on the voice dip | MATCH |
| 5.70 to 6.00 | (pause) | mouth closed; neem leaf drifting from 5.6; sparrow 5.77 | MATCH |
| 6.03 to 7.73 | NANI "diye toh mil gaye honge." | Shot 4: lip flap reopens 6.03 (f181) exactly on the voice, closes 7.73 | MATCH (no nod on "honge", issue 11) |

Visual events land every 0.55 to 2.1 s; shot 4 carries 3.36 s of lines in 3.95 s (under 4 s), kept alive by blinks
(4.10, 6.50), the leaf (5.6 to 7.2) and the drift. No listener gestures (only one person on screen per shot).

## 3b. SFX

| Cue | Time in mix (measured) | Visual event | Offset |
|---|---|---|---|
| buzz 1 | 0.03 to 0.53 | vibration marks and ring pulse on the phone, frame 0 | 0 |
| drip 1 | 0.60 | drop 1 leaves the fingertip and lands beside the phone at f19 (0.63) | 1 frame |
| buzz 2 | 1.13 to 1.60 | glow up at 1.10, ring pulses | 1 frame |
| drip 2 | 1.43 | drop 2 splash ring on the tile f44 (1.47) | 1 frame |
| splash | 2.10 to 2.13 | cut 2 on the sound, hands in the bucket, ripple rings from 2.12 | 0 |
| hands in water | 2.20 to 2.70 | hands in the water, ripples | ok |
| buzz 3 | 2.17 to 2.47 | phone glow pulse 2.15 | 0 |
| ringback | 2.50 to 2.90, 3.07 to 3.47 | J-cut 0.15 s before the courtyard cut (2.65), her phone at her ear by 3.0 | designed |
| call-end click | 3.77 to 3.80 | her phone at her ear (no visible change until the cut at 4.05) | accepted |
| sparrow | 5.77 to 5.83 | in her pause; bird off screen, courtyard with neem | ok (ambient) |
| clay press | 8.00 | cut 5 on the sound, thumb in the rim | 0 |
| jute rustle | **8.43** | nothing moves | **issue 5** |
| hard stop | 8.93 to 8.95 | end of scene (S2's knock) | designed |

No music anywhere, no pops, no stings. A new place sounds new at the cut (balcony traffic to village birds, equal-power
crossfade centred on 2.65). No clicks, no cut-off or doubled words; both lines decay fully before the next cut.

## 3c. Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264 yuv420p, AAC 48 kHz stereo. Video 8.967 s (269 frames), audio 8.96 s; storyboard 8.95 (inside 0.1 s; 8.95 is not a whole frame) | 
| blackdetect d=0.2 pix_th=0.10 | none |
| freezedetect n=0.003 d=1.5 | none (longest near-still: the designed tilt hold 3.97 to 4.05 and the drift ease-out 7.80 to 7.97, under no speech) |
| flicker_scan.py | 269 frames, 0 flash frames |
| dropout_scan.py | 269 frames, 0 suspect frames |
| ebur128 | -14.1 LUFS integrated, true peak -1.9 dBTP, LRA 9.7 LU: pass |
| silencedetect -45 dB, 1.0 s | none (the bed stays under every pause) |
| check_framing.py | ok, all camera scales at most 1.1; one moving shot (the tilt), checked by eye: Nani about 47 % of the frame at its end, her face hidden at its start (f80) and revealed by the move |
| safe_zone_sheet.sh | frame 0 clean (phone, "Amma", parcel inside); shot 2 phone under the caption zone (issue 1); shot 4 lap and feet under the bottom zone (not essential) |
| frame-by-frame cut strips (6 before, 12 after) | cuts at f63 (2.10), f80 (2.67), f122 (4.07), f240 (8.00): all clean hard cuts, no leftover strip, no double exposure, overlays on the right shots |
| hands at full size, every shot | Shot 1: 2 hands, 5 digits each where visible, right thumb picture-left, left thumb picture-right: pass. Shot 2: 2 hands, thumbs inward on the diya, fingers partly under water: pass. Shot 3 (f121): 2 hands, phone hand wraps the phone, left hand 4 fingers plus thumb on the knee: pass. Shot 4 (f122): 2 hands round the phone, fingers complete: anatomy pass, clay missing (issue 3). Shot 5: right thumb pressing the rim, left palm cupping with 4 fingers and thumb: pass |
| background stability | difference images inside shot 4 (f180 to f181, f135 to f136): only the mouth patch and the leaf change; no seam around the mouth square; no part-warp anywhere |
| QuickTime end-to-end | not needed (single-scene render, no join) |
| real phone with a fan on | not done (coordinator's step, also open in SOUND-S1) |

## 4. What is genuinely good (do not break it)

- **Frame 0 works in the paused feed:** "Amma / calling..." large and centred, the wet hand, the soaking market diyas
  and the string-tied parcel all read at thumbnail size, inside the safe area.
- **Hands are right where checked at full size:** shot 1 right hand back to camera, thumb on picture-left, five
  digits; left hand on the rim with the thumb on picture-right; shot 5's thumb press and cupping palm both complete.
- **The drops are precise:** form at the fingertip, fall, land beside the phone (never on the screen) within 1 frame
  of each drip sound, and leave a wet spot.
- **The tilt reveal does its job:** the ringback leads, the cut lands on her handmade diyas, her face stays above the
  window at the start and arrives with the move, smooth ease in and out, no geometry break.
- **Lip flap sync is exact** on both phrases and the pause (open 4.37 and 6.03, shut on the dip at 5.10 and in the
  pause), and the background holds dead still around the mouth.
- **The mix:** on-target loudness, beds always present, J-cut ringback, the place change heard at the cut, the clay
  press cutting shot 5, the hard stop for S2. Quiet and clean, as the hook needs.
