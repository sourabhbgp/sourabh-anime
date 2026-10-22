# QA: out/v5/p4-draft-1.mp4 (reel 72.983 to 90.873, S7 "Agli Diwali" + S8 narrator)

Reviewer: independent QA (reel-qa skill), 2026-10-22. Sources: SCENES-v5.md, STORYBOARD-v5.md, ART-MAP.md v5,
video/compositions/v5-p4.html, media/sfx/v5/timeline.json. Part time t = reel time - 72.983.

## 1. Verdict: PASS (0 critical, 1 major, 5 minor)

## 2. Issues

| # | Part t (reel) | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 7.8 to 16.7 (80.8 to 89.7), worst 10.5 to 14.3 | major | dead still under speech | S8 dims E' to about 12 % luma (mean luma 12/255) and drifts 1.00 to 1.03 over 10.9 s; the motes and the ray are dimmed with it. Measured change is 0.05 grey levels per frame; freezedetect flags 10.53 to 14.33 (the narrator's question) and 12.53 to 14.33. On a phone it reads as a black card with one static "Share" pill for about 5 s. The storyboard designs the drift, but at this brightness it is invisible. | Keep the dim but lift it to about 25 to 30 % (dim layer opacity 0.84 to about 0.68) so the bag and the drift read, and give the motes their own layer ABOVE the dim (opacity 0.3 to 0.5) so a few specks keep moving. Do not add pops or new pills. |
| 2 | 2.5 to 3.3 (75.5 to 76.3) | minor | framing / safe zone | At the end of the S7 push the grey bag sits at frame x about 40 to 140, y about 1260 to 1390: half inside the 60 px side margin and small (about 100 px). It reads (the cut to E' then names it), but the push ends just short of it. | Push one step further left if the 4x image allows (W1 L about -110), or accept: E' carries the payoff. |
| 3 | 0.00 to 0.05 (72.983 to 73.03) | minor | overlay | Frame 0 shows the leaf reading "Diwali 2026" (on the hard cut out of black), turning to "Agli Diwali" from 73.033 to 73.43. Intended ("turns one last time"); "Agli Diwali" is then readable 2.3 s (73.43 to 75.70) and gone before the cut. | None needed. |
| 4 | 3.3 to 7.0 (76.3 to 80.0) | minor | light rule | E' still shows a crisp sun-dapple pattern on the earth (graded grey), while the rule asks S7 for flat cold grey daylight, no glow. The ray breathing is fine. | Optional: lower the dapple contrast on E' (local tone curve on the earth band only, whole-area, not a warp). |
| 5 | 14.2 to 14.8 (87.2 to 87.8) | minor | sound | Narrator pause between the question and "Comment karo" falls to -69 dBFS (no bed); S8 is designed "narrator alone, dry", so accepted, but the skill prefers no near-digital silence inside a line. | Optional: a room tone at about -60 dBFS under S8 only. |
| 6 | 2.5 (75.5) | minor | continuity | CF-7's bag is a small flat sack behind the charpai's left foot; E' shows a round bundle with the tiffin lid under the frame, left of a leg. Geography agrees (left of the leg, under the leaning frame), shape differs a little. Not a break. | None. |

No continuity breaks: no Nani, no diyas; shawl on the charpai's UPPER rail, stick on the wall left of the door, her sack
folded at her spot, bag grey with dust and knotted in both CF-7 and E'. E' matches E's angle (leg at picture-right, bag
under the leaning frame).

## 3. Say-see table

| Reel time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 81.15 to 83.03 | Narrator: Ghar ke family group mein share karo. | E' dimmed; "Share" pill fades in 81.99, fully on 82.40, "share" at 82.50 | MATCH |
| 83.65 to 87.21 | Aapne apne bado ko aakhri baar khud phone kab kiya tha? | E' dimmed, "Share" only | MATCH (but issue 1: picture reads still) |
| 87.78 to 88.35 | Comment karo, | "Comment" pill fully on 87.65 | MATCH |
| 88.76 to 89.61 | aur follow karo. | "Follow" pill fully on 88.92, "follow" at 89.05 | MATCH |

No on-screen speakers, no lip flap in this part (narrator is voice-over by design).

## SFX table

| Cue | Reel time | Visual event | Offset |
|---|---|---|---|
| paper tick | 73.033 | leaf turn starts 73.033 | 0 |
| dove (far, once) | 74.383 | off-screen | n/a |
| M3 piano note 2 | 76.66 | hard cut to E' at 76.30 (0.36 s before, as designed) | as designed |
| music tail out | 80.703 | dim complete about 80.78 | ok |

## Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 17.900 s (S7 + S8 = 17.890): ok.
- blackdetect: none (the S8 dim stays above the threshold; the reel's true black is in p3).
- freezedetect (n 0.003, 1.5 s): 4.17 to 7.03 (E' locked hold; motes and ray breathe, mean diff 0.3/frame, ok as a
  designed hold under music, no speech), 10.53 to 14.33 (issue 1), 16.37 to end (designed end hold in digital zero).
- flicker_scan: 537 frames, 0 flash. dropout_scan: 0 suspect frames.
- Loudness (slice): -14.9 LUFS integrated, true peak -2.5 dBTP. silencedetect: 16.73 to 17.90 (reel 89.72 to 90.87),
  the designed digital zero; also digital zero 7.70 to 8.1 (80.70 to 81.1) before the narrator, as the timeline says.
- check_framing: ok. S7 push 1.00 to 1.06, S8 drift 1.00 to 1.03 (both under 1.10).
- Cut at 3.317 (76.30): clean hard cut CF-7 to E', following the push's aim; no strip or double exposure.
- Pills: inside x 60 to 940, y 1150 to 1442; white on dark, no pop, 12-frame fades; spelled right.

## 4. Genuinely good (do not break)

- Cold grey day after the black is the right sting; the empty sack, folded shawl and stick say "she is gone" without a word.
- The leaf's last turn to "Agli Diwali" with the same paper tick; held long enough to read.
- The push finds the bag, then the cut to E' rhymes with 2019's insert. Pills land on their words and stay quiet.
- The end on digital zero.
