# r14j: `video/r14/darwaza-r14j.mp4` (= `~/Desktop/darwaza-r14j.mp4`), 2:18.60 (138.600 s, 4158 frames; r14i 2:32.67): ONE candidate, nothing approved by him yet
1. **Length 2:18.6**, 14.07 s (422 frames) shorter than r14i. Still 3.6 s over his 2:15 ceiling: every cut on the list is in; nothing else was cut.
2. Seconds per cut: S6 hook echo 2.83; S7 the two lines after "Beta...?" 3.77; S8 polish 3.40; S5 next-evening wide 0.97 (3.0 > 2.0 s, whole age change kept); S10 opening wide 0.87; S9 corridor 0.83 (1.8 > 1.0 s); S10 bell 0.50; S8 her alone at the gate 0.50; S10 switch 0.40.
3. **S8 shoes: LIFT cuts straight to SET** (r14j 1:04.20). No pop to fall back from: the two are different places (trunk, door) and SET opens on the same hooked-finger grip setting the pair down, so it reads as one action cut. r14g's old beat not used.
4. S7: "Beta...?" stays on the wide; 0.4 s of the wide after it, then her close from the frame where her mouth has shut (1.3 s, the original eye-close smile), then the time dissolve. 1.7 s on her before the dissolve. The gate exchange ("Suno! Mera Beta nahi dikha?", "Pagal Dadi!") is untouched.
5. Scene 6 now opens on the boys. The fall is heard: the hook's own thud, through the shut door (low-passed, about level with their laughter), 0.1 s into the boys' shot. Her "aa rahi hoon" and her cry left with the echo, so the boys' "Aa rahi hai! Bhaag!" now follows the thud, not her call.
6. Proof (`SPLICE-r14j-cut.md`, PASS): outside the 7 GOPs a cut runs through, 0 packets and 0 decoded frames differ; no frame altered. Sound: r14i's own samples (shifted) everywhere except 24.7 s of join windows; voice never retimed or stretched. Whisper: all 27 remaining lines 0.97 to 1.00 vs r14i; only the echo's two and S7's two are gone. -13.9 LUFS, -1.8 dBTP.
7. Score: rejoined at 4 pitch-matched points, never on an attack (52.1 A into A, 66.7 E into E, 74.4 A into A, 124.0 in the held chord after the pulse's last note). The other removals sit where the score is silent. The bell ring is spliced inside itself at a spectral match, so her rising still starts on the ring.
8. **Found and fixed:** after r14i 1:52.6 the r14i stems ran 1.9 s late against the r14i mix and picture: r14g's cut never reached the stems. `mix_r14j.py` applies that cut first. `stems-r14j-*` are correct and are the master stems for any next splice.
9. Reads weak: scene 8 has no face of her before the gate now (her lost look first shows there). The corridor (1.0 s) cuts hard to the porch with no sound lead-in. The bow wide starts 0.4 s sooner after the switch. No blind QA score yet.
10. LOOK FIRST (r14j times): 0:54.5 (boys + thud, no echo), 0:58.6-1:04.3 ("Beta...?", the hold, LIFT > SET), 1:13.6 (her alone, shorter), 1:33.4 (corridor > switch), 1:35.6-1:36.0 (bell > her rising), 2:02.8 (switch > bow), 0:52.1-0:54.5 (the shorter age-change wide).

Cut strip (6 frames before to 12 after each new cut): `reviews/r14/r14j-cuts.png`.

## Cuts (r14i frames; r14j cut frame and time)
| # | What | r14i frames removed | r14j cut |
|---|---|---|---|
| C1 | S5 next-evening wide, head (before the age change) | 1575-1591 | f1575, 0:52.50 |
| C2 | S5 wide tail (after the change) + S6 hook echo inside | 1652-1748 | f1635, 0:54.50 |
| C3 | S7 close under "Abhi toh daanta bhi nahi... ungli kyun hata li?" | 1947-2059 | f1833, 1:01.10 |
| C4 | S8 polish, whole (with its soft cut into SET) | 2153-2254 | f1926, 1:04.20 |
| C5 | S8 her alone at the gate, head | 2538-2552 | f2209, 1:13.63 |
| C6 | S9 corridor tail + S10 opening wide | 3146-3196 | f2802, 1:33.40 |
| C7 | S10 him at the bell, tail | 3272-3286 | f2877, 1:35.90 |
| C8 | S10 switch, tail (button alone) | 4093-4104 | f3683, 2:02.77 |

## Files
- Picture: `video/r14/cut_r14j.py` (stream copy + 7 re-encoded GOPs; part lengths pinned in the concat list so no timestamp drifts), `video/r14/verify_r14j.py` (proof, strip, `SPLICE-r14j-cut.md`).
- Sound: `sound/r14/mix_r14j.py` > `reel-r14j.wav`, `reel-r14j.json` (every join, level, pitch), stems `stems-r14j-{scene,music,voice}.wav`. `sound/r14/whisper_r14j.py` > `whisper-r14j.json`.
- Scratch renders deleted (`video/r14/work/cut-r14j/`). r14i untouched.
