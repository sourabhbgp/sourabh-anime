# r14m package s6: scene 6 echo re-cut (R14M-S6-BRIEF.md)

Master clock: `video/r14/darwaza-r14l.mp4` (30 fps). Pick: **version a**. Version b is the no-audio-edit fallback.

## Version a (PICK): replace r14l [1635, 1720) (85 frames) with `s6-a.mkv` (73 frames): **-12 frames (-0.40 s)**
- Clip: `s6-a.mkv`, 73 frames, FFV1 level 3, 1080x1920, 30 fps, yuv420p, colour tags unset (as r14l). r14l [1720, end)
  follows it directly, so every later r14l frame moves 12 frames earlier.
- Audio edit (integrator): delete r14l audio [1708, 1720) = 56.9333-57.3333 s = samples [2732800, 2752000) at 48 kHz,
  with a 30 ms equal-power crossfade centred on the join (cos/sin over 1440 samples, as `make_s6.py audio("a")`).
  Do the same cut on every stem (`sound/r14/stems-r14k-{scene,music,voice}.wav`) and the mix. What is removed: room
  tone and the muffled bell after her cry (voice silent, except a -48 dB 1-frame blip at 1719; music silent, -180 dB).
  Kept whole: the ring at 1633, "aa rahi hoon" 1639-1665, slap 1659, catch 1665, the thud 1680, her cry 1693-1707.
  Checked on `preview-a.mp4`: the audio before the join is identical to r14l and the audio after it is identical to
  r14l shifted 12 frames. The join adds no click: the biggest sample step nearby is the boys' own sound 69 ms into
  their shot, and r14l has it too.

## Version b: replace r14l [1635, 1720) with `s6-b.mkv` (85 frames, same length). Audio: unchanged
Same picture as a (frames 1635-1707 are identical, decoded). The impact framing then holds to 1719 (1.33 s,
push only, 0.4 s of it after her cry has ended).

## What changed (both versions, r14l frame numbers)
| Frames | r14l (the hook replayed) | New |
|---|---|---|
| 1635-1647 | H1c, her face rising (hook 11-16, same framing) | OUTSIDE: S1-H7a, the red boy's finger holding the bell, tight (z 1.30-1.36). The ring started 2 frames before the cut; "aa rahi hoon" starts here off screen. Colour matched to r14l's own insert at 1797 (fit `ins-grade.json`, 1.8 residual) |
| 1648-1670 | H3 feet (hook 17-37, same framing) | Her feet much closer (z 1.55-1.62): H3a 1648, H3b 1657 (slap 1659), H3c-cm 1664 (toe under the runner, catch 1665). Same drawing-to-sound offsets as r14l |
| 1671-1679 | F1 > F12 > F2, wide (hook 38-46) | The part of the fall the hook never showed: F2 1671, **F3** 1674, **F4** 1677 (approved hook in-betweens, not in the short hook). The camera crash-zooms down with her head (z 1.45 > 1.80, accelerating), 1679 smeared along the move |
| 1680-(1707/1719) | H5 forehead (hook 47-62), then H9F floor face (hook 95-118) | ON the thud (1680, unchanged): the camera arrives on F4 (her pained face at the floor, both hands slammed down), the hook's decaying jolt, slow push while she cries. No H5, no H9F: no drawing is shown in the hook's framing or order |

Look: r14c's Lab-L levels per hook shot (id 01 feet, 02 fall), as the echo had them. Views go through the reel's own
hook module (render_r14c > r13 > r8 > build_short_r3). No mouth or lip sync in any new frame (her lines are off
screen or under the fall). No new art; nothing NEEDS HIS YES.

Files: `render_s6.py` (PNG frames), `make_s6.py` (clips, previews), `ins-grade.json`, `before-after.png`,
`preview-a.mp4` / `preview-b.mp4` / `preview-r14l.mp4` (r14l 1590-1830 with sound, for review only).

## Step 0 (baseline): PASS
`render_r14c.py` re-rendered r14b [2143, 2228) (= r14l [1635, 1720)) unchanged from sources. Mean abs diff vs r14l
frames: 1.9-2.3 for H1, H3, H4 and H5, 2.9 for H9F (r14k re-encoded that GOP once more). p99.9 is 16-27 throughout,
with no structural difference. The new frames use the same module, drawings and levels. Clip vs its PNGs: max mean
diff 1.75 (yuv420p).
