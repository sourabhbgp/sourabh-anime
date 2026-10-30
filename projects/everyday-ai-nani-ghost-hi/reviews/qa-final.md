# QA final: out/full-v4-less.mp4 (2026-10-30)

Independent QA per `.claude/skills/reel-qa`. Frame numbers are global (30 fps, frame = t x 30). Evidence (strips, crops,
envelopes): `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/40dec059-aa61-42fb-a612-6b5149915ef7/scratchpad/qaF/`
(`face1-3.png` every frame of the S10 face shot; `sit_s.png`, `sit_vs_empty.png`; `mouths.png`; `hand_sit.png`;
`hand_cta.png`; `cta4.png`; `s9m_s.png`; `sheet/s01-18.jpg` 2 fps sheets; `comb0-2.jpg`).

## 1. Verdict: PASS on picture and sound. One DELIVERY BLOCKER: the file size (#1). Post a re-encode, not this file.

No critical issue, no MISMATCH, no continuity break, no new hand error. 1 should-fix (major), 4 minor, 2 nitpicks. The
items already accepted (the 0.37 s panic gasp after the call cut, S7b's clenched-teeth fear face, the designed digital
silence 94.99 to 97.13, the 2-frame tail into S8, no lever press on peek 3) were not re-flagged.

## 2. Issues (by time)

| # | Frames / time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | whole file | **blocker (delivery only)** | file | 1,300,777,372 bytes (1.30 GB), video at 67 Mbps. Instagram's Reels upload limit is lower than this, and the last posted reels were 63 to 110 MB. The picture and sound are fine; the file is just a master. | Make a delivery copy and post that: `ffmpeg -i out/full-v4-less.mp4 -c:v libx264 -preset slow -crf 17 -profile:v high -pix_fmt yuv420p -r 30 -c:a copy -movflags +faststart out/reel07-final.mp4` (expect about 60 to 150 MB). Audio is stream-copied, so loudness stays the same. Check: ffprobe 4649 frames / 154.97 s, blackdetect and freezedetect as below, then play it end to end in QuickTime. |
| 2 | 4029 to 4030 (134.30 to 134.33), sound 135.85 / 136.95 | should-fix (major) | cut / continuity | S10b-sit-uneasy hard-cuts to S10b (empty room) at the **same framing** (both `view(..., 1.06, 870, 1100)`), so he disappears in one frame (`sit_vs_empty.png`). The door is not in shot, and the door open/close sounds only come 1.5 s and 2.6 s after he has gone. With no footsteps, in a ghost reel this reads as him vanishing (or as a glitch), not as him going out. | Pick one: (a) move the cut to the door-open sound: hold the sit frame until T_DOOR_OPEN (135.85) and cut on the door, so the door explains the empty room; or (b) keep the picture and move T_DOOR_OPEN to about 0.15 s after the cut (134.48), with the close 1.1 s later; or (c) cross-dissolve sit to empty over 0.6 to 0.8 s ending on the door-open sound (one figure fading, not two faces, so it is safe). (a) is the simplest and keeps the swell timing if T_SWELL is not changed. |
| 3 | 3842 to 3843 (128.07 to 128.10) | minor | SFX sync | The jolt cut (sleeping YA to Y1-shaken) lands at 128.10; the waking gasp starts at 127.99 and peaks at 128.03 to 128.07. Picture about 3 frames after the sound (`t_breath = S10 + T_BREATH + 0.05`). | `t_breath = S10 + M.T_BREATH - 0.05` (cut at about 128.00, frame 3840), so the eyes snap open on the gasp. |
| 4 | 3872 to 3884 (129.05 to 129.47) | minor | say-see / mouth | Mummy's off-screen "Beta, idhar aana!" starts at 129.05 (T_MUMMY 1.55), but the shaken face with parted lips (its own drawn mouth) holds until 129.50 (T_CALM 2.0). For 13 frames his mouth is open while she speaks; a viewer can read "Beta" as coming from him. | Switch to Y1-uneasy (lips closed) at T_MUMMY: `T_CALM = 1.53` (or end the shaken face at `S10 + M.T_MUMMY - 0.03`). The breaths are mostly over by then. |
| 5 | 3989 to 4029 (132.97 to 134.30) | minor | everything moves | The sit frame is a dead still for 1.37 s (static camera at 1.06, no part moves). The brief's "glances back at his bed" is not visible: his eyes look to picture-right, away from the bed. | Give it a slow eased push (1.06 to 1.08) like the empty-room shot. If fix #2 (a) lengthens this hold to about 2.9 s, the push is required. |
| 6 | 3884 to 3885 (129.47 to 129.50) | minor | transition | Shaken to uneasy is a one-frame swap of the whole face (eyes jump from up to picture-left, brows, mouth closes). It reads as a hard expression pop; acceptable in anime, but it is the only pop in an otherwise calm shot. | Optional: put 2 frames of the closed-eye face (or a half-blink) between them, so the change reads as a blink. Do not dissolve (two faces). |
| 7 | 3733 to 3790 (124.43 to 126.33) | nitpick | mouth in silence | F9 terror: his mouth is wide open, silent, under her laugh. A drawn scream face, accepted in earlier passes; noted only because the rule says flag it. | None unless Sourabh asks. |
| 8 | 3382 to 3418 (112.72 to 113.94) | nitpick | sound | Known from qa-s10-v1 #4: 1.2 s under -45 dB on the black into S9. Designed. | None. |

