# QA: hook-test-v11.3.mp4 (independent, 2026-10-28)

Reviewer did not build this. Checked against `hook-test/v11/NOTES.md` (v11.3), `hook-test/SOUND-v11.md` (v11.3),
`reviews/qa-hook-test-v11.2.md`, `reviews/taste-hook-test-v11.0.md`. Evidence: 2 fps sheets of all 17.8 s, per-frame
luma of all 534 frames, full-size frames at 1.0, 2.0, 2.67, 3.33, 3.6, 4.33, 5.0, 5.67, 6.83, 7.5, 8.67, 9.33 to 9.47
(the jolt), 11.27, 11.3, 12.67, 14.33, 14.87, 15.33, 16.67, 17.77; 2x/3x crops of every face, the doors, the PV screen
edges, the SH2 hand against the safe zone; band energy of the set 3 steps; the earshot sheet.
Scratch frames: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/v113/`.

## 1. Verdict: FAIL

1 critical, 5 major, 4 minor. Technically clean (no black, frozen or stray frames, loudness on target, the build, drop
and hit all land). It fails on one continuity break (the door's design changes between D1 and SH, #1) and on the major
count. As a hook it is now clearly scary: the two shadow flashes are the strongest images this hook has had.

## 2. Issues

| # | time | sev | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 1.4 to 2.4 (D1) against 3.0 to 11.3 (SH), crop `doorpanels.png` (3x lift: D1 left, SH4 right) | critical | continuity: prop | D0/D1 show a **two-panel door** (two raised rectangles, clearly drawn). Every SH plate (SH1 to SH4) shows a **flat slab door** with no panels. Same room, same door, a different door. The curtain shot between them softens it, and it is dark, but the panels are readable in D1 and the slab is on screen for 8 s. (The door being turned further in SH is fine: the NOTES' "still opening" read works.) | Cheapest: paint the two panel outlines onto the SH leaf (SH3 dark plate and the SH1/SH2/SH4 plates are registered within 4 px, so one mask in perspective covers all four). Or redraw D0/D1 with a flat slab. Check side by side at 3x lift. |
| 2 | 5.00 to 5.47 (SH2 flash), crop `sz150.png` (red box = icon zone) | major | safe zone | SH2's clawed hand, the key fear image, sits mostly inside Instagram's right icon column (x 940 to 1080, y 900 to 1500): the fingers span about x 880 to 1060 at y 1150 to 1450. Likes/comments/share will sit on the claws. SH1 is clear (hair tips end above y 900). | Shift the SH2 plate (or all SH plates, they are registered) 120 to 140 px left for the SH2 pulse only, or scale SH2 to 0.92 about a point left of centre, so the fingertips end at or left of x 920. Re-run `safe_zone_sheet.sh` on frame 150. |
| 3 | 11.3 to 12.4 (Y1), crop `y1face.png` | major | rule: no tears | Y1 has a thin wet drip running from the inner corner of his picture-right eye down the side of the nose. Starting at the eye it reads as a tear (the same fault as v11.2 #3; NOTES says "no sweat drop near an eye, checked", but this one is there). Y2, Y3, Y4 are clean. | Paint out the streak on Y1 (skin fill from the cheek). If sweat is wanted, beads at the hairline/temple only. |
| 4 | 14.8 to 16.8 (PV), crop `pvbot.png` | major | overlay | v11.2 #4 only half landed: the side edges are covered now, but a **light grey strip (about 10 to 15 px) along the bottom edge of the screen**, inside the bezel, is visible for the whole shot and grows with the push (y about 1490 at the start, 1780 at the end). A fainter grey line also runs along the top edge. The UI still looks pasted on. | In `ui_v112.py`, grow the UI quad 15 to 20 px along the bottom edge (and 6 px at the top), or fill the drawn screen with the UI's black before compositing. Check the last PV frame at 4x. |
| 5 | 6.6 to 11.3 (SH4), also 3.0 to 3.6, 4.07 to 5.0, 5.47 to 6.3; frame `f260.png` | major | grade / phone read | The dark plates are near-black: 99% of pixels under 28 to 48 (of 255), mean about 15. On a phone at normal brightness, outdoors or with auto-dim, this reads as a black screen. Total about 7 s of 17.8 s, and the longest stretch is **4.7 s unbroken (6.6 to 11.3)**, carrying the whisper and the bell. The hair strands at the gap (the only clue in that shot) are luma 30 to 45: invisible on most phones. | Keep the room dark but lift the reads: the door's edge highlight, the handle and the hair strands to luma 70 to 90 (a mask, not a global lift), and the floor/wall to a mean of about 22 to 25 instead of 15. Preview on a real phone at 50% brightness before the next pass. |
| 6 | 14.8 to 16.8 (PV) | major (rule question, Sourabh's call) | story rule | The brief says "never Nani's face". The Nani avatar is a detailed, realistic old woman's face, and the push to 1.85x makes it about 150 px wide at the end. It may be a deliberate morning reveal, but as written it breaks the rule. | Ask Sourabh. If the rule holds: a plain initial avatar ("N" on a dark red disc) for Nani, and the same style for Mummy ("M"), which also fixes #8. |
| 7 | 9.4 to 11.3 | minor | taste | The bell, the loudest sound in the hook, lands on the most static, darkest picture: SH4 with a 2 px jolt (v11.2 #8, not addressed). No phone at night is right, so the picture must carry it another way. | On the bell, cut to a 1.15x tighter frame of the same SH4 drawing on the gap (no new art), or speed the push from 9.4. |
| 8 | 14.8 to 16.8 | minor | UI | Mummy's avatar is a chibi cartoon, Nani's is a detailed realistic face (v11.2 #9, not addressed). | Same style for both (see #6). |
| 9 | 4.15 to 7.05 | minor | sound | The steps read as low thuds more than footsteps: the earshot's CLAP tags them "heavy thud", and the step at 6.55 has about 25 dB more energy under 300 Hz than in 300 Hz to 1 kHz, which a phone speaker barely plays. Only the last step (7.05) has a clear mid/high attack. They do get across "something is coming closer", with the rain/bed dips. | Layer a soft heel/tile slap from `steps/alt_slap_*.wav` (1 to 4 kHz attack) under sets 2 and 3, about 6 dB under the existing step, and high-pass set 1 at 150 Hz. |
| 10 | 16.8 to 17.8 | minor | pace | The end beat Y4 (the frown) holds only 1.0 s, and the drawing is almost the same as Y3 (brows and mouth only). The frown is the beat the viewer carries into the next scene. | Hold Y4 1.4 to 1.6 s if the reel allows, or start it at 16.6 by shortening the PV hold after the highlight. |

No issues: frame 0 carries the preview (D0, luma 35); no Beta on screen at night and no phone at night; Nani's figure
is only a shadow; no em-dash, Latin text only, no private data; text inside the safe zones (PV rows end at x 860);
`check_framing.py` ok.

## 3. Picture and sound events (no dialogue except the whisper)

| time | sound | on screen | verdict |
|---|---|---|---|
| 1.4 | creak, stops dead | D1 cut, door ajar | MATCH |
| 2.4 to 3.0 | the gust | W1 curtain billowing | MATCH |
| 3.6 | thunder 1 | SH1 flash (frame 108), the tall shadow | MATCH (0 frames) |
| 4.15, 4.70 | steps, far | SH3 dark | MATCH (off screen by design) |
| 5.0 | thunder 2 | SH2 flash (frame 150), closer, the claw | MATCH (0 frames) |
| 5.55, 5.85, 6.15 | steps, one bangle tick | SH3 dark | MATCH (by design) |
| 6.3 | no thunder | weak empty flash (frame 189) | MATCH (the absence) |
| 6.55, 7.05 | steps, close and dry | SH4, hair at the gap | MATCH; hair too dark to see (#5) |
| 7.3 | hard cut to room tone | SH4 push continues | MATCH (the sound drop is the event) |
| 8.10 to 8.80 | whisper "Beta..." | SH4 (off-screen voice, by design) | MATCH |
| 9.4 | the bell | SH4 jolt 2 px | MATCH, weak picture (#7) |
| 11.3 | ring carries over, stops 11.9 | Y1 startled wake | MATCH |
| 12.9 | cooker whistle (through the wall) | Y2 reach | OK (off-screen morning world) |
| 14.8 / 15.4 | (none) | PV, push onto the red Nani row | OK |
| 16.8 | (none) | Y4 frown | OK |

## 4. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 17.800 s.
- blackdetect (0.2 s, pix_th 0.10): none. freezedetect (0.003, 1.5 s): none (the SH4 push moves the handle about
  95 px over 7.3 to 11.3).
- flicker_scan: 4 flash frames (3.6, 3.67, 5.0, 5.07) = the designed lightning pulses. dropout_scan: 10 suspects
  (108 to 111, 150 to 153, 189, 190) = the flash pulses and the empty flash; all viewed, all designed.
- ebur128: -14.2 LUFS, true peak -1.5 dBFS, LRA 16.4. silencedetect (-45 dB, 1 s): none (the two quiet stretches
  7.3 to 8.1 and 8.8 to 9.4 are each under 1 s, at room tone, not digital zero).
- check_framing.py: ok.
- Luma (limited range YAVG): D0/D1 35, W1 34, SH dark 29 to 31 (full range mean about 15, p99 28 to 48), flashes 70
  to 74, morning 107 to 110. The night to morning jump at 11.3 is 29 to 107 in one frame: intended, and it works.
- Earshot (`out/hook-test-v11.3-earshot.png`): quiet open, rising short-term level, the drop at 7.3, the whisper
  alone at 8.1 (tagged "glockenspiel note" / "person breathing": its pitch, not a stray sound), the bell as the
  loudest event (+10 over the loudest thunder), "telephone bell ringing" tagged. The "UI chat pop / notification
  ding" tags are the bell bursts. The 14.4 "short vocal sound" is the far morning bhajan/colony layer: fine, but keep
  it from sounding like a person in his room.

## 5. Previous fixes: did they land

| from | fix | status |
|---|---|---|
| QA v11.2 #1 | the shadow must read | LANDED, and then some: SH1/SH2 read instantly |
| QA v11.2 #2 | no warm bar in the dark | LANDED (dark plates teal-grey, R < G < B) |
| QA v11.2 #3 | no tear streak | NOT LANDED: new art, same fault on Y1 (#3) |
| QA v11.2 #4 | no white sliver on PV | HALF: sides fixed, bottom strip remains (#4) |
| QA v11.2 #5 | one hand for the phone | LANDED: right hand in Y2, Y3, Y4 and PV (PV thumb on the right edge, 4 fingers on the left, arm from bottom right: a right hand) |
| QA v11.2 #7 | room not brighter on the drop | LANDED (31.7 to 29.5 at 7.3) |
| QA v11.2 #8 | picture event on the bell | NOT LANDED (#7) |
| QA v11.2 #9 | avatar styles | NOT LANDED (#8) |
| QA v11.2 clink | at least 0.6 s of quiet before the bell | LANDED (8.8 to 9.4 at room tone; clink 2 dropped) |
| taste v11.0 | build, drop, hit; bell not marimba; bed-side POV; dark grade; bright morning | all LANDED (the grade went a little too far, #5) |

## 6. As a viewer

**Is it scary now?** Yes. The tall long-haired shadow on the wall, then closer with the clawed hand reaching toward
the bed, is a real jolt, and the empty third flash makes you search the frame. The steps between flashes, the hard
drop to silence and the bell out of it work as one curve. About 7.5/10 as a hook now; about 8.5 with #2 and #5 (the
claw out from under the icons, and the dark shots readable on a phone). The weakest part is 7.3 to 11.3: 4 s on one
nearly black frame. The whisper saves it, but on a phone the viewer may think the video froze.

**Does the whisper give Nani away too early?** No. "Beta..." in an old woman's voice says "an elder who calls him
Beta", not "Nani". The shadow reads as a generic long-haired ghost, so the whisper is what makes it family, and the red
"Nani 3:12 AM" then explains it. It sets up the reveal instead of spoiling it. Keep it. The real spoiler risk is the
detailed Nani face in the avatar (#6), not the whisper.

**Is the morning paced well?** Mostly yes. Y1 on the ring carry-over is a good release; Y2 and Y3 at 1.2 s each read
cleanly; PV at 2.0 s with the push onto the red row is the right length to read both rows. The frown at the end is
short (#10). He stays lying throughout, as briefed.

## 7. Keep these (do not break)

- The SH1/SH2 shadows and their pulse pattern (on 2, off 2, decay), each on its thunder frame.
- The sound curve: near-silent open, the rise, the 7.3 hard drop, the whisper alone, 0.6 s of quiet, the bell +10
  over everything.
- The empty, silent third flash.
- The bed corner foreground in every night shot (the viewer stays on his side).
- The younger Beta's look and the right hand across Y2, Y3, Y4 and PV.
- The PV layout, the push and the highlight onto the red row.
