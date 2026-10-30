# QA full-v4 (reviewer C): 110 s to the end + whole-reel technical

Render: `out/full-v4-less.mp4` and `out/full-v4-more.mp4`. Video streams are bit-identical (same MD5).
Range: frames 3300 to 4591 (end of S8, S9, S10, CTA). Frames were checked from a frame-exact half-res dump of the
range (every frame) plus full-res crops, lifted 2.5x to 4x, at every mouth, cut, zip state and overlay.
Frame paths are in the scratch dir `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/40dec059-aa61-42fb-a612-6b5149915ef7/scratchpad/qaC/`.

## Verdict: FAIL

The fail is for two mouth issues: in each case Nani's mouth is visible and still while her voice plays (owner's rule).
There is also one safe-zone overlap. Nothing is broken, black, frozen or flashing. The CTA timing is right: every pill
lands on its word. The S9 zip hard swaps are clean, with no doubled hands or bags left.

## Issues

| # | Timecode / frames | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 145.20-153.07 (4356-4591) | should fix (major) | lip / say-see | CTA2: Nani's lips are clearly in frame. They sit under her nose, at about x 190-260, y 690-730, slightly parted, between her eye and the card, and you can see them on a phone at normal brightness. They do not move through "Bachcho... share karo. Comment karo... aur follow karo." or through her laugh. It is the same drawing in every frame (`nmouth.jpg`, `nmouth2.jpg`, frames 4356 to 4530 every 6). SCENES S11 asks for "hair over her mouth". | The on-brief fix: paint 4 to 6 hair strands over her mouth in CTA2 (the same strand colour and width as the hair beside it, multiplied in) so the mouth reads as hidden. If not that, a 3-state lip flap (closed, slightly apart, apart; a soft mask about 70x40 px) driven by `s11-audio-g1.wav` energy, closed in the pauses (about 146.0-146.4, 147.1-147.6, 148.6-149.7). |
| 2 | 122.70-124.40 (3681-3732) | should fix (major) | lip / say-see | SNAP close: you can see her dark gaping mouth through the hair, under the eye (frame about x 600-640, y 830-930). It stays exactly the same through the first 1.7 s of her laugh, which is loud and close: you hear three "ha" pulses and the mouth does not move (`snapz.jpg`: 3681, 3698, 3715, 3732). | On each laugh pulse, give the mouth hole a small jaw move: scale it vertically 1.0 to 1.2 to 1.0 in a feathered mask under the hair strands (the hair layer stays on top). If not that, darken the mouth shape into the hair shadow so no mouth reads. |
| 3 | 149.77-153.07 (4493-4591) | should fix (major) | safe zone | The FOLLOW pill spans y 1426-1557 (measured at 4560; it rises to 1584 during its pop at 4496). That is 57 px into Instagram's caption zone (y > 1500), so the lower third of the word FOLLOW will sit under the username and caption (`sz4560.jpg`). | In `render_cta_v4.py`, scale all pills to 0.85 and set `PILL_Y = {"share": 1200, "comment": 1320, "follow": 1440}`. That puts FOLLOW's bottom at about 1495 and also clears #4. Keep the overshoot inside 1500. |
| 4 | 146.53-153.07 (4396-4591) | nitpick | overlay | The top of the SHARE pill (y 1126) covers the card's bottom edge by about 15 px (card bottom about y 1140) (`cardpill.jpg`). | Fixed by #3: SHARE's top moves to about 1145. |
| 5 | 117.87-118.37 (3536-3551) | nitpick | lip | First whisper "Nani...?": the mouth holds one open shape (state 2) for 14 frames across both syllables, with no close on the second "n" (`mouth_n1.jpg`, `mz1.jpg`). Sync is right (opens within 2 frames of the voice, closes on its end). | Use `states(..., cap=3)` as on the second call, or force a 2-frame close at about 3542-3543 (the take's dip at about 0.60 s). |
| 6 | 128.10 (3842 to 3843) | nitpick | expression pop | Waking: in the same framing he goes from eyes shut (YA) to fully open, brows up, eyes looking left (Y1-confusedL) in one frame. It reads as a jump cut on his face (`j1.jpg`). | Add a 2-frame half-lid in-between, or a 3-frame dissolve limited to the eye and brow region (the faces are aligned, so no ghost). |
| 7 | 112.88-113.25 (end of S8 black) | nitpick (carried) | audio | The black beat before S9 drops to about -110 dBFS (not exact zero, but it sounds like digital silence). silencedetect: 112.71-113.94. It was not listed as designed. | Run the same very low room tone as item 6 of `audio_full_v4.py` (-66 dBFS, 80 ms fades) from 112.75 to 113.30. If it is designed, write that in SCENES. |

Carried, unchanged and not counted: the "Follow karo" card is on screen from "Bachcho" (before "follow"), qa-full-v3b
#13. S10c held still under the narrator, 139.68-142.6 (designed).

## Say-see (my range)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 117.80-118.33 | BETA "Nani...?" (whisper) | Beta, push in to his face (3525-3564); mouth 3536-3551 | MATCH (see #5) |
| 119.88-120.82 | BETA "Nani..." (louder) | Beta at the door (3589-3633); mouth opens 3599, closes 3601-02, wide 3608-3620, closed 3623 | MATCH |
| 122.70-125.7 | NANI laugh x3 | her close-up 3681-3732 (mouth static, #2), then Beta's terror (listener, not flapping) | MATCH in staging, mouth fails #2 |
| 129.05-130.5 | MUMMY off "Beta, idhar aana!" | Beta in bed, lips closed; his eyes snap toward her at 129.30 (3879) | MATCH |
| 130.82-132.9 | BETA "Haan, aata hoon Mummy." | Beta, mouths-Y1: opens 3929 (voice 3928), closes 3946-52 (gap), 3962-63, 3974-75 ("M"), closed 3987 (voice end 3987) | MATCH (within 1 frame; no seams at 2x, `j3.jpg`) |
| 139.68-142.6 | NARR "Aur mat bulao Nani ko..." | S10c held, darkening | MATCH (voice-over) |
| 142.85 | NARR "Nani kuch kehna chahti hain" | S10c sinks to dark 142.6-142.9, CTA1 rises 142.9-143.5 (no doubled bag, `cta1.jpg`) | MATCH |
| 145.20-150.77 | NANI "Bachcho... share karo. Comment karo... aur follow karo." | CTA2 cut at 4356 = 145.20 on "Bachcho" | MATCH in staging, mouth fails #1 |
| 151.12-153.07 | NANI laugh, fading | CTA2 held, slow push | as #1 |

Pills (first visible frame, fade and rise): SHARE 4393 (146.43) on "share" 146.42 (+0.01 s); COMMENT 4430
(147.67) on 147.68 (-0.01 s); FOLLOW 4493 (149.77) on 149.74 (+0.03 s). All within 0.25 s. The pills and card never touch her eye
(eye at about x 260, y 560).

## SFX on picture (my range)

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| close-up hit | 111.63 | Nani at the door close-up, 3349 | 0 |
| flicker + far thunder | 114.23, 116.53, 118.83 | flash frames 3427, 3496, 3565 | 0 |
| zip pulls 1, 2, 3, 5 | 114.83, 115.93, 116.98, 121.18 | hard swaps 3445, 3478, 3509/3510, 3636 (+ jolt) | 0 to 1 frame |
| crack + laugh | 122.68 | snap cut and light at 3681 | 0 |
| body thud | 126.20 | the floor shot 3786 (on its 3-frame jolt) | 0 |
| steps, door (off screen) | 133.3-135.8 | the empty room, door out of frame | designed off-screen |
| drone swell | 136.67 | cut under the bed 4100 | 0 |

Zip and hands: every pull is a clean hard swap. At full res I found no doubled hands, zips or handles at 3444-3446,
3477-3479, 3508-3511, 3566-3568 or 3633-3641 (`zA/zB/zC/zD/zE.jpg`). Hands at the snap (3705): two hands, bangles,
fingers whole (`snaphands.jpg`).

## Scripted results (whole reel, both files)

- ffprobe: 1080x1920, 30/1, H.264, 4592 frames, 153.0667 s. AAC 48 kHz stereo, 153.067 s. Audio and video match.
- blackdetect: 45.67-46.03, 56.43-59.90, 66.20-67.47, 100.97-101.20, 108.07-109.53, 110.77-111.63, 112.67-113.23,
  126.77-127.50, 142.70-143.00. All are designed dark or black beats (same as v3b, plus the CTA sink). Identical in both files.
- freezedetect (n=0.003, d=1.5): none in either file.
- flicker_scan: 0 flash frames (less and more).
- dropout_scan: 15 suspects, the same in both: 108-111, 2713, 2730, 2750, 2759, 2760 (outside my range), and 3429-3430,
  3496-3497, 3567-3568. The three pairs in my range are the lightning flash decays (`flash.jpg`): false hits.
- ebur128: less -14.9 LUFS, true peak -1.4 dBTP. more -15.2 LUFS, true peak -1.3 dBTP. Both pass.
- silencedetect (-45 dB, 1 s): 8.52-10.18, 94.98-97.41, 112.71-113.94 (both files). The only exact digital zero over
  50 ms is 94.99-97.14 (designed). 144.48-145.23 now has room tone: -67 to -70 dB in the voice-only stem and -28 to
  -38 dB in the music mix, with no zero samples.
- check_framing.py: ok.

## Good, do not break

- The CTA clock: the cut to CTA2 lands exactly on "Bachcho", and every pill is within 0.03 s of its word.
- S9's hard zip swaps and the pull-5 jolt are clean. Lightning, crack, thud and swell all land on their frames.
- Beta's two calls and "Haan, aata hoon Mummy" lip-sync within 1 frame. The mouth patches are seamless at 2x and 4x.
- S10c sinks to dark, then CTA1 rises: no doubled bag (old #8 is fixed).
- The 144.48 room tone is in, so there is no digital zero before Nani's line.
