# Scene 1 wave 1 assembly (0 to 73.5 s)

Output: `render/s1-wave1.mp4` (1920x1080, 24 fps, 1764 frames, H.264 High crf 14, AAC 256k 48 kHz stereo).
Re-run after any clip is replaced: `python3 video/s1-prod/assemble.py` (builds, then checks; `--check` only checks).
The check writes `video/s1-prod/assembly-check.json`. Built 2026-11-13 from the clips in `render/cuts` at 13:11.

## How it is joined

- Start frame of each cut = floor(New start x 24). With that rule all 22 clips and the S1-06 pilot (first 108 f) are
  used at their own length: nothing trimmed, no frame held inside a moving shot.
- Hard cuts everywhere except the three dissolves. The clips have no handles, so each dissolve runs over the first
  12 f of the incoming cut on top of the HELD last frame of the outgoing cut (S1-13, S1-14, S1-20). The incoming cut
  still starts on its New start frame. If a dissolve should have real motion under it, the outgoing clip needs 12 more
  frames; the script will then use them without a change.
- S1-23/24: the 12 f fade to black is already baked in the clip (the script detects this and adds none; if a new clip
  ends bright, the script fades it). Black from 70.42 s to 73.5 s.
- Sound: `s1-mix-v3.wav` 0 to 73.5 s, untouched, 1 s fade out at the end only.

## Cut starts (plan, measured in the render)

| Cut | Plan s | Plan frame | Measured frame | Measured s | In |
|---|---|---|---|---|---|
| S1-01 | 0.0 | 0 | 0 | 0.000 | hard |
| S1-02 | 3.0 | 72 | 72 | 3.000 | hard |
| S1-03 | 6.5 | 156 | 156 | 6.500 | hard |
| S1-04 | 10.5 | 252 | 252 | 10.500 | hard |
| S1-05 | 14.0 | 336 | 336 | 14.000 | hard |
| S1-06 | 16.5 | 396 | 396 | 16.500 | hard |
| S1-08 | 21.0 | 504 | 504 | 21.000 | hard |
| S1-09 | 23.0 | 552 | 552 | 23.000 | hard |
| S1-10 | 25.6 | 614 | 614 | 25.583 | hard |
| S1-11 | 31.1 | 746 | 746 | 31.083 | hard |
| S1-12 | 33.6 | 806 | 806 | 33.583 | hard |
| S1-13 | 36.6 | 878 | 878 | 36.583 | hard |
| S1-14 | 40.6 | 974 | 974 | 40.583 | dissolve 12 f |
| S1-15 | 43.1 | 1034 | 1034 | 43.083 | dissolve 12 f |
| S1-16 | 45.6 | 1094 | 1094 | 45.583 | hard |
| S1-17 | 48.1 | 1154 | 1154 | 48.083 | hard |
| S1-18a | 52.6 | 1262 | 1262 | 52.583 | hard |
| S1-18b | 54.6 | 1310 | 1310 | 54.583 | hard |
| S1-19 | 56.2 | 1348 | 1348 | 56.167 | hard |
| S1-20 | 59.4 | 1425 | 1425 | 59.375 | hard |
| S1-21 | 60.9 | 1461 | 1461 | 60.875 | dissolve 12 f |
| S1-22 | 63.9 | 1533 | 1533 | 63.875 | hard |
| S1-23/24 | 65.9 | 1581 | 1581 | 65.875 | hard |
| S1-25 black | 70.5 | 1692 | 1690 | 70.417 | baked fade, from 1680 |

Every cut is on its plan frame (largest gap to the plan in seconds: 0.033 s, under one frame, from the 0.1 s grid).

## Checks (reel-qa, scripted and frames)

- Black: only 70.375 to the end (blackdetect). None before the fade.
- Frozen: none before the black (freezedetect 1.0 s, and no run of 8 identical frames). The three held tails sit under
  a dissolve and never show as a still.
- Flash frames: 0 of 1764 (`flicker_scan.py`).
- Brightness: no jump inside a shot except two drawn changes (6.00 s, the sink in S1-02; 69.96 s, the fade starting).
  Steps at cuts all come from the shot itself (close-up of the cream saree in S1-09 is the brightest, the FACE-N
  shots the darkest); no cut looks graded differently from its neighbours on the same camera.
- Sound: integrated -19.7 LUFS for this excerpt (the full 132 s mix is -16.5), LRA 5.8, true peak -1.4 dBFS. No
  silence over 1 s under -45 dB: the crickets carry through the black. The night is quiet by design; not changed here.
- Not done: nobody has played it end to end in a player. It is a full re-encode (not a stream copy) and every frame
  was decoded for the checks.

## The 8 key hits (sound from `s1-mix-v3-cues-measured.txt`, picture measured in the render)

| Hit | Sound | Picture | Offset |
|---|---|---|---|
| Door: latch, then swing | clack 0.82, creak from 0.87 | door starts to move at frame 22, 0.92 | in order, 1 f |
| Plate 1 down | 7.40 | last drawing lands frame 176, 7.33 | sound 1.6 f late, ok |
| Plate 2 down | 9.41 | last drawing lands frame 225, 9.38 | 1 f, ok |
| Far bark, her eyes | heard 27.08 | eyes snap at frame 653, 27.21 | bark 3 f before the eyes, as planned |
| Near bark (dog) | 34.20 | mouth opens frame 820, 34.17 | 1 f, ok |
| Bolt | clack 60.10 | crack of light gone by frame 1443 to 1444, 60.15 | 1 f, ok |
| Hand on the rim | tick 67.60 | fingers reach the rim frame 1622, 67.58 | under 1 f |
| The black | plate turn 71.20, rooster 73.0 | fade 70.00 to 70.42, black to 73.5 | sound carries, no gap |

