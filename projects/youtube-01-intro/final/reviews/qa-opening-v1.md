# QA: opening-v1.mp4 (YouTube intro opening, 16:9)

Reviewer: independent QA agent, 2026-10-28. Render `final/render/opening-v1.mp4`, timeline
`render/opening-v1-work/timeline.json`, board `board-opening/cuts.json` (S1-00 to S1-03).
Adapted for 16:9 YouTube: no Instagram safe zones, no check_framing. Hero voice is temporary (Chinku): not judged.

## 1. Verdict

**FAIL.** One continuity break (the frozen spoon is in three different places/states) and more than 3 majors.
The tech is clean (no black, frozen, flash or dropout frames; -14.3 LUFS; lip sync tight). What fails is
continuity, the hero being as frozen as the frozen world, and the acting of the S1-03 mouths.

**Watchability: 6/10.** The hook and the spoon drop pull you in, the tap and dead stop land, and the face reveal
works. After the tap it plays like a slideshow: the one person who should move never moves, and he
walks on footstep sounds while his legs stay still.

Counts: 1 critical, 6 major, 9 minor (known items included as minor).

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 6.27 to 16.07 (S1-01f, S1-02, S1-02b, S1-02d, S1-02e, S1-02f, S1-02h) | **critical** | continuity | The frozen spoon is not one object in one place. S1-01f: falling in front of the pot, below the rim, near the burner. S1-02 / S1-02b: hanging outside the pot on the left at rim height, bowl full of kheer, dripping, about 45 deg (so it went back up after the freeze). S1-02d: a huge flat, level, empty spoon bowl with no drops and no pot. S1-02e / S1-02f / S1-02h: a small spoon hanging high *above the middle of the pot* near her fingers. Frames: `render/opening-v1-work/S1-01f-last.png`, `S1-02b-first.png`, `S1-02d-first.png`, `S1-02e-first.png`, `S1-02f-first.png`. | Lock one spoon pose: just past the **front** rim, rim height, about 45 deg, bowl down with kheer and drops, as in S1-02b. Redraw S1-01f so it ends there (or move the S1-02b/POV spoon down to S1-01f's spot). Redraw S1-02d's foreground spoon tilted with kheer and drops and a soft pot rim beside it. Repaint the spoon in S1-02e/f/h to hang outside the front rim, below her open hand, not above the pot's middle. |
| 2 | 6.87 to 7.87 (S1-02) | major | hide face | Behind the fingertip his jaw, cheek and a shadowed eye area are visible on the right of the finger (`scratchpad` crop; also `S1-02-first.png` around x 1150 to 1300, y 350 to 650). Rule: hide the face by framing, never a shadowed face. | Widen the finger or move the head so the finger fully covers the face (or tilt the head down so only hair shows). Re-check at 2x. |
| 3 | 6.87 (S1-02 start) | major | sync / action | The board's key event "a fingertip comes straight at the lens and touches the glass" is not shown: the cut opens on a finger already touching, so the tap is a cut, not an action. | Add 4 to 6 frames before the touch: finger smaller and farther, scaling up fast into the touch (a zoom of the finger layer only over a static plate), ripple and tap sound on the contact frame. Or open S1-02 6 frames earlier with a fast push in. |
| 4 | 12.07 to 13.87 (S1-02e) and 19.07 to 20.57 (S1-02i) | major | everything moves / SFX cause | He "walks" in a still pose: three footsteps per shot while his legs never move; the pan moves him and the room together. In a frozen world he is the only thing that should move, and here he is as still as everything else. | Two or three drawn stride poses per walk shot, swapped on the footsteps (no warps), or hold one pose and cut to only one footstep. At least let the figure travel across the frame against the plate (separate layer) while the camera pans more slowly. |
| 5 | 22.57 to 29.23 (S1-03) | major | acting / lip flap | The closed mouth is the embarrassed smile, but all three open mouths are wide downturned grimaces with bared teeth. On every word his face flips from a smile to alarm (`render/opening-v1-work/S1-03-mouth-strip.png`; frames at 23.2, 23.6, 24.6). | Redraw the open mouths so they keep the smile: corners up, small to medium openings, as part of an embarrassed grin. Keep the current closed mouth. |
| 6 | 22.57 to 29.23 (S1-03) | major | dead still / pacing | One panel carries 6.7 s and his whole 6 s line. Only the slow push and the mouth move: the hand behind his head, his eyes and his body stay fixed. The skill limit is about 4 s of lines per panel. | Split at the "Haan... yeh main hi hoon." / "Chehra naya hai, banda wahi." pause (file 3.07 to 3.70 s, render about 25.94 to 26.57): second panel a closer framing or a new pose (hand drops, he looks at the camera or points at OLDBOY). At least add a blink and a hand rub cycle. |
| 7 | 22.57 to 29.23 (S1-03) | major | character continuity | His left eye (picture-right) has a pale grey/silver iris. In S1-02h it is brown. The gold eye (picture-left) reads amber-brown at this size, so gold vs brown is barely visible. | Recolour the picture-right iris to S1-02h's brown and push the picture-left iris to the S1-02h gold (`tools/eye_gold.py`). Do it on the base and all four mouth composites. |
| 8 | 16.07 to 17.07 (S1-02g) | minor (known) | grade | Eye close-up fully in colour, including Mummy's reflection. | Grade the reflection grey per the frozen-world rule. |
| 9 | 4.27 to 6.87 | minor (known) | grade | Spoon close-ups more saturated than the hook. | Match the hook's saturation and warmth. |
| 10 | 4.27 to 6.87 | minor (known, partly) | art | The board wants steam rising. There *is* faint steam in all four close-ups, but it is faint and does not move (still plates). | Optional: a slow drifting steam layer, so the frozen steam in S1-02b reads as "stopped". |
| 11 | 5.27 to 6.27 | minor (known) | art | Two of the four hand/spoon close-ups look alike. | As noted. |
| 12 | 4.27 to 4.95 | minor | sound on picture | The hook's audio (shout tail) runs about 0.7 s into the spoon close-up. The board puts the room going quiet on S1-01c. | Fade the hook audio out by about 4.4 s, or start S1-01c 0.5 s later. |
| 13 | 11.0 (S1-02d +0.45) | minor | SFX cause | A footstep while he stands still in the doorway with his legs planted. | Drop it, or make the shot open on a step pose. |
| 14 | 13.87 to 16.07 (S1-02f) | minor | rim light / glow | The hair and neck edge carry a warm orange rim, not the board's cool white rim. In S1-02 and S1-02b the white edges on his hair, the finger and the frozen spoon look like a soft glow (the no-glow rule allows only a thin edge). | Cool the S1-02f rim to white-blue. Thin the halo edges in S1-02 and drop the glow edge on the frozen spoon in S1-02b (frozen objects get no rim). |
| 15 | 9.37 to 10.57 (S1-02c) | minor | art | The flip-flop sole is a thick round disc, not foot-shaped. Strap colours are right (white sole, navy straps). | Redraw the sole as a thin foot-shaped flip-flop. |
| 16 | all frozen-world cuts | minor | transitions | Hard cuts everywhere except the two 6-frame dissolves into S1-02h and S1-02j. The tension memory asks for dissolves, not hard cuts. | Consider 4 to 6 frame dissolves between the frozen walk cuts (S1-02c to S1-02f, S1-02i), keeping the hard cut on the tap. |

Checked and fine: hero face not visible before S1-02h except #2. Outfit is consistent in every hero cut: navy tee
with mustard collar and cuffs, black shorts, white flip-flops with navy straps. The gold eye is on picture-left in
S1-02g, S1-02h and S1-03. Mummy's pose (eyes down, hand open over the stove) holds across S1-02e, S1-02f and S1-02h.
OLDBOY (curly hair, headphones, black tee, mouth open) and the room layout (window and bed left, door centre, lamp
right) hold from S1-02j to S1-03. There is no text and no em-dash on screen, and no part-warp: the camera moves
whole frames, and the S1-02 ripple is a designed full-frame effect. Hands checked at full size (the spoon hand,
the tap fist, Mummy's open hand, S1-03 hand in pocket and hand behind the head): no anatomy errors found.

## 3. Say-see table

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.0 to 2.7 | MUMMY: Beta! Aaj kheer banaun ya gajar ka... | Mummy at the stove, wide (hook-v5) | MATCH (approved hook) |
| 2.7 to 4.95 | OLDBOY (off): Kya hai yaar Mummy! Subah se dimaag kha rahi ho! | Mummy's face drops, then the spoon close-up from 4.27 | MATCH (off-screen voice); tail over the close-up is #12 |
| 7.05 to 7.6 | SOURABH (off): Pause. | Tap POV, face hidden | MATCH, about 0.18 s after the tap |
| 22.87 to 28.83 | SOURABH: Haan... yeh main hi hoon. Chehra naya hai, banda wahi. | S1-03, he is on screen, lip flap | MATCH on timing. The mouths close in all five file pauses (1.06, 1.37, 3.07, 4.82, 5.96 s) and open on syllables. Acting: see #5 |

## 4. SFX table

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| Simmer (faint) | 4.27 to 6.87 | Pot on the flame | on |
| Slow-motion swell | 5.27 to 6.867 | Fingers loosen, spoon falls | starts on S1-01d cut |
| Swell dead stop | 6.867 (4 ms fade) | Cut to the tap | 0 frames |
| Glass tap | 6.877 (-16 dBFS peak) | Finger on lens (already touching at the cut) | 0 frames to the cut. About 7 dB under the swell's last peak, so it is soft but the dead stop carries it |
| Near-silence hole | 6.90 to 7.05 (-53 to -68 dB) | Freeze | designed |
| Frozen bed (air + low tone) | 6.99 to end, about -40 dBFS | Grey world | no loops heard in levels |
| Footstep | 9.49 | Foot planted in the doorway | on, as a landing |
| Footstep | 11.02 | He stands still | no cause (#13) |
| Footsteps x3 | 12.22, 12.79, 13.36 | Still pose (#4) | no visible steps |
| Shimmer | 16.12 | Eye glint | on |
| Footsteps x3 | 19.27, 19.82, 20.37 | Still pose (#4) | no visible steps |

## 5. Scripted results

- ffprobe: H.264 1920x1080 at 30 fps, AAC 48 kHz stereo, 29.233 s (877 frames). Timeline sums to 29.233. OK.
- blackdetect (d 0.2, pix_th 0.10): none. freezedetect (n 0.003, d 1.0): none. Every cut has a camera move.
- flicker_scan: 877 frames, 0 flash frames. dropout_scan: 877 frames, 0 suspects.
- ebur128: integrated -14.3 LUFS, true peak -1.4 dBTP, LRA 10.2 LU. OK.
- silencedetect (-45 dB, 0.5 s): no silence. The bed stays under all pauses; the only hole is the designed
  0.15 s after the tap.
- Largest sample jumps (0.71 s, 2.42 s, 2.88 s, 4.44 s, 25.59 s) are inside speech (hook voices, his "Chehra"),
  not splices. No click found at any cut.

## 6. What is genuinely good (keep it)

- The hook into the four-step spoon drop, and the swell cut dead on the tap: the strongest beat.
- The colour drain: the hero alone in colour against the grey world reads at once (S1-02h is excellent).
- The tension of the faceless walk (feet, then shorts, then hip, then over the shoulder) before the reveal.
- The S1-02g to S1-02h dissolve and the gold eye on picture-left.
- S1-03 staging: the young OLDBOY frozen mid-shout and the new Sourabh scratching his head reads funny at once.
- Lip sync timing and true closed mouths in every pause.
- Loudness and peaks on target; the bed never drops to digital silence.
