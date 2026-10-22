# QA: s1-v3-draft-1.mp4 (scene 1 v3, 16.10 s)

Reviewer: independent QA (reel-qa skill), 2026-10-22. Judged against STORYBOARD-S1-v3.md, media/sound/s1-v3/cues.md,
ART-MAP.md (silent v3 fix rounds). Frames referenced are 1-based PNG numbers of the render at 30 fps (frame n = (n-1)/30 s).
Working frames: /private/tmp/claude-501/qa3/ (dis3.png, cut540.png, naniseq.png, p5.png, mouths.png, safe.png).

## 1. Verdict: FAIL

0 critical, 4 major, 6 minor. Fails on the double exposure at the dissolve (major, a cut rule) plus the halo read, the
same-angle jump cut at 5.40, the smile that never really fades, and the p5 pose swap that jumps. No MISMATCH, no
continuity break in props (parcel, phones, bangles, light all hold).

## 2. Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 4.10 to 4.37 (frames 124 to 131) | MAJOR | Cut / dissolve | Muddy double exposure: the whole red phone body, the wet tiles, the peedha leg and the parcel ghost over the full courtyard for about 8 frames; the screen is still only about 400 px wide when the dissolve starts, so we never go "into" the screen. Frame 130 still shows a faint red phone outline at top left. (dis3.png) | Finish the push into the screen BEFORE the dissolve: scale so the black screen fills the whole 1080x1920 frame (screen at least 1150 px wide, phone body and tiles out of frame) by 4.12, then dissolve only black screen plus avatar into Nani. Fade the drawn fc layer to 0 by 4.15 so nothing of the balcony survives into her shot |
| 2 | 4.17 to 4.30 (frame 127) | MAJOR | Taste / read | The gold avatar ring lands as an ellipse around Nani's forehead and eyes: it reads as a halo on an old woman's head (a memorial or saint read, which this reel must avoid). (dis3.png middle) | Either fade the ring out by 4.10 (dissolve only the "A" disc and the black), or match the ring to her whole face (about 333 px circle centred on her nose, x 426 y 691) and fade it out faster than the picture fades in (ring gone by 4.22) |
| 3 | 5.40 (frames 163 to 164) | MAJOR | Cut | Medium to wide cut on the same image, same angle, only about 1.27x scale change: a jump cut that reads as a glitch, and it makes an in, out, in rhythm (medium, wide, push back to her face). (cut540.png) | Dissolve straight into the wide window (merge shots 2 and 3: wide 4.20 to 6.10 with `nani-smile`, then the push). Match the avatar to her face at the wide scale (about 150 px face). If the medium must stay, replace the cut with a 0.6 s eased pull-back 5.10 to 5.70 (camera move, no cut) |
| 4 | 7.40 to 9.80 | MAJOR | Expression / the turn | The smile does not visibly fade. At 8.40 (frame 252) and 9.37 to 9.73 (frames 281 to 292) her mouth corners still sit up, lips softly pursed: she reads content or patient, not hope draining. The beat the push exists for is lost at phone size. (naniseq.png, pushend frame 292) | Re-patch `nani4x-still` (and its blink) with mouth corners clearly DOWN, lips pressed flat, inner brows lifted, eyes lowered and heavy-lidded (no tears). One image (face edit at the tilt-4x box 840, mouth painted out on the upload). Check at the 9.50 end window that the corners read down at 360 px wide |
| 5 | 14.27 (frame 428 to 429) | MINOR+ (near major) | Pose swap | `p5-thumb-up` to the base is a hard swap inside a shot: the diya jumps left/right and changes size, the hand changes shape (index finger pointing in the up pose, thumb on the rim after). Reads as a pop, not a press. SFX is on it (14.25, within 1 frame). (p5.png) | Cut to p5 straight on the PRESSED base at 13.90 and carry the beat with the 1.00 to 1.05 push plus the press sound at 14.25 on a 2 frame darkening of the dent (or drop the press sound to the cut). Or regenerate thumb-up as an in-place edit of p5 (same diya, same hand outline) and crossfade 3 frames |
| 6 | 0.00 to 1.53 | minor | Motion | freezedetect flags 0 to 1.53 s: only the ring pulse, three small face swaps and bucket ripples move; the phone does not visibly buzz. On a phone it reads close to a still for the first 1.5 s of the hook | Start a slow camera drift 1.00 to 1.02 from frame 0 (camera only, no part warp), and make the ring pulse bigger (glow halo on the screen edge +30 percent brightness on each buzz) |
| 7 | 0.00 to 1.50 | minor | Safe zone | Phone body touches the 60 px side margin (x 56) and the parcel at 1x sits at y 1453 to 1541 (bottom under the caption line) | Shift the 1x framing 10 px right; the parcel is only meant to read in the zoom, fine as is |
| 8 | 10.83 to 10.93 | minor | Lip flap | Mouth stays slightly open (m1) in the short gap between words (audio near silent); and the long run of `m3` (wide aa) 12.30 to 13.13 with sad eyes edges toward a wail | Close to base in gaps longer than 3 frames; cap m3 to stressed vowels, use m2 elsewhere |
| 9 | whole | minor | Loudness | -18.1 LUFS integrated, TP -3.1 dBTP (target about -14 / -1). Cues sheet says the bus is raised later | Raise in the reel bus; recheck TP after |
| 10 | 3.90 to 4.10 | minor | Overlay | "Amma" greys out (screen dims) before the dissolve, so the name is gone a beat before Nani appears | Keep the name at full white until 4.10, dim only the drawn image |
| 11 | n/a | minor | Process | `check_framing.py` read the old `s1-hook.html`, not `s1-v3.html` | Point it at s1-v3 and rerun; shot 3 is a marked moving shot (ends past half the frame, accepted) |