## 3. S10 and CTA frame by frame (the changed parts)

S10 starts at frame 3825 (127.50); the CTA at frame 4220 (140.67).

| Time | Frames | On screen | Check |
|---|---|---|---|
| 126.77 to 127.47 | 3803 to 3824 | black after the faint | designed |
| 127.50 to 128.07 | 3825 to 3842 | YA, asleep, warm morning (the hook's morning) | clean hard cut from black; the bed, phone and pillow match the hook (S1/S2) |
| 128.10 to 129.47 | 3843 to 3884 | Y1-shaken, eyes wide, lips parted, over the fast breaths | one drawing, camera drifts slowly (no part warp); see #3, #4 |
| 129.50 to 130.90 | 3885 to 3927 | Y1-uneasy, lips closed, through Mummy's call | closed mouth = the sheet's closed state (`mouths.png`); listener makes no gesture |
| 130.93 to 132.93 | 3928 to 3988 | his reply on mouths-Y1 | opens at 130.93 on the voice onset (130.9); closes 131.53 to 131.77 on the "Haan, / aata" gap (audio dip 131.5 to 131.7), closes for the m of "Mummy" (132.47), closed at 132.90 as the voice ends (132.85). One mouth source for the whole reply. PASS |
| 132.97 to 134.30 | 3989 to 4029 | S10b-sit-uneasy, wide | hand checked at full size (`hand_sit.png`): his right hand curls over the mattress edge, back of hand to camera, 4 fingertips over the edge, thumb hidden under it: a plausible grip. Feet, ears fine. See #2, #5 |
| 134.33 to 137.63 | 4030 to 4129 | S10b empty room, slow push | room matches the sit frame (bed, pillow, blanket, desk, chair, shelf, window light). Door sounds at 135.85 and 136.95 off screen |
| 137.67 to 143.6 | 4130 to about 4308 | S10c-open: low floor shot, the blue bag under his bed, zip open (the contents she unpacked) | cut on the swell; the camera finds the bag in 2 s and stays; the shot darkens under the narrator. The bag matches S4 and S9 (blue, frayed handles, pale patch) |
| 143.70 to 144.00 | 4311 to 4319 | dip to black | on the narrator's breath between phrases; clean |
| 144.0 to 146.17 | 4320 to 4385 | the same floor shot, dark, her one milky eye beside the bag | "Nani kuch kehna chahti hain" over it: MATCH |
| 146.20 to 154.97 | 4386 to 4648 | close: her eye past the bag, the torn "Follow karo" card, SHARE / COMMENT / FOLLOW pills | cut lands on "Bachcho" (146.19). Pills pop on share (147.41), comment (148.67), follow (150.42), each 4.5 s or more on screen; centred (x about 356 to 723), bottom edge inside y 1500, nothing in the right UI strip. Card hand at full size (`hand_cta.png`): index and middle fingers on the card's face, ring and little finger curled, thumb behind the card: a real pinch grip. Her mouth is hidden (voice off the visible face, as designed). Laugh 151.6 to 154.6, after "follow karo"; picture ends at 154.97 |

S9 snap (changed, no zoom): her head snaps up on the lightning at about 122.70 with the laugh's onset (audio 122.6 to
122.7): in sync, no zoom, the room does not wobble (`s9m_s.png`).

