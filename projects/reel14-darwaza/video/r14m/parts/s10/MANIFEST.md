# r14m package s10 (scene 10): MANIFEST

Master: `video/r14/darwaza-r14l.mp4` (untouched). Five replacement clips keyed to r14l frame numbers, half-open ranges [a,b).
No length change: every clip has exactly b-a frames. Audio: unchanged in every range (no audio edit).

## Encode (all clips)

FFV1 level 3 in Matroska, 1080x1920, 30/1 fps, yuv420p, no colour tags (r14l has color_range/space/transfer/primaries all
unknown, so none are written here either). RGB to YUV through ffmpeg's default swscale path, same as r14l: an untouched
frame (3584) decoded from the clip is 0.82 mean abs from the decoded r14l frame, signed shift under 0.05.

| r14l frames | time | clip | frames | shot | what changed |
|---|---|---|---|---|---|
| [2917, 2962) | 1:37.23 to 1:38.73 | `s10-r14m-2917-2962.mkv` | 45 | s10-3 bell | M4: whole frame redrawn (Codex, `art/raw/bell.png`): the bell switch is now on the door's RIGHT, on the wall; his arm re-angled, forefinger pressing it at chest height. Not flopped. His head is the old locked head pasted back (feather 12 px), so face and hair are unchanged. Blink at k166 to 169 kept (old blink drawing, masked on the new plate). |
| [3443, 3584) | 1:54.77 to 1:59.47 | `s10-r14m-3443-3584.mkv` | 141 | s10-11 doorway two-shot | M5 shoes: scene 8's dusty child pair at 0.62 of her sandal length, same floor spot, light matched (`build/shoes.py`, `shoe_s11.npz`). Life: her eyes open from 3467 (was 4.3 s of closed crescent eyes, QA S7), her blink 3518 to 3520 on the pause after "Mera Beta?", his blink 3548 to 3551, his free hand goes to the trolley handle 3524 to 3527 (two in-betweens: hand1 3524 to 3526, hand2 holds from 3527). |
| [3584, 3732) | 1:59.47 to 2:04.40 | `s10-r14m-3584-3732.mkv` | 148 | s10-12 close | M1 to M3: one base drawing (S10-12a) for the whole line, no face-over-face dissolve, no pasted "o". Mouths re-laid on it, charted to `sound/r14/stems-r14k-voice.wav` (r14l clock): closed, mid, o, open; closed on p 3599, m 3623, b 3631 and on the stem's consonant dips (3603-04, 3622, 3640, 3648-50, 3654-56, 3684-85, 3693, 3711-12); o on "Aur", "Mujhe", "woh"; open only on the open vowels (aap, aise, mat, bajaya, laga, aa, gaya). The laugh mouth is gone from "mat bajaya". Finger down and hand to pallu = 3 arm-only drawings on the locked plate (3662, 3664, 3666, on twos). Gaze down = features only: half lid 3668, shut 3669 to 3670, then the 12b-n features box (eyes, brows, mouth, folds) on the same head from 3671, with its own closed/mid/o/open mouths. Blink 3611 to 3614 on the gap after "ghanti". Mouth layers clamped above the jaw line (no chin doubling). |
| [3768, 3870) | 2:05.60 to 2:09.00 | `s10-r14m-3768-3870.mkv` | 102 | s10-14 bow | M5 shoes (`shoe_s14.npz`). Bow ease in: the shot used to open on him already kneeling (judges: "pops in"). Now it opens on a cut on the action: crouching 3768 to 3770 (`art/raw/sink1.png`), half kneel 3771 to 3772 (`sink2.png`), then the existing kneel and bow drawings from 3773 exactly as before. Her side of the frame untouched (mask kept clear of her saree and feet). |
| [4093, 4243) | 2:16.43 to 2:21.43 | `s10-r14m-4093-4243.mkv` | 150 | s10-17 last picture | M5 shoes (`shoe_s17.npz`). His sobs move: shoulders heave on fours (`art/raw/heave17.png`: shoulders up, head lower), 4 frames at each of 4105, 4113, 4121 (sob burst), then slower 4141, 4163, 4185, 4207. One solid mask over his head, scarf and back. Full length kept; fade to black unchanged. Her eyes already look out at the lane in this shot: unchanged. |

Frames just outside every range (2905-2916, 2962-2974, 3436-3442, 3732-3767, 3870-3877, 4085-4092) rendered with the
package installed match r14l at codec level (mean 1.9 to 3.1), so nothing leaks past the clip edges.

## NEEDS HIS YES (new key frames with a new body pose)

1. `art/raw/bell.png`: s10-3 bell, whole-frame redraw, arm re-angled (head locked from the old drawing).
2. `art/raw/sink1.png`, `art/raw/sink2.png`: s10-14 crouch and half kneel before the bow.
3. `art/raw/heave17.png`: s10-17 heave drawing (shoulders up, head lower).
4. `art/raw/hand11-1.png`, `art/raw/hand11-2.png`: s10-11 his hand moving to the trolley handle.

Small frames (feature-only, my full-size check passed): mouths `m12a-mid`, `m12b-mid`; eyes `e12a-half`, `e12a-shut`,
`e11-open`, `e11-him-blink`; shoe clean plates `shoe11/14/17`.

## Step 0 (re-render unchanged, compare with r14l frames)

| range | mean abs vs r14l | result |
|---|---|---|
| [3443, 3584) | 2.36 | reproduced |
| [3584, 3732) | 2.20 | reproduced |
| [3768, 3870) | 2.37 | reproduced |
| [4093, 4243) | 2.16 | reproduced |
| [2917, 2962) | 4.55 raw | NOT bit-level: the chain renders s10-3 a uniform 3 to 4.5 levels brighter than r14l (BGR median -3.96, -3.16, -4.47); build_r13 alone already does not reproduce r13's s10-3, no source changed since, cause unknown. After a constant RGB offset (-4.47, -3.16, -3.96) the diff is 2.25 to 2.57, codec level, edge-only diff maps, phase shift 0. The offset is applied to every frame of this clip (`BELL_OFFSET` in `build/render_l.py`). |

Diff maps were edge-only (codec) in every range, no structural difference.

## Rebuild

`build/` holds everything: `render_l.py <outdir> <a> <b> --fix` (r14l chain plus `s10fix.py`), `fmap.py` (r14l to chain
frame map), `chain.py`, `shoes.py` (shoe layers; needs plate dumps from `dump.py`, results kept as `shoe_*.npz`),
`words.py` (whisper word times), `facestrip.py`, `ba.py`, `decode.sh`. Art: `art/in` (Codex inputs), `art/raw` (Codex
outputs), `art/jobs-b1.json`, `art/jobs-b2.json`. Two frames re-rendered from `build/` matched the delivered frames bit
for bit. Not used: `art/raw/m12a-half.png`, `m12b-half.png` (read as wide as the open mouth; kept the four-state set).
