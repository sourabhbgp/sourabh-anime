# QA, draft 5 (out/draft-5.mp4)

Build: `../../.venv-parler/bin/python video/build_v3.py` (audio out/audio-v10.wav, beats media/voice/v10/beats).
QA images: review/d5/qa/ (built by review/d5/make_qa.py from ffmpeg-extracted frames of the render). Brief: review/d5/qa-brief.md.
Earlier reviews this run: review/d5/pre-review.md (mouth states per plate), review/d5/work/c6-review.md (shot 5 framing), review/d5/work/blink-review.md (blink patch: USE).

## Technical checks
| Check | Result |
|---|---|
| Format | 1080x1920, 30 fps, 763 video frames (25.433 s), audio 25.450 s, file 25.450 s |
| Black frames (blackdetect) | 0 |
| flicker_scan.py | 763 frames, 0 flash frames |
| dropout_scan.py | 763 frames, 0 suspect frames |
| Loudness | -14.0 LUFS integrated, true peak -2.0 dBFS |
| Beat placement | all 7 v10 beats found in audio-v10 at timing.json start, within 1 ms |
| Crop check | each strip crop asserted to contain the box.json mouth (through the camera); mouth box changes between states in every talking shot |
| Rebuild | final script re-rendered: video frames bit-identical to the reviewed render (framemd5) |

## Independent review (claude_review.py), verbatim
# QA Review: Draft 5

## Wrong faces

**1. Papa changes identity in shots 15–17 (20.50–25.45 s, f615 onward). Must fix.**
- **Shots 1, 4, 6, 12 and the over-the-shoulder shots 13–14:** Papa has a full head of dark curly hair and a slimmer face. His glasses sit low on his nose, his moustache is medium, and his shirt is lavender-blue.
- **Shots 15–17:** He has become a different man:
  - bald crown with hair only at the sides (visible above the paper at 20.50 and 21.00 s, and throughout shot 16)
  - a broader, rounder face
  - a much heavier black moustache
  - a pale-blue shirt
- This is the payoff look-to-lens, so the change is very noticeable.
- Within shot 16 (21.27–24.73 s) he is consistent. The problem is the model, not frame-to-frame drift.

**2. Mummy's look varies between shots. Minor.**
- **Shot 3 (3.13–6.30 s):** big-eyed, youthful anime style, with loose wavy hair.
- **Shot 8 (10.47–10.87 s):** more realistic and noticeably older face, with hair in a bun.
- **Shots 9 and 11:** in between the two.
- She stays recognisable (bindi, gold earrings, green dupatta, floral kurta), and each shot is internally consistent. Worth tightening only if shot 3 or shot 8 is being re-rendered anyway.

- **Hero:** consistent across shots 6, 7, 10 and 13.

## Other categories

- **Broken or glitched frames:** Clean. All cuts in cuts-shots4-9 are clean, with no stray or blended frames. The half-wiped paper frame at 21.07 s (f632) is the expected wipe.
- **Mouths:** Clean.
  - No seams, floating patches, double mouths or colour mismatches in shots 3, 7, 8, 9, 11, 12, 13 or 16.
  - The m0 frames all sit on closed-jaw faces.
  - Shot 8 stays open or wide throughout, as intended.
  - The shot 12 blink runs exactly 5 frames (f457–461) and is clean.
- **Crops:** Clean.
  - No faces are badly cut. The close-ups in shots 10, 12 and 16 frame the full face.
  - Shot 5 reads clearly as two legs in flip-flops at the doorway, with floor light, not as a blob.
- **Hands:** Clean.
  - Mummy's hand on her cheek and her knife grip in shot 3, her namaste in shot 9 and her open-palm gesture in shot 11 look correct.
  - Papa's hands on the paper in shots 1, 12, 16 and 17 look correct.
  - The hero's raised arms in shot 6 and hand-on-head in shots 7 and 10 look correct.

**Verdict: FIX NEEDED**, because Papa's off-model face in shots 15–17 must be fixed.
## Action taken
- Papa off-model in shots 15-17 (K2-v1 / K-v2 plates): art, not in this fix list ("do not change art beyond the fixes"). Not changed; flagged for Sourabh.
- Mummy's look differing between shots 3 and 8: art, minor. Not changed.
- Everything else (frames, mouths, crops, hands, blink, shot 5) passed, so there was no second fix round.