## 4. Say-see (lines in the changed parts)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 127.95 to 129.5 | (his fast waking breaths) | his face, jolting awake | MATCH (jolt about 3 frames late, #3) |
| 129.05 to 130.47 | MUMMY (off): "Beta, idhar aana!" | his face listening | MATCH, after the first 0.42 s (#4) |
| 130.9 to 132.85 | BETA: "Haan, aata hoon Mummy." | his face, lip flap on mouths-Y1 | MATCH |
| 135.85, 136.95 | (door open, door close, off screen) | empty room | the cause is off screen and he has already gone (#2) |
| 140.9 to 143.2 | NARRATOR: "Aur mat bulao Nani ko..." | the bag under the bed | MATCH |
| 143.9 to 145.4 | NARRATOR: "Nani kuch kehna chahti hain." | her eye beside the bag | MATCH |
| 146.19 to 150.9 | NANI: "Bachcho... share karo. Comment karo... aur follow karo." | her eye and the card, pills on the words | MATCH |
| 151.6 to 154.6 | her laugh | the same | MATCH |

Rest of the reel (hook to S9): the 2 fps sheets show the same cuts and continuity as qa-full-v4b; the lever and door-press
hands in S8/S9 were re-checked at full size (back of right hand pressed on the door at the lever, thumb on the correct
side, no pass-through). No change found.

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264 yuv420p, AAC 48 kHz stereo; 4649 frames; video 154.967 s = audio 154.967 s. Size
  1.30 GB at 67 Mbps (#1).
- ebur128: **-14.9 LUFS** integrated, true peak **-1.1 dBTP**, LRA 15.5 LU. PASS.
- blackdetect (d 0.2, pix 0.10): 45.67 to 46.03, 56.43 to 59.90, 66.20 to 67.47, 100.97 to 101.20, 108.07 to 109.53,
  110.77 to 111.63, 112.67 to 113.23, 126.77 to 127.50, 143.70 to 144.00. All designed (dark S5, the beat, crack, empty
  peek 3, the black after the hit, the black after the faint, the narrator dip).
- freezedetect (n 0.003, d 1.5): none.
- silencedetect (-45 dB, 1 s): 8.52 to 10.18 (hook), 94.98 to 97.40 (the designed silence), 112.72 to 113.94 (#8),
  132.92 to 135.70 (S10, Sourabh's no-ambience ending; floor about -63 dB, not digital zero; the door then speaks).
- flicker_scan: 0 flash frames in 4649.
- dropout_scan: 13 suspects (108 to 111 hook flash; 2713, 2730, 2750, 2759, 2760 slam shakes in the split screen; 3429,
  3430, 3496, 3497 S9 lightning). All looked at: no missing panel or overlay.
- check_framing: ok (all camera scales at most 1.1).
- Not done: QuickTime playback end to end (do it on the delivery copy, #1).

## 6. Genuinely good (keep)

- The wake: black, the hook's peaceful sleeping face for 0.6 s, then the terrified jolt on the gasp. It rhymes with the
  hook and sells "was it a dream" without a word.
- The reply's lip flap is clean: one mouth source, opens on the voice, closes in the gap and on the m, closed in silence.
- The empty-room-to-bag cut on the swell, and the bag shot's slow find-and-stay; the open zip pays off S9's unpacking.
- The CTA: the cut lands on "Bachcho", pills pop on their words and sit clear of every UI band; the card grip is real.
- Loudness, true peak and A/V length all pass.
