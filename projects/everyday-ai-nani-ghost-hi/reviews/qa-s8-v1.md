# QA: out/s8-v1.mp4 (hook to S8, 109.5 s), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: S7 v2 (the qa-s7-v1 fixes) and S8 in full (from 94.80). I read
`render_s8.py`, `render_s67v3.py` and the `mix_s8_v2` clock. I extracted every frame from f1980 to the end (full size
from f2835), measured frame-to-frame shifts on the slams and per-frame audio levels against every S8 event, made a
mouth strip of both "Mummy" lines, and compared the source art P8a, P8b and P8c side by side. The audio is approved,
so only its sync is judged. Evidence is in
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa8/`
(`s8a.jpg`, `s8b.jpg` contact sheets; `k1.jpg` B8 and peeks 1 and 2; `k2.jpg` peek 3 and R8; `pk.jpg` P8a, P8b and P8c
art side by side; `mouth.jpg`; `s7sheet.jpg`; `door.jpg` S7 door next to B8).

## 1. Verdict: FAIL (4 majors; no critical, no MISMATCH)

**0 critical, 4 major, 6 minor.** S7 v2 has every qa-s7-v1 fix in and it works. S8's structure, hit and pacing work.
It fails on the peeks: she is not closer in peek 2, the third corridor is a different, darker drawing, the dead diya
sits under Instagram's caption, and the two footsteps play over a boy who is already standing still at the door.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 101.53 to 103.88 (P8b) | **major** | scale / story beat | Peek 2 is meant to show her halfway down the corridor. In the art she is still in front of the **end door** with her feet on the same floor line as peek 1. She is only drawn about 1.25x taller, so her head now rises higher up the same far door. That makes her a bigger figure at the same depth (the "near = bigger" rule broken), not a closer one. On a phone it reads as a slight zoom, so the escalation is lost. Frames: `pk.jpg` (left and middle), `k1.jpg` f3020 vs f3090. | Redraw P8b as an edit of P8a with her standing about halfway down: feet on the floor tiles near the left door frame, about 1.8 to 2x peek 1's height, lower in the frame, the end door fully visible behind her. Keep the corridor identical (one master, one change). |
| 2 | 104.33 to 107.93 (P8c) | **major** | light continuity | P8c is a different drawing of the corridor. The art's mean level is 8.7 against P8a's 17.4 (half the light), the window pool on the floor is nearly gone, and the end door is redrawn plainer, with a peephole and no lit frame. One second after peek 2, the same corridor under the same moonlight goes visibly darker (`s8b.jpg` f3136 onward; blackdetect even trips at 104.37 to 104.73). | Make P8c from P8a with only the figure removed (same light, same door). Let the "empty" read come from the drone drop, not from a darker world. |
| 3 | 98.63 to 107.9, every peek | **major** | safe zone / continuity cue | The dead diya with its smoke wisp (the S7 payoff at the threshold) sits at about y 1830 in P8a and P8b, under the bottom 420 px caption zone. In P8c (zoom 1.18) it is half cut off by the frame edge (`k2.jpg`). | Frame the peeks so the diya sits at about y 1350 to 1450: crop the panel higher (cy about 1450 in drawing px), or shrink the corridor push. Hold the same diya position in P8c. |
| 4 | 95.15 and 95.65 | **major** | SFX with no cause | The "two soft barefoot steps" (audio peaks f2855, f2870) play over B8, where he is already at the door with both feet planted and still (`s8a.jpg` f2850 to f2874). SCENES says a hard cut with no walk, so the picture never shows the steps. | Keep the approved audio and give the steps a picture: hold N6c to about 95.1, then cut to B8 on the second step, with one foot just landing (a swapped pose drawn as an edit of B8). Or open B8 on a tight shot of his feet stepping in, then cut to the wide. |
| 5 | 107.91 (hit) | minor | sync | The S8 picture sits 1 frame late in the join: S7's last frame is doubled, so S8 starts at f2845, not f2844 (checked with showinfo). The hit's audio onset is 107.912, while R8 first shows at f3239 (107.967): **+1.6 frames**. | Join with S8 frame-exact (trim one frame of S7 or check the concat), so R8 lands on f3238 (+0.6 frame). |
| 6 | 96.1 to 96.6 and 97.7 to 98.2 | minor | lip flap | Both "Mummy" lines run open states 1 and 2 only. The mouth never closes on the two m's in "Mum-my", so it reads as a held-open whisper (`mouth.jpg`). Timing on and off is right (open f2885 to f2898, f2933 to f2948, against the voice). | Put state 0 on the m onsets (about 2 frames each at "Mum" and "my"), as mouths-B8-3 or 0. |
| 7 | 100.98 to 101.53, 103.88 to 104.33 | minor | shut has no picture | Peeks 1 and 2 hard-cut from a wide-open crack to B8, which already shows a shut door and the same pose. The soft shut (about 101.3) and the fast shut have no visible action. Peek 3 closes the crack properly. | Close the crack over the last 0.15 s (soft) and 0.08 s (fast) of peeks 1 and 2, the same way P8c already does. |
| 8 | 107.46 to 107.91 | minor | geometry | Two closing motions run on top of each other: the crack narrows about its centre, and a black edge sweeps in from the left. He holds the handle on the leaf's left with the hinges on the right (`door.jpg`), so the leaf swings in on the right. | Pick one motion: the leaf edge sweeping in from the right. It is nearly invisible in the dark, so this is low priority. |
| 9 | 94.73 to 94.86 (the join) | minor | audio | About 0.13 s of digital silence (6315 zero samples) where S7's tail meets S8's start (-106 dB at f2844). Silencedetect does not flag it. The audio is approved, so this is a note only. | Let S7's room tone run 0.2 s into S8 under the cut, if the next audio pass reopens anything. |
| 10 | 96.0 to 107.9 | minor | framing / taste | B8's push (to 2.35) puts his body across most of the frame width, past the half-frame rule. Accepted as a deliberate tension push. R8's detailed, semi-realistic face is a style jump from the anime room, but it is the hook face and the brief's framing exception. | No change needed; flag for Sourabh's taste call. |

## 3. qa-s7-v1 fixes, checked in this render

| s7-v1 # | Status |
|---|---|
| 1 slams weak | **Fixed.** The whole frame shakes. Measured frame to frame: about 3 px on slam 1 (f2617 to f2618), 5 to 9 px on slams 12 to 14 (f2680 to f2692). Smoothed frame difference rises from 1.1 to 2.6 against the 0.4 floor. The threshold glow jumps on each slam; the jump is small but visible. No part-warp: the room moves as one. |
| 2 dead still in the call | **Fixed.** Swallow at 75.39, eyes to the door on the clink at 76.19 (his whisper on that face), blink at 79.01 (dropout_scan's f2372 to f2374 are this blink, designed), swallow at 80.69 (`s7sheet.jpg`). |
| 3 buzz / bell jump | **Fixed.** Straight to the PVn insert on the bell (cut f2041, bell 68.00), then N6a held to the answer. |
| 4 N6a flash | **Fixed** (N6a now held 1.75 s). |
| 5 crack light | **Fixed.** Warm amber, strongest at the floor, fading by mid-door (f2644, f2666, f2686). |
| 6 still after the glow dies | Not addressed (minor, designed stillness); still reads as a hold. |
| 7 phone lit | **Fixed.** The screen dims out by about 91.0, before the glow dies at 91.85. |

## 4. Say-see (S8)

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 94.83 | (cut) | B8 wide: him at his door, hand on the handle; the door matches S7 (handle left, hinges right, switch plate on the left wall) | MATCH |
| 95.15, 95.65 | two soft steps | he is standing still (#4) | no visible cause (major #4) |
| 96.09 to 98.33 | BETA [whispering] "Mummy...? ...Mummy..." | B8 pushing in to his face, lip flap on both words, closed in the gap (#6) | MATCH |
| 98.63 | latch and creak | crack opens over 0.35 s | MATCH |
| 98.98 to 100.98 | peek 1, drone rising | P8a: she is far, at the end door, with a slow push | MATCH |
| about 101.3 | soft shut | B8, door already shut (#7) | MATCH (weak) |
| 101.53 to 103.88 | peek 2, far clink 102.68 | P8b: meant to be closer, reads the same distance (#1) | MATCH timing, picture fails the beat |
| 104.33 to 107.63 | peek 3 empty, drone drops, relief breath 106.13 | P8c, darker (#2); the camera drifts left (104.63 to 105.38), then right (to 106.13), then settles on the relief (to 106.73), then holds | MATCH |
| 107.46 to 107.91 | door closing | crack closes, edge sweep, black for about 0.15 s | MATCH |
| 107.91 | ONE hit | R8v2 full face at 107.967 (+1.6 frames, #5), 5 px jolt and a tiny push-in, held | MATCH |
| 108.97 to 109.5 | black, ring-out ends 109.1 | black | MATCH |

## 5. SFX (S8)

| Cue | Audio | Picture | Offset |
|---|---|---|---|
| steps | f2855, f2870 | none (#4) | n/a |
| whisper | f2884 to f2895, f2932 to f2945 | mouth f2885 to f2898, f2933 to f2948 | +1 |
| open 1 creak | about f2960 to f2964 | crack opening f2960 | 0 to +1 |
| clink | f3082 (102.73) | none needed (far, unseen) | n/a |
| hit | onset 107.912 (f3237.4) | R8 f3239 | +1.6 |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 109.51 s, 3285 frames (2844 + 441).
- ebur128: -14.8 LUFS integrated, true peak -1.3 dBTP. The earlier overshoot is fixed.
- blackdetect: 104.37 to 104.73 (peek 3 opening onto the dark P8c, #2), 107.50 to 107.97 (door closing, designed),
  108.97 to 109.47 (the designed black). freezedetect: none. silencedetect (-45 dB, 1 s): none (the join's
  0.13 s hole, #9, is under the threshold).
- flicker_scan: 0 flash frames. dropout_scan: 20 suspects. Hook f108 to 111, 150 to 153, 298 to 299 (unchanged, known);
  f2372 to 2374 (the blink, designed); f2644, 2661, 2666, 2681, 2686, 2690, 2691 (slam and crack frames, designed).
  None in S8.
- Safe zones: B8 face and hands clear of the right band; R8 eyes at about y 600, face clear; the diya fails (#3).

## 7. Genuinely good (keep)

- The S7 slams now feel physical, the amber crack light is right, and the reaction states make the call alive.
- The S7 to S8 cut: the same door, handle side, switch and dead threshold (no glow under the door) in B8. It reads as
  one room.
- B8's push in to his face over the whisper, and the lip timing on and off.
- Peek 3's look-around drift and the settle on the relief breath. The black before the hit, then R8's jolt, works:
  the scare lands.
- The crack-opening device (the dark edges sliding apart) and the slow pushes into the corridor.
