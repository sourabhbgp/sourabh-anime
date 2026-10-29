# QA: out/full-v4-less.mp4 and out/full-v4-more.mp4, range B (45 to 115 s, frames 1350 to 3450), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Every frame 1330-3469 of full-v4-less extracted at full size and compared
with full-v3d (same frame numbers in this range). Real picture changes vs v3d: the S4 push and fade through black
(1316-1390) and the mouth on B8 only (2950-3030; a difference image at 2960 changes only x 622-661, y 779-836).
Everything else in the range (S5 after the fade, beat, S6, S7, the peeks, S9 start) is v3d to the grain (encode
noise only). Every talking span was cropped at 2x to 3x with the brightness lifted 2 to 3x and stepped frame by
frame against a 30 fps audio envelope of out/full-audio-v4.wav. Mouth logs: s8-v7 and s67-v7 are on an old clock,
**full frame = log frame + 70** for both (checked against the audio onsets). Frames are 0-based (time = frame / 30).
Audio checked on the decoded AAC of both MP4s and on the WAVs.
Evidence (scratch): `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/40dec059-aa61-42fb-a612-6b5149915ef7/scratchpad/qaB/`
(`v4/NNNN.jpg` = frame NNNN; `z1.jpg`, `z2.jpg`, `k*.jpg`, `kB*.jpg` Kaun mouths; `c6a/b/c.jpg` S6 mouths;
`hm.jpg` Haan Mummy; `mm*.jpg` Mummy; `t45*.jpg` S4/S5 fade; `cut_*.jpg` every S8 cut; `rimA/B.jpg`, `s6f.jpg` S6
states; `s5e.jpg` S5 swaps; `aud.txt` 0.25 s levels less/more/base/v3d).

## Verdict: PASS (0 blockers, 3 should fix, 5 nitpicks)

The new work is clean: the "Kaun...? ...Kaun...?" lip flap, the S4 to S5 fade through black and the music under
the call. The three should-fix items are all audio: a tick and level jump where the S4 crickets re-enter at 45.17,
the call music cutting off in a quiet gap at 84.90, and Mummy's tired line still as loud as the hit and louder than
the slams.

## Issues (by time)

