# QA: hook-test-v11.4.mp4 (independent, 2026-10-28)

Reviewer did not build this. Checked against `hook-test/v11/NOTES.md` (v11.4), `hook-test/SOUND-v11.md`,
`hook-test/v11/mix_v114.py`, `hook-test/v11/cues_v114.py`, `reviews/qa-hook-test-v11.3.md`, the earshot sheet.
Evidence: 2 fps sheets of all 18.6 s, per-frame luma of all 558 frames, full-size frames 10, 60, 108, 135, 150, 189,
197, 200, 225, 270, 281 to 283, 300, 338, 339, 345, 445, 500, 557; 3x/4x crops of the doors (D1 against SH1, SH2,
SH4), the right wall strip on SH1/SH2/SH3/SH4, the ceiling fixture, Y1's eye, the PV screen edges; RGB means of the
night plates against v11.3; 1 to 4 kHz attack of every step in v11.3 and v11.4.
Scratch frames: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/v114/`.

## 1. Verdict: PASS (with one major to fix before Sourabh sees it)

0 critical, 1 major, 3 minor. Every v11.3 fix landed. Technically clean. One new problem from the regrade: the SH3
dark plate and the SH4 plate no longer match (the room jumps from grey-black to blue-lit on the 6.8 cut, #1).

## 2. Issues

| # | time | sev | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 6.8 (cut SH3 dark to SH4), frames `f200.png` / `f204`, `dark2.png` | major | grade continuity (light) | The SH4 lift went much further than SH3's. Wall RGB at the cut: SH3 about (16, 20, 21), neutral grey-black; SH4 (14, 45, 58), clearly blue-lit. Whole-frame mean luma 20 to 27. In v11.3 the same cut was 23 to 27 on blue. The same room, the same moment, and with no flash or sound on the cut it reads as "the light changed". SH3 is the odd plate: D0/D1/W1 and SH4 are all teal; SH3 alone is grey. The ceiling downlight shows the same thing: blue lens in D0 and SH4, dark in SH3. SH3 dark also stays the least readable plate (mean 20, p99 35). | Grade the SH3 dark plate to SH4's hue (teal, R < G < B like D0) and bring its wall to about 2/3 of SH4's level (wall B about 40 to 45, mean luma about 23 to 24), so SH3 to SH4 is a small step. Same door-highlight mask on SH3 as on SH4. Check the 6.8 cut pair side by side, and the 3.0 cut W1 to SH3. |
| 2 | 3.6 to 3.9 (SH1 flash), 5.0 to 5.4 (SH2 flash), 6.8 to 11.3 (SH4), crops `right2.png`, `right3.png` | minor | paste seam (new: right wall strip) | The 220 px right extension shows. (a) The quilt's grid stops at about x 930 and smears sideways into horizontal streaks to the edge (y about 1380 to 1500): plainest on the two flashes, where the quilt is brightest. (b) The extended wall has a row-streak ("ladder") texture with a faint vertical seam near x 880 to 900 on SH4 and SH1, unlike the grainy wall left of it. Most of it is inside Instagram's right icon column (x 940+, y 900 to 1500), which hides much of it on the feed, and SH4 is dark, so minor; it shows on a full-screen preview and the grid. | Fill the strip with the wall's own texture (copy/mirror a 220 px band of the real wall from x 600 to 820, with the same falloff) instead of the per-row edge colour; continue the quilt by mirroring its last 200 px (the grid lines then keep going) or let the quilt fall off into shadow before x 900. Check frames 108, 150, 225 at 2x. |
| 3 | 4.15, 4.70 | minor | sound | Sets 2 and 3 now have a clear tile attack (1 to 4 kHz peak 11 to 15 dB over the floor at +30 ms on 5.55, 6.15, 6.55, 7.05; in v11.3 it was 3 to 5 dB). Set 1 (far) still has none (3 to 5 dB), so the first two steps can read as a low knock. This is the "far" design and the earshot tags the first set "small soft footstep", so it is acceptable. | Optional: a slap 9 to 10 dB under set 1's peak, through the same 3 kHz lowpass, so the far steps are far footsteps rather than thuds. |
| 4 | none (process) | minor | build | `cues_v114.py` still writes `cues_v113.json` (the `__main__` block). Running it overwrites v11.3's cue file. | Write `cues_v114.json`. |

No issues: frame 0 carries the preview (D0); no black, frozen or stray frames; no em-dash, Latin text only, no private
data; PV text inside the safe zones; `check_framing.py` ok. Nani's photo in the call list not flagged (the
coordinator's call). The thin light hairline along the top edge of the PV screen (4x only) reads as the glass edge:
fine.

## 3. Picture and sound events (no dialogue except the whisper)

| time | sound | on screen | verdict |
|---|---|---|---|
| 1.4 | creak, stops dead | D1 cut, door ajar | MATCH |
| 2.4 to 3.0 | the gust | W1 curtain | MATCH |
| 3.6 | thunder 1 | SH1 flash (frame 108) | MATCH (0 frames) |
| 4.15, 4.70 | steps, far | SH3 dark | MATCH (off screen by design) |
| 5.0 | thunder 2 | SH2 flash (frame 150), the claw | MATCH (0 frames) |
| 5.55, 6.15 | steps with tile slap | SH3 dark | MATCH (by design) |
| 6.3 | no thunder | empty weak flash (frame 189) | MATCH |
| 6.55, 7.05 | steps, close and dry | SH3 then SH4 (cut 6.8), hair at the gap now visible | MATCH |
| 7.3 | hard cut to room tone | SH4 push | MATCH (the v11.3 dimming at 7.3 is gone) |
| 8.4 | whisper "Beta..." | SH4 (off-screen voice, by design) | MATCH |
| 9.4 | the bell | punch-in to 1.15x on the gap (frame 282) + jolt | MATCH (0 frames) |
| 11.3 | ring carries over, stops 11.9 | Y1 startled wake (frame 339) | MATCH |
| 12.9 | cooker whistle, through the wall | Y2 reach | OK |
| 14.8 / 15.4 | none | PV, push onto the red Nani row | OK |
| 16.8 to 18.6 | none | Y4 frown, 1.8 s | OK |

## 4. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 18.600 s (the NOTES' 18.6).
- blackdetect (0.2 s, pix_th 0.10): none. freezedetect (0.003, 1.5 s): none.
- flicker_scan: 2 flash frames (3.6, 5.0) = the designed lightning. dropout_scan: 10 suspects (108 to 111, 150 to
  153, 189, 190) = the flash pulses and the empty flash, all designed.
- ebur128: -14.1 LUFS, true peak -1.5 dBFS, LRA 16.7. silencedetect (-45 dB, 1 s): none.
- check_framing.py: ok.
- Luma (YAVG): D0/D1 35 to 36, W1 34, SH3 dark 31 to 34, flashes 79 / 86, SH4 37 to 40, morning 107 to 111, PV 84 to
  107 with the push.
- Earshot (`out/hook-test-v11.4-earshot.png`): quiet open, the rise, the drop at 7.3, the whisper alone, the bell the
  loudest event, "telephone bell ringing" tagged; one step tagged "small soft footstep"; the "UI chat pop /
  notification ding" tags are the bell bursts.

## 5. Previous fixes: did they land

| from | fix | status |
|---|---|---|
| QA v11.3 #1 | door design D1 to SH | LANDED. The SH leaf now has D1's two panels and mid rail in the right perspective, hinges and handle on the same sides. At 3x it reads drawn, not pasted: no seam at the panel edges, the lines follow the leaf. The SH leaf is a little more mottled than D1's smooth leaf (the multiply carried the grain); invisible at phone size. |
| QA v11.3 #2 | SH2 fingertips out of the icon column | LANDED: fingertips end at about x 880 (zone starts at 940). SH1 hair also clear. |
| QA v11.3 #5 | dark stretches readable | LANDED for SH4 (the long 4.5 s stretch): mean 26, p99 72 to 91, door, switch, chair and the hair at the gap all read. SH3 dark still near-black (p99 35), but each SH3 stretch is under 1 s between flashes. See #1 for the grade match. |
| QA v11.3 #3 | no tear-like drip on Y1 | LANDED: clean at 2x, no streak from the inner eye corner. |
| QA v11.3 #4 | PV strip | LANDED: bottom edge clean at 4x; top edge only a glass-edge hairline. |
| QA v11.3 #10 | Y4 held longer | LANDED: 1.8 s (16.8 to 18.6), not a frozen frame. |
| QA v11.3 #9 | steps read as steps | LANDED for sets 2 and 3 (clear 1 to 4 kHz attack); set 1 left far by design (#3). |
| QA v11.3 #7 | picture event on the bell | LANDED: the punch-in on the gap hits on frame 282 with the bell; strong. |
| new | right wall strip | seams and quilt smear, minor (#2) |
| new | bell reframe | clean: the same drawing, consistent room, no edge exposed |

## 6. Keep these (do not break)

- The SH1/SH2 shadows and their pulse pattern, each on its thunder frame; the claw now clear of the icons.
- The painted door panels on SH (they hold up at 3x).
- SH4's readable grade and the hair at the gap; the bell punch-in.
- The sound curve: quiet open, the rise, the 7.3 drop, the whisper alone, the quiet before the bell, the bell +10.
- The morning: Y1 clean eye, Y2/Y3 right hand, the PV push onto the red row, the 1.8 s frown.
