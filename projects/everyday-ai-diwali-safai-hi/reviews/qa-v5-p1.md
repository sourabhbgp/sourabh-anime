# QA: out/v5/p1-draft-1.mp4 (reel 0.000 to 18.991, S1 hook + S2 two lightings)

Reviewer: independent QA (reel-qa skill), 2026-10-22. Sources: SCENES-v5.md, STORYBOARD-v5.md ("Timing after R1-R6",
"Light dies with the diyas"), ART-MAP.md v5, video/compositions/v5-p1.html, media/sfx/v5/timeline.json.

## 1. Verdict: PASS by the rubric (0 critical, 2 major), with one MUST-FIX before Sourabh sees it

The rubric count passes, but issue 1 (Nani's mouth closed on about half her spoken frames in the hook) is a code bug
with a one-line fix. Do not show this draft until it is fixed and re-rendered.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.47 to 3.51 and 10.19 to 12.66 | **major (must-fix)** | lip flap | `flap()` is called with the same mouth twice: `[null, hm1, hm2, hm2]` (line 190) and `[null, dm1, dm2, dm2]` (line 199). For state 2, the loop sets hm2 to 1 (k=2) and then back to 0 (k=3), so **every state-2 frame shows the CLOSED mouth**. That is 26 of 62 voiced frames in "Bitiya... is Diwali aa jaaun?" (42 %) and 20 of 40 in "Haan haan... theek hai" (50 %), in 4-frame closed runs at mid-word (0.47, 0.73, 0.93, 2.33, 3.27, 10.39, 10.72, 11.32, 11.52). The mouth crop shows it: frame 15 (0.50 s, state 2) is closed, frame 19 (0.63, state 1) is open. Mummy (3 distinct mouths) is fine. | Pass only distinct mouths and let the clamp map 3 to 2: `flap(FLAP01, 0.300, 0, 3.51, [null, hm1, hm2]);` and `flap(FLAP03, 9.886, 9.426, 12.70, [null, q("dm1"), q("dm2")]);` (`Math.min(st, mouths.length - 1)` already clamps). Re-render, then re-check the mouth crop x 425..515, y 840..890. |
| 2 | 5.118 | major | SFX on picture | "guest mattress flops open" lands while F3 shows Mummy holding a ROLLED mattress the whole shot; nothing flops open on screen. | Sound-only fix: drop it 6 to 8 dB and pan/LPF it as off-screen (another relative in the room), or move it onto F1 (3.51 to 4.40) where Mummy unrolls a mattress. No picture change needed. |
| 3 | 9.426 to 9.61 | minor | say-see | Mummy's "pakka" tail (waveform phrase ends 9.61) runs 0.18 s over Nani's N1 return. The storyboard asks for the cut ON the last syllable, so this is as designed; noted only. | None (accepted), or move the cut to 9.50 if it sounds clipped on a phone. |
| 4 | 10.19 | minor | lip flap | First open of the "haan haan" flap is 0.12 s after the waveform onset (10.07, the soft laugh). Within tolerance. | Optional: start FLAP03 one frame earlier. |
| 5 | 0.00 to 1.42 | minor | motion | Frame 0 is the yank pose but the hand never moves until the pose swap at 1.42 (a held grip, not a yank). The knot SFX at 0.00 sells it. | Optional: 2 to 3 px settle on the hand box over frames 0 to 4 is NOT allowed (part warp); leave as is. |
| 6 | 10.0 to 14.1 | minor | motion | The leaf-shadow dapple barely moves in the return shot (earth-region diff 0.24 grey levels over 2 s). The flap, blink, fading/still patches and the leaf fall carry it, so not a dead still. | Optional: raise the dapple `amp` from 16 to about 28 for N1. |
| 7 | 17.29 to 18.99 | minor | safe zone | CF-1's just-lit 20th diya sits at y about 1600 to 1660 (under the caption zone). Flagged in ART-MAP; atmosphere, the row is the count. | Accept, or crop-in 1.05x anchored at the door. |
| 8 | 4.40 to 9.43 and 14.14 to 15.34 | minor | safe zone | F3: the mattress roll and Mummy's left forearm cross x 940 (right buttons, y 900 to 1500). E: her forearm and bangles reach about x 1000. Face and hand stay clear. | Accept, or shift F3 by -40 px x. |
| 9 | 15.84 to 16.34 | minor | framing | F5: Mummy's bun and dupatta are about a third of the width (asked: under a quarter). Reads fine as over-the-shoulder. | Optional: shift the panel -60 px x. |

No continuity breaks: phone in her RIGHT hand at her right ear (picture-left, back to camera) in N1 both times; bag on the
sack beside her left knee in N1, pushed by her LEFT hand (red bangles, five fingers) in E, outside the charpai at its foot
in CF-5 / CF-1 (consistent with the insert's geography); Mummy's kurta, dupatta and phone match F1 to F3; F4 / F5 night.
CF-5 hands checked at full size: right hand (picture-left) holds the match, left palm under the diya.

## 3. Say-see table

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.48 to 3.51 | Nani: Bitiya... is Diwali aa jaaun? | N1, Nani on the phone, flap | MATCH speaker; flap broken on state 2 (issue 1) |
| 3.83 to 4.38 | Nani (phone band, out of Mummy's phone): Kuch din? | F1, Mummy on the phone among mattresses | MATCH (planned phone J-cut) |
| 4.90 to 9.61 | Mummy: Amma... is baar bahut log aa rahe hain. Agli Diwali pakka. | F3 from 4.40, flap with 3 mouths; sweep 5.90, down 7.00, sincere 8.40 on "pakka" | MATCH (tail 0.18 s over N1, issue 3) |
| 10.07 to 12.66 | Nani: [laughs softly] Haan haan... theek hai. | N1, smile-dim set, flap; fading 12.76, still 13.02, blink 13.62 | MATCH speaker; flap broken on state 2 (issue 1) |
| 12.70 to 14.14 | (silence, held drained face) | N1 still face, blink | MATCH (designed 1.2 s hold) |

## SFX table

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| knot | 0.000 | hand gripping the knot, frame 0 | 0 |
| bangles | 0.060 | same | 0 |
| doorbell | 3.510 | hard cut into the flat | 0 (off-screen bell, fine) |
| mattress flop | 5.118 | none (she holds a rolled mattress) | **no cause (issue 2)** |
| keyclick | 14.141 | cut to E (off picture, storyboard) | 0 |
| drag | 14.491 | E hand push + dust puff 14.491 | 0 |
| bird | 15.191 | off-screen | n/a |
| match lost | 15.441 | F4, buried in the noise | n/a |
| shutter | 15.921 | F5 flash 15.921 | 0 |
| cracker near | 16.141 | cut dead at 16.341 | as designed |
| match (R6) | 16.341 | CF-5 match flare on the cut | 0 |
| bangles | 17.291 | CF-1 pose swap | 0 |
| far thud | 18.091 | far flash sweep 17.89 | +0.20 (designed: thud after flash) |

## Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 19.000 s (S1 + S2 = 18.991): ok.
- blackdetect: none. freezedetect (n 0.003, 1.5 s): 0 to 3.53 and 9.43 to 14.17. Both are N1 holds whose motion is the
  mouth, blink and patch layers (mouth-region diff 14 to 28 per change), the leaf fall and a weak dapple; not frozen,
  but issue 1 makes the 0 to 3.5 shot look stiller than designed.
- flicker_scan: 570 frames, 0 flash. dropout_scan: 0 suspect frames.
- Loudness (slice): -13.1 LUFS integrated, true peak -2.0 dBTP (slice runs about 1 LU hot; judge on the joined reel).
  silencedetect -45 dB / 1 s: none.
- check_framing: ok (all camera scales at most 1.10).
- Cuts (frames -3 to +4 at 3.51, 4.40, 9.426, 14.141, 15.341, 15.841, 16.341, 17.291): all clean hard cuts, no strip,
  no double exposure, leaf gone at 3.51 and not back on the N1 return; flat sound dies at 9.45 (-18 to -39 dB in 150 ms).
- Safe-zone sheet: leaf at y 253 to 463, clear of the top bar; see issues 7 and 8.

## 4. Genuinely good (do not break)

- The hook reads in picture by 3.5 s: hope (packing) then mattresses wall to wall, "Kuch din?" heard out of Mummy's phone.
- Hard cuts with the flat's noise dying dead on the return; the drained face (fading, still, blink) holds well.
- S2: the selfie flash on the shutter, the cracker cut dead, the match flaring exactly on the cut into the quiet, warm-gold
  diya-only night in her world, the far flash sweep. Grade matches "Light dies with the diyas" for 2019.
- F1 / F3 handheld float is subtle and never shakes.
