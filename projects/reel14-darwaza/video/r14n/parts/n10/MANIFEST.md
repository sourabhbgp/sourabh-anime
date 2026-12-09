# r14n package n10 (scene 10, round 2): MANIFEST

Master `video/r14m/darwaza-r14m.mp4` (4231 frames) untouched. Ranges are r14m frames, half-open [a, b).
Six replacement clips (no length change inside any clip) and ONE cut (item 7, -21 frames).

## Encode (all clips)
FFV1 level 3 in Matroska, 1080x1920, 30/1 fps, yuv420p, no colour tags (as r14m/r14l: colour tags all unknown).
RGB to YUV through ffmpeg's default swscale path, as last round. Every clip has exactly b-a frames.

| r14m frames | time | clip | frames | what changed | audio |
|---|---|---|---|---|---|
| [3000, 3039) | 1:40.00-1:41.30 | `n10-3000-3039.mkv` | 39 | Item 4, chair "Mera Beta aa gaya!": she rises in 3 drawings: hands push on the armrests, hips up (r1, 3000-3004), half up, bent forward (r2, 3005-3009), standing beside the chair, turned to the door, saree gathered (r3, 3010-3038). r3 talks: open on the vowels of "aa gaya", mid on g and y (r3m). One region (her, seated and risen, union of the three) swaps; room, table, photo and phone untouched. Seated frames before 3000 unchanged. | unchanged |
| [3462, 3572) | 1:55.40-1:59.07 | `n10-3462-3572.mkv` | 110 | Items 1 and 2, the doorway two-shot re-staged with cut-ins (the wide 3431-3461 stays as the anchor: her laugh and the "itna sa" arm). 3462-3503 her close on "Mera Beta?" (the approved S10-09b plate of "aap kaun", same lamp): mouth charted on the voice stem (closed m and B, mid, open on "ra" and "ta"), fond eyes from 3496, a blink 3500-3501. 3504-3527 his close (S10-10b, the "pehchaana nahi" plate): his face breaks under her laugh, features only: lips press (3507), eyes squeeze shut with fresh tears (3511-3520), press again. 3528-3571 back on her, closer (the two-shot plate, camera 1.50 to 1.55, her full figure with his coat and face at the right edge): "Woh toh itna sa hai", her flat hand pats down at child height on "itna" (3538-3541) and "sa" (3547-3550). At 1.5x the chain's old flap showed (it closed on loud syllables 3537-3540), so her mouth there is re-charted on the stem with new closed / mid / open drawings on the locked face (`m11-mid`, `m11-open`): open on "toh", "na", "sa", "hai", closed in the dips 3534-3536 and 3545-3546 and after the line. Item 2: his hand-to-trolley move (the coat pop, r14m 3512-3514) now happens off screen during his close; the closer shot opens with his hand already on the trolley (outside the frame edge). | unchanged |
| [3720, 3756) | 2:04.00-2:05.20 | `n10-3720-3756.mkv` | 36 | Item 5, the hand off the bell: insert redrawn a little wider so it is clearly his: hand flat on the wall under the switch, black coat sleeve, cuff and his dark watch, his shoulder and the yellow scarf end at the right edge. Slower: hand held 3720-3728; slides, fingertips dragging, shoulder sinking (s1 3729-3732, s1b 3733-3736: shoulder lower); the hand drops to the bottom edge with the shoulder (s2 3737-3740); fingertips and scarf leaving (s2b 3741-3743); empty wall, switch and the chain's moth shadows 3744-3755. Each drawing swaps as one soft region (hand, sleeve, shoulder) on the new plate. The shoulder sinking leads into the bow shot (crouch). | unchanged |
| [3840, 3858) | 2:08.00-2:08.60 | `n10-3840-3858.mkv` | 18 | Item 3, pose jump at the cut 3857/3858: in the bow wide he now lifts his head and shoulders under her reaching hand (r1, 3844-3848), then kneels upright looking up at her (r2, 3849-3857); the cut into the "Ghar jaiye" two-shot (kneeling upright) is now on the action. His region only (her saree hem where his head lay comes from the drawing). | unchanged |
| [3900, 3982) | 2:10.00-2:12.73 | `n10-3900-3982.mkv` | 82 | Item 3, the pallu wipe: her hand with the pallu wipes down his cheek in two strokes, region drawings on threes: w2 (mid cheek) 3 f, w3 (jaw) 12 f, w2 3 f; strokes at 3906-3923 (after "Ghar jaiye, Beta.") and 3958-3975 (on "raah dekh"). Faces, her other hand and the rest untouched; her mouth flap as before. | unchanged |
| [4081, 4231) | 2:16.03-2:21.03 | `n10-4081-4231.mkv` | 150 | Item 6, last picture, full length kept: a clear sob heave on fours: base > small heave (r14m's heave17) > big heave (shoulders to the ears, head dropped) > small > base, 4 frames each at 4088, 4096, 4104, 4113 (on the sobs), then slower and weaker in the silence at 4136 (6 f each), 4166 (7), 4198 (8). Camera: a slow pull-back from 1.22 to 1.00 over the whole shot (ease out), instead of r14m's small pull; the lamp enters at the top. Shoes and the fade to black unchanged. | unchanged |

## The cut (item 7)
Judge 3: "son grinning at the door too long before the twist" (1:41-1:47). Voice stem (stems-r14m-voice.wav):
"Aa gaya! Mera Beta aa gaya!" ends 3038 (101.27 s); his "[laughs softly] Daantogi nahi?" starts 3091 (103.03 s).
The only silent picture there is the door POV wide 3039-3083 (no face line; his close 3084 and her close are faces and
stay). **Delete r14m frames [3063, 3084)** (21 frames, 0.700 s): the POV keeps 24 frames (0.8 s, enough to see the tall man
at the door), then his close as before. **Audio: cut 102.100-102.800 s** of the mix (and of the three stems), a short
crossfade (30 to 60 ms, equal power) at the join; the voice stem is digital silence over the cut (and -45 dB peak relative over the kept POV frames), so only the score (continuous pad) and the room sound (scene stem, no transient over -14 dB relative in the cut) move.
Everything after 3084 shifts 21 frames earlier (r14n = r14m - 21 from r14m 3084 on): the integrator applies this AFTER
splicing the clips above, which are keyed to r14m numbers.

Length: 4231 - 21 = 4210 frames (2:20.33).

## NEEDS HIS YES (new key frames with a new body pose or framing)
1. `art/raw/chair-r1.png`, `chair-r2.png`, `chair-r3.png` (+ `chair-r3m.png` mouth): the chair rise.
2. `art/raw/ins13-new.png` (new framing of the 2:04 insert: sleeve, watch, shoulder, scarf), with `ins13-s1`, `ins13-s1b`, `ins13-s2`, `ins13-s2b`, `ins13-clean`.
3. `art/raw/bow14-r1.png`, `bow14-r2.png`: rising from the bow in the wide.
4. `art/raw/back17-big.png`: the big sob heave.
Small frames (features or region only, my full-size check passed): `e09b-fond`, `e09b-blink`, `m09b-mid` (her close),
`f10b-press`, `f10b-squeeze` (his close), `arm11-pat`, `m11-mid`, `m11-open` (her, closer shot), `wipe15-w2`, `wipe15-w3` (pallu).
Not used: `chair-r3-rejected-text.png` (Codex drew a speech bubble with text; redrawn), `ins13-s1b-rejected.png` (no change from s1; redrawn).

## Step 0
Re-rendered every scene 10 range of this package unchanged (r14l chain + r14m's s10 fixes, `build/render_n.py`
without `--fix`), every 4th frame, 182 frames over [2950, 3084), [3431, 3572), [3720, 4009), [4081, 4231): raw RGB vs the
decoded r14m frames mean 2.97 (max 3.54), a uniform +2.7 signed offset and no structural difference (0.0 to 0.01 % of
pixels over 40). Through the same yuv420p path as the clips (FFV1 round trip) the diff is 1.80 to 1.86: codec level.
Reproduced. Nothing was missing.

## Rebuild
`build/render_n.py <outdir> <a> <b> --fix` (needs `.venv-parler`; loads the r14l chain, r14m's `s10fix.py`, then
`n10fix.py`), then `ffmpeg -framerate 30 -start_number <a> -i <outdir>/f%04d.png -frames:v <b-a> -c:v ffv1 -level 3
-pix_fmt yuv420p n10-<a>-<b>.mkv`. `build/capture.py` (plates and camera calls of any frame), `build/dump.py` (plates by
name), `build/ba.py` (before-after). Art: Codex inputs `art/in`, outputs `art/raw`, jobs `art/jobs-*.json`, logs `art/run-*.log`.

## Checks done
- Every frame of every clip on 180 px every-frame sheets and at 360 px; full-size crops of every changed face, mouth and
  hand (`before-after.png`, bottom rows). Mouths of her close (3462-3503) and her closer shot (3528-3571) charted frame by
  frame against `sound/r14m/stems-r14m-voice.wav` (per-frame RMS on the r14m clock).
- Decoded clips vs the rendered PNGs: mean 1.94 (chroma subsampling). Frames inside the clips that are unchanged by design
  (3840-3843, 3900-3905, 3924-3957, 3976-3981) vs decoded r14m: 1.43 to 1.90 (codec level).
- Joins: the in-shot joins 3839/3840, 3899/3900, 3981/3982 are 2.2 to 2.8 mean (codec level); 2999/3000 is the designed
  first rise drawing (16); every other clip edge is a hard cut, as in r14m.