All 8 within 2 frames. (Section 6 of the plan still says the rim tick is at 68.4; mix v3 and the picture agree on 67.6.)

## Seen in the clips (not assembly, for the main session)

1. S1-02: Amma's hair is blue-violet and the blouse purple; in every other cut the hair is grey-brown and the blouse
   maroon. It shows at both cuts around it (3.0 and 6.5 s). S1-18a has a lighter version of the same cast.
2. S1-17 to S1-19: she carries her plate in through the door; in S1-19 she closes the door with no plate in view
   (reads fine if she put it down inside, flag only).

# Wave 2: the whole Scene 1 (0 to 132.2 s), built 2026-11-14

Output `render/s1-wave2.mp4` (1920x1080, 24 fps, 3172 frames, H.264 High crf 14 preset medium, AAC 256k). Script:
`python3 video/s1-prod/assemble_wave2.py` (build + check; `--check` only checks). Report: `assembly-check-wave2.json`.
Wave 1 script and `s1-wave1.mp4` are untouched. Rules as wave 1 (start frame = floor(New start x 24), hard cuts, dissolves
into S1-14/15/21 over held tails), plus: S1-25 is a generated black (72 f), S1-26 gets a 12 f fade up (not baked in the clip).

**Re-run in about 2 minutes** after S1-35 or S1-39 changes: put `render/cuts/S1-35.mp4` (48 f) in place, run the script. A cut file
that exists replaces its placeholder by itself; a missing one with no placeholder stops the script.

## Sources
- S1-38 = frames 0 to 107 and S1-40 = frames 108 to 265 of `render/pilot-s1-38-40.mp4` (the no-wind one; the `-gusts` file is not used).
- S1-42 = `render/pilot-s1-42.mp4` (216 f, fades to black under the title inside the clip). S1-06 = `pilot-s1-06.mp4` as in wave 1.
- S1-29 = `render/cuts/S1-29.mp4` (the approved door). No `-r*`, `-A/-B/-C`, `-modal`, `-armA`, `-twostep` file is read.
- **Placeholder: S1-35 only** (2376 to 2423 f, 99.0 to 101.0 s): the animatic v2 segment at old 101.5 s, 48 f (it moves, not black).
  **S1-39 was in `render/cuts` (72 f, 14 Nov 00:17) so it is the real clip**, not a placeholder; a `.hf-transaction` folder next
  to it suggests an upload was open: re-run once the file is final.

## Sound
`media/sound/s1/s1-mix-v4.wav` = v3 with one change: the S1-29 latch cue moved so the clack lands at 80.54 s (was 81.05).
Done properly in the build, not a local edit: `cues-v4.json` (copy of v3, cue `at` 80.76 to 80.25, stems to `stems-v4`), full rebuild by
`build_s1.py cues-v4.json` (22 s). Same loudness target (no loudnorm): -16.5 LUFS, LRA 9.1, same as v3. Samples differ from v3 only
between 80.25 and 81.56 s. The door creak cue (81.10 s) was NOT moved (asked for the latch only); the door now starts at f3 = 80.625 s,
so the creak is about 0.5 s after the swing starts: probably move it to about 80.65 next.

## Checks (all on the final file)
- Every one of 40 cuts starts on its plan frame (measured offset 0 f; frame-match diff 0.05 to 0.25); S1-25 black 72 of 72 f.
- Length 132.200 s, 3172 frames (the plan text says 3173: 132.2 x 24 = 3172.8, floored). Audio 132.2 s.
- Black: only 70.42 to 73.54 s (blackdetect: the baked fade starts 70.0, S1-26 fade up ends 74.0). Frozen: none (freezedetect 1 s and
  no 8-frame identical run), apart from the same black. S1-42 ends on black (last frame luma 1.2).
- Loudness of the file: -16.6 LUFS integrated, LRA 9.2.
- Brightness jumps away from planned cuts: 6.00 s (the sink in S1-02, as in wave 1) and 74.00 s (end of the planned fade up). Nothing else.
- Not done: no one has played it end to end; no key-hit sync re-measure for 73.5 s onward (only the latch moved, by design).

## Wave 2 update: door creak moved (2026-11-14)
S1-29 creak cue in `cues-v4.json` 81.10 to 80.65 (same way as the latch: cue edit, full rebuild of `s1-mix-v4.wav`), then
`assemble_wave2.py` re-run: no problems, S1-35 still the placeholder (`render/cuts/S1-35.mp4` not there yet). The mix is
v4 with latch 80.54 and creak from 80.65; the "creak not moved" line above is superseded.

## Wave 2 re-assembly with the real S1-35 (2026-11-14)
`render/cuts/S1-35.mp4` (48 f, 1920x1080) replaced the placeholder: no placeholders left. All 40 cuts on their plan frame
(S1-35 at 2376 = 99.0 s, S1-36 at 2424), 3172 f = 132.2 s, no black outside S1-25, no frozen run, problems none.
The check lists S1-35 frames 2392 to 2423 as "jumps" only because the wheel crosses with the camera panning (frame diff 12 to 30,
luma steps under 2.5, no cut): fast planned motion, not a defect.