| # | Time (frames) | Severity | What is wrong | Exact fix |
|---|---|---|---|---|
| 1 | 45.167 (1355), both files | should fix | The S4 to S5 sound bridge (S4 crickets 3.8-5.0 s) starts **with no fade-in**. The S4 bed has already died to -46.5 dB RMS (45.07-45.17), then in one sample the mix jumps from 0.0001 to 0.0132 (about -38 dBFS). The result is a tick plus a +12 dB jump (-46.5 to -34.3 dB) on the first frame of the fade to black. Clicks scan: transient at 45.171, ratio 12x. v3d had no event here. | In `audio_full_v4.py` give the tail a fade-in: `env = np.linspace(1,0,n)**1.5`, times a 40 ms raised-cosine ramp on the first 1920 samples. Better: start the tail at 45.05 and crossfade it over 150 ms into S4's own fading crickets, so the level never drops and comes back. |
| 2 | 84.90 (2547), both files | should fix | M3 ("Long Note Four") ends with a 20 ms fade (`fo` 0.0). That lands 0.40 s **after** the phone-drop thud (84.50, frame 2535) and 0.3 s before the first knock, in a quiet gap (room about -41.6 dB, music about -40 dB in the last 50 ms). The cut is exposed: the sustained note stops on no picture or story event. | Either stop M3 on the drop thud (end 84.50, so the thud masks the stop) or give it a 0.5 s fade that ends by 85.15. |
| 3 | 56.9-57.1 (1707-1713), 70.7-73.1, 89.6-92.3, 112.0; both files | should fix (carried from v3d) | Owner check "the slams and the hit still the loudest moments" fails for the slams. Momentary loudness (ebur128 M): **hit 112.0 = -8.3 LUFS**, which leads by only 0.1 LU over **Mummy's tired "Phone rakho" at 57.0 = -8.4**. The phone bell (70.7 / 71.3 / 73.1) is -10.1 / -9.1 / -9.1. The **slams top out at -12.0** (91.9-92.1): 3.6 LU under an ordinary, sleepy line from Mummy. v3d had the same levels (Mummy -8.4, hit -8.8). | Bring Mummy's line (56.45-60.0) down 4 dB (she is tired and at the door, not close). Optionally raise the last 6 slams by +2 dB (true peak stays under -1). Keep the hit at least 2 LU above anything else in S5 to S8. |
| 4 | 76.13-76.17 (2284-2285); also 58.93 (1768) | nitpick | Mummy's "Kal" is the same pattern: 1765-1767 closed, 1768 (the k onset, -21.5 dB) lips already parted, open 1769-1770. S6 "Kaun?": on the k onset (audio rises at 2285, -17.9 dB) the mouth is state 1, a slit showing teeth, not closed. The owner's rule is "k closed, au open, n half" (S8 now follows it). The open state then starts on 2287, one frame after the loudest frame (2286, -9.7). | Set mouths-N6b to state 0 on 2284-2285 and state 2 from 2286. Keep 2291-2292 at state 1 (the n). Optional: Mummy state 0 on 1768. |
| 5 | 61.10-61.37 (1833-1841) | nitpick | "Haan" is one syllable, but the mouth goes open (1835-1837), then slit (1838-1839, still loud at -11.7/-12.4), then **open again** (1840-1841) on the falling n (-15/-20). It reads as a flutter. The "Mummy" closures now land: onset 1849-1850, mm 1856-1857, closed 1862 (qa-full-v3b #2 fixed). | Use 1833 small, 1834-1839 open, 1840-1842 small (the n), 1843 closed. |
| 6 | 74.90-74.93 (2247-2248), 75.43 (2263), 80.50-80.53 (2415-2416) | nitpick | S6 small mouth slips. [gulps] opens the mouth (state 1) where a gulp is a closed swallow. "Hello" reopens to state 2 on its decaying tail (2263, -26 dB) after closing to state 1. The whispered "Hello" drops to a slit for 2 frames in the middle of a steady vowel (-23 dB). | State 0 on 2247-2248. State 1 on 2263. Hold state 2 through 2415-2416. |
| 7 | 77.0-77.73 (2310-2331) | nitpick | During the silent breathing on the line, the "fear" state's own drawn mouth (a grimace showing teeth) sits for 0.73 s between the closed line (2308) and the pressed lips (2332). In silence that is three different mouths in about 1 s. It is static, not flapping. | Optional: paste mouths-N6b state 0 over N6b-fear, or a closed grimace without teeth. |
| 8 | 45.17-51.94 and 100.96-108.06, MORE only | nitpick (for the more/less decision) | In MORE, M2 under the steps sits 4-5 dB above the footstep and room layer in RMS (music -32.8 to -26.0 dB vs scene -37.7 to -29.6 dB). The steps' peaks still clear the music peaks by 2-4 dB, so the steps stay audible, but the scare reads more as score than as footsteps. M4 under the peeks is the same: about +4 dB over the room and breath. Both stop hard on story turns (51.94 = his held breath / the shadow stops; 108.06 = the cut to the empty corridor), which is correct. | If MORE is chosen, take M2 and M4 down 4 dB, or duck M2 3 dB on each step. LESS needs nothing here. |
| 9 | 45.17-45.73 (1355-1372) | nitpick | The fade-out holds S4's last frame (1354), so the diya flame is frozen for 0.6 s while it dims. The flame is animated: bright and tall on 1348-1352, then pale and thin on 1353-1354 (`flame.jpg`), so the fade starts on the pale state and freezes it. It only shows if you step frame by frame (it is already under 50% by 1361). | Render S4 18 frames longer and fade the live frames (the push continuing) instead of the held one. |

## Checked and clean

- **S8 "Kaun...? ...Kaun...?" (new).** First Kaun: closed on the k burst (2955, -25.8 dB), opens 2956, open
  2957-2963, eases 2964-2965, closed 2966 to the end of the pause. Second Kaun: closed on the k (3008, -21.2), open
  3009-3015 (peak 3013-3014 on state 2), half 3016-3017, closed from 3018 to the cut at 3029. Closed through the
  silent 99.0-100.2 gap and the breaths. At 3x with brightness lifted, no seam, no rim, no colour step and no double
  mouth on any frame, even during the fast push (2941-2970). The closed state matches the drawn closed mouth at 2985
  and 3006. Only the mouth box differs from v3d.
- **S4 to S5 fade through black (new).** The push into the diya is anchored on the flame (the diya stays at x
  660-820 from 1316 to 1354, with no drift). The fade-out runs 1355-1372 (mean 57 to 0.6), true black at 1373, and
  the graded S5 fades in 1374-1390 with no grade pop at the end (mean 8.7 to 9.1). There is no frame of the ungraded
  S5.
- **Music under the call (new, both files).** M3 enters at 65.43 under the black beat with a 2 s fade. Speech stays
  on top: total minus no-music is at most 0.1 dB over "Hello"/"Kaun" (75.1-76.4), and the music adds 1.5-2 dB in
  the gaps (it rises in gaps, as it should). There is no pumping. Only the end is a problem (#2).
- **Mummy, "Phone rakho, so jao. Kal Diwali hai." (1693-1797).** Closed in the pauses (1726-1731, 1756-1767),
  closed on the k of "Kal" (1768), with no seam on her lit face at 2x. She holds the diya, which is the same light
  that later sits under the door. The whip down to Beta (1796-1812) is clean.
- **S5 swaps** (1447 eyes, 1559 held breath, 1613 flinch): the brows, cheek and jaw stay. The 1447 eye patch no
  longer shows a lighter skin ellipse (qa-full-v3b #1 fixed).
- **S6 rim light:** the swallow windows (2332-2346, 2491-2507) keep the blue rim. Cheek B-R is 25 vs 26.5, which you
  cannot see (qa-full-v3b #3 fixed). The N6b-door state (2356-2440) keeps the rim (`rimB.jpg`). Its head sits about
  40 px left of N6b, which reads as a drawn turn to the door. The 2441-2443 squint lands on a rise in the breath on
  the line (-25.7 dB).
- **S7:** S7c to N5g-hold now swaps on 2829, the glow's first big drop (qa-full-v3b #4 fixed). The designed digital
  silence runs 94.99-97.136 in both files. S8 starts out of it with no click (the jump at 97.1343 is 0).
- **The door shutting (1886-1910):** Mummy crouches and sets the diya at the gap (1890-1891). There is a punch-in
  on 1892 (the door almost shut, the lit diya at the gap) and a punch-out on 1904 (the door shut, a thin light line,
  the glow under the door). These are clean hard cuts, identical to v3d.
- **Every cut in S8** (2914, 2940, 3029, 3119, 3137, 3227, 3242, 3290-3296, 3323, 3349, 3380, 3397), stepped -3 to
  +8: hard cuts or crack opens/closes through black, with no uncovered strip, no double exposure and no overlay.
  The hit lands on 3349, the same frame as the face (audio -38.2 to -9.5 dB on 3349).
- **Continuity:** the phone is dark on the blanket through S5, lights on the buzz (2085), is at his ear 2235-2523,
  dims 2524-2534 and lies dark on his chest from 2535. The S8 bed (2914) has the phone lying dark. The door is shut
  with the strip glow (the diya) from 1905 to 2829, then dark. The door edge/crack is consistent across the three
  peeks. Peek 1 far, peek 2 closer, peek 3 empty, then she is inside.
- **Hands** (full size): the B8 hand flat on the door (thumb picture-left, right hand) with the left hand on the
  lever; the S6 phone hand; Mummy's diya hand and door hand. Nothing wrong.
- **Framing:** every face and the speaker sits inside the safe zones. Beta's hair at the bottom-right corner of
  Mummy's shot (y > 1780) is a background cue only.
- **Hard music stops in MORE:** 51.94 (on the held breath / the shadow stopping) and 108.06 (on the cut to the empty
  corridor). Both are story turns.

## Say-see (range B)

| Frames | Words | On screen | Verdict |
|---|---|---|---|
| 1700-1797 | MUMMY: Phone rakho, so jao. Kal Diwali hai. | Mummy at the door, her mouth flapping | MATCH |
| 1833-1861 | BETA: Haan Mummy. | Beta in bed + mouths | MATCH (flutter #5) |
| 2247-2264 | BETA: [gulps] Hello...? | N6b + mouths, phone at ear | MATCH (#6) |
| 2284-2293 | BETA: Kaun? | N6b + mouths | MATCH (k not closed, #4) |
| 2407-2425 | BETA (whisper): Hello...? | N6b-door + mouths | MATCH |
| 2955-2965 | BETA (whisper): Kaun...? | B8 + mouths-B8b-fear, push in | MATCH |
| 3008-3017 | BETA (whisper): ...Kaun...? | B8 + mouths, closed to the cut | MATCH |

## SFX on picture (range B)

| Cue | Audio | Picture | Offset |
|---|---|---|---|
| hit | 3349 | her face, 3349 | 0 |
| peek 1 open | 3030-3031 | the crack opening, 3030 | 0 to +1 |
| phone drop | about 2535 | phone on chest, 2535 | 0 |
| glow out | 2829 | swap + glow drop, 2829 | 0 |
| bridge crickets | 1355 | fade starts, 1355 | 0 (tick, #1) |

## Scripted results (range 45-115 s)

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 153.067 s, 4592 frames.
- flicker_scan: 0 flash frames (whole reel). dropout_scan: 15 suspects in the reel. The ones in this range (2713,
  2730, 2750, 2759, 2760) are the designed slam shakes. 3429-3430 is the S9 flicker.
- blackdetect (pix_th 0.10): 45.67-46.03 (the fade), plus 56.43-59.90, 63.07-64.53, 65.77-66.63 and 67.67-68.23.
  These are dark designed shots and the beat (as in v3b).
- freezedetect n=0.003, d=1.5: none. At n=0.01 the dark S5 hold shows up, but it has a slow 2-3 px drift and the
  eye swaps, so it is not dead.
- Digital zero > 20 ms: 94.99-97.136 only (designed, approved). 112.75-113.25 is near silence (-111 dB, black at S9's
  start, carried).
- Integrated loudness over 45-115 s: less -15.7 LUFS, more -16.4 LUFS. True peak -1.7 / -1.8 dBFS.
- check_framing.py and the safe-zone sheet were not re-run. Framing has not changed vs v3d in this range (v3b: ok).
- MORE and LESS have the same picture by construction: build_full_v4.py muxes one full-v4-picture.mp4 with
  `-c:v copy` into both files.
- Not done: playing the file end to end in QuickTime by ear.

## Genuinely good (keep)

- The new Kaun flap: the k closures, the open "au" and a true closed mouth in every silence. It is the cleanest
  talking shot in the range.
- The diya push-in into the fade through black: it carries the S4 flame straight into the night.
- The hit, frame-exact on her face and the loudest moment, and the 2 s designed silence before S8.