## 3. Say-see

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 10.10 to 11.28 | "Kaam mein hogi..." | Nani p4, eyes on the phone in her lap, flap opens on speech (10.27, 10.53 open; 9.97 closed) | MATCH |
| 11.28 to 11.79 | (pause) | mouth closed (11.47), blink 11.63 | MATCH |
| 11.79 to 13.50 | "diye toh mil gaye honge." | flap on speech; closed 13.70 | MATCH (minor #8) |

Hook (0 to 3 s): irritated face from frame 0 (brows knit, lips tight), glance to the phone 0.45, huff 1.00, back to
the diyas 1.30, camera leaves her 1.50, "Amma calling" readable from about 2.5 s. Lands, a little static (minor #6).
No happy face on Mummy at any point. Visual events about every 0.5 to 1 s except 9.50 to 9.80 (designed hold).

## SFX

| Cue | Time | Visual | Offset |
|---|---|---|---|
| buzz 1, 2, 3 | 0.00, 1.20, 2.45 | ring pulse on the screen | 0 |
| ringback 1 | 3.95 (burst -21 dB, gap -39 dB: clean 0.4/0.2/0.4) | Amma screen, J-cut | designed |
| ringback 2 | 6.95 | Nani at the ear, wide | designed |
| call-dead click | 8.00 | ring stops on her face | ok |
| silence 8.05 to 10.10 | bed only, about -36 dB, no digital zero | the peak | ok |
| wet clay press | 14.25 | swap at frame 429 (14.27) | 1 frame |
| hard stop | 16.10 | end | ok |

## Scripted results

- ffprobe: 1080x1920, 30 fps, 483 frames, H.264, AAC 48 kHz stereo, 16.10 s (= storyboard).
- blackdetect: none. freezedetect: 0.00 to 1.53 (minor #6). silencedetect -45 dB: none.
- flicker_scan: 0 flash frames. dropout_scan: 0 suspects.
- ebur128: -18.1 LUFS I, LRA 7.4, TP -3.1 dBTP.
- Safe-zone sheet: faces and text in band; phone edge and 1x parcel noted (#7). "2025" at y about 252 to 300, 1.25 s full: readable.

## What is good (keep)

- Mummy's irritation reads at phone size and stays annoyed, not hateful; no smile anywhere.
- The phone is a normal size at 1x (about 170 px), the zoom onto "Amma calling" is smooth and sharp (4x source holds).
- The parcel beside the phone is clean (no seam), readable as a string-tied parcel in the zoom, same place every frame.
- The ring rhythm, the click and the 2.1 s quiet are exactly right; no music, no tears.
- Nani's lip flap opens on syllables and closes in her pause; the p4 phone has its back to camera (screen to her).
- Pace: Mummy's half is brisk and Nani's half is slow without dragging; close to the part 1 benchmark once #3 removes the
  in-out-in bump.
