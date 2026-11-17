# QA fix, worker qa1: Scene 1 (S1 v11 -> v12), 2026-11-17

New files: `anim/S1/S1-motion-v12.mp4` (952 fr, 24 fps) and `S1-motion-v12-30fps.mp4` (1190 fr), same length as v11
(39.667 s). Builder `anim/S1/motion/build_motion_v12.py` (patches over v11; v11's B1-B3 hard steps kept). Plates
`anim/S1/qafix12/build_plates.py` -> `qafix12/plates/`. Audio `audio/S1/mix_s1_v12.py` ->
`S1-FINAL-space-cut3642-v12.wav` + stems `stems-S1-FINAL-space-v12/`, `stems/rain-v12.wav`.
Before/after (v11 top, v12 bottom, plus Codex plate before/after): http://localhost:8771/JOIN/qafix-all.html#qa1
(images in `anim/S1/qafix12/pairs/` and `sheets/`).

**join_s1_s5.py is already pointed at v12** (SRC s1 = S1-motion-v12 / -30fps; scene1_nomusic reads the v12 stems and
checks against S1-FINAL-space-cut3642-v12.wav; I checked that rebuild: residual -113.8 dB).

| Item | Done? | How | Proof |
|---|---|---|---|
| B7 | done | S1-07t hands flat on the thighs: Codex in-place edit of a 2:3 crop (S1-08ga as the reference), only the changed hand region pasted back (diff mask, feathered) | sheets/S1-07t-before-after.jpg, pairs/B7.jpg |
| A2 | done | +3 dB on the voice stem 0.35-2.40 (40 ms ramps), same limiter chain re-limits. Line 1: -19.3 -> -16.6 LUFS (this window, mix) | `mix_s1_v12.py --null`: everything after 3.0 s sample-exact vs cut3642 with A5 off |
| S1 | done | shot 2 > 3 hard cut, shot 3 from f93 (3.875) | pairs/S1.jpg |
| S2 | done | 04ea > 04en hard swap at f352 (14.667) | pairs/S2.jpg |
| S3 | done | S1-05ta plate extended 174 px to the right (Codex outpaint, registered within 1 px, original pixels kept to x 925, 16 px seam); shot 8 camera 20% of the plate further right (same push). Umbrella now ends at x ~920 | sheets/S1-05ta-before-after.jpg, pairs/S3.jpg |
| S4 | done | "keep his feet in plate b": his legs and flip-flops added to S1-05jb (Codex edit, ja as reference, only the legs pasted) and the same paste on the settle drawings jc2/jd2; no ground rings over his legs. Her boot steps in beside his feet; nothing blends into her skirt | sheets/S1-05jb-before-after.jpg, pairs/S4.jpg |
| S5 | done | 05pb > 05pc hard swap at f512 (21.333, on 'her gone' 21.32) | pairs/S5.jpg |
| S6 | done | release shown: S1-06a now holds the fist (S1-06af, Codex hand-only edit with 05pc's fist as ref), the fist loosens (S1-06ah) 3 fr from f544 as his eyes drop, then S1-06b at f547 as v11 | pairs/S6.jpg |
| S7 | done | shot 11 > 12 hard cut, shot 12 from f566 (23.583) | pairs/S7.jpg |
| S8 | done | the amber bead wiped (cryface's own wipe) and a clear drop painted on S1-08ga/gb/gh: skin seen through a lens, dark rim, white highlight, light caustic, contact shadow; the falling drop is clear too; the landing splash squashes the clear drop | pairs/S8.jpg (checked at 1:1) |
| N1 | done | S1-08gh, half-curled fingers starting to dig into the shorts (Codex edit of 08ga with 08gb as ref), 30.667-30.75 (2 fr at 24, 3 at 30), then gb at 30.75 as before | sheets/S1-08gh-before-after.jpg, pairs/N1.jpg |
| N2 | S2 side (qa23) | S1 needs nothing: it pushes in at a steady 5.5%/s to the cut. Note with the numbers for qa23: `JOIN/QAFIX-N2-NOTE-qa1-to-qa23.md` | |
| A5 | done | -2 dB high shelf at 8 kHz (Q 0.707) on both rain stems (space rain and main rain), so the whole rain bed | mix_s1_v12.py |

Checks: frame counts and durations equal v11 (952 / 1190, 39.667 s); hands of every edit looked at at full size;
all hard steps confirmed in the decoded v12 file (pairs/*.jpg come from the mp4s). Splice note: most of v11's GOPs held
one of the fixes, so they were re-encoded (x264 crf 8 from v11's own decode: mean diff 0.4-0.6 / 255 on unchanged
frames, not visible); GOP 153-310 (24 fps) and 191-388, 1142-1190 (30 fps) are v11's bytes. Audio is the new v12 mix
(AAC 192k); nothing else in the audio changed (null test above).
Codex: 6 images (5 edits + 1 outpaint), weekly limit 48%. Heavy media (plates, art, frames-24/30 in
`anim/S1/motion/work/v12/`) is local only, not for git.
