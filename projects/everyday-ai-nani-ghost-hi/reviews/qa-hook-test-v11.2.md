# QA: hook-test-v11.2.mp4 and hook-test-v11.2b.mp4 (independent, 2026-10-28)

Reviewer did not build this. Brief checked against `hook-test/v11/NOTES.md` (v11.2), `hook-test/SOUND-v11.md`,
`reviews/taste-hook-test-v11.0.md`. Frames: 4 fps sheet of all 14.4 s (gamma-lifted), every frame of D2 (143 to 168),
D3 and the silence (189 to 231), every morning cut (312 to 374), full-size frames at 1.0, 2.0, 3.65, 5.05, 6.55, 7.0,
7.8, 10.8, 11.9, 12.6, 14.3 and frame 151 (D2 flash peak), 2x crops of every face, the phone edge at 4x.
Scratch frames: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/`.

## 1. Verdict: FAIL

1 critical, 4 major, 5 minor. It fails on one continuity break (the phone changes hands across the ML1 to PV cut,
#5) and on the major count. Technically clean: no black, frozen or stray frames, loudness is on target, and the build,
drop and hit structure from the taste review is there. The other fails are all picture: the shadow beat does not
read, a warm ghost of the light bar shows in the dark, a drip from the eye reads as a tear, and the overlay on the
phone screen leaves a white sliver.

## 2. Issues

| # | time | sev | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 5.00 to 5.47 (frames 150 to 160), peak frame 151 | major | key image | The D2 "hem and feet in the light bar" does not read as a figure. The bar is drawn as two bright edge lines with a darker middle, and the "feet" are two small *pale* blobs inside that middle (y 1570 to 1680), so they read as light streaks or reflections, not a shadow of someone standing. On a phone, at 0.47 s with pulses, almost nobody will see a person. This was the taste review's main threat image. | Make the bar one solid cold-white wedge from the gap and cut a clearly *dark* silhouette into it: two feet plus the sari hem as a wide dark shape breaking the bar 40 to 60% of the way from the door, with a hard edge. Fix the plate in `panels_v112.py` (paint the shadow as a luma cut in the flash plate) or redraw D2. Hold the last pulse 2 to 3 frames longer. |
| 2 | 5.07 to 5.47 (frames 152/153, 161 to 165), see `t5.05.png` | major | grade / continuity | In the D2 *dark* frames between and after the pulses, the clamped light bar is still visible as a **warm orange** bar with the feet shapes in it. Nothing in the room is warm at night, and the slit is meant to be pure black between flashes, so it reads as a corridor lamp being on (it is actually more readable than the flash itself, but in the wrong colour). | Clamp the bar fully to the floor's dark level in the D2 dark plate (or desaturate it to the night teal and drop it under luma 10). If a trace should stay, make it cold and almost black, never orange. |
| 3 | 10.6 to 11.5 (MA), and faintly 11.5 to 12.3 (ML1); crop `sweatMA.png` | major | rule: no tears | On MA a drip runs from the lower lid of his picture-left eye down the cheek to the jaw. Starting at the eye, it reads as a tear track, not sweat. ML1 has a fainter streak in the same place. The other drops (neck, collarbone) read fine as sweat. | Paint out the cheek streak from the eye on MA and ML1. Put the sweat on the forehead and temple (beads at the hairline, one bead running down the temple *in front of the ear*) plus the neck drops that are already there. |
| 4 | 12.3 to 14.4 (PV), crop `sliver.png` | major | overlay | The UI layer does not cover the drawn blank screen: a white sliver (about 6 to 10 px, jagged) shows along the right and bottom edges of the screen, inside the bezel, for the whole shot and growing with the push. It makes the UI look pasted on. | In `ui_v112.py`, grow the screen quad by 8 to 12 px on every side (or erode the drawn screen with a dark fill first), then composite the UI. Check at 4x on the last frame. |
| 5 | 11.5 to 12.3 into 12.3 (ML1 to PV cut), crop `ml1hand.png` | critical | continuity: hands | ML1: he holds the phone in his **left** hand. The arm comes from his left shoulder (picture-right), the back of the hand is to camera with the fingers pointing picture-left across the phone's back and the thumb hidden on the far side, and his right hand lies on the blanket. PV: the hand is a **right** hand (arm from bottom right, thumb on the right edge, four fingers wrapped around the left edge). The phone changes hands across a POV cut. Fingers and nails in PV are correct (4 plus thumb) and the screen faces him in ML1. | Mirror the PV *plate* horizontally (the ceiling light just moves to the left), then composite the UI unmirrored. Or redraw ML1 with the phone in his right hand. Mirroring PV is the cheaper fix. |
| 6 | 6.5 to 7.3 (D3) against 7.3 (D1) | minor | door state | D3's leaf looks slightly more swung in than D1 (the free edge is thicker and the bottom corner sits further into the room). The gap width is about the same, so it still reads as the same hand's width. D2 matches D1 within a few px (it was registered). | Optional: register D3 the way D2 was, or warp only the leaf's free edge to D1's position. Not blocking. |
| 7 | 5.47 to 7.3 against 7.3 | minor | light continuity | The window moonlight patch on the floor and the lit curtain are gone in the D2 and D3 dark plates, then come back at the 7.3 cut. Mean luma goes *up* from 28/29 to 33 exactly when the silence starts. It can pass as a cloud, but the room getting brighter on the drop weakens it. | Keep D1 after 7.3 at D3's level for its first 0.5 s (exposure 0.7), or keep a dim moon patch in D3 too. |
| 8 | 8.7 to 10.6 | minor | taste | The bell rings 1.9 s over the same dark door creep (the shot runs 7.3 to 10.6, 3.3 s). The only picture event on the hit is a 2 px jolt, so the strongest sound has the weakest picture. | Cut on the bell to a tighter frame of the slit (the same drawing, 1.15x on the gap) or push faster from 8.7. No new art needed. |
| 9 | 12.3 to 14.4 | minor | UI | The Mummy avatar is a chibi cartoon and the Nani avatar is a detailed old face, two different styles side by side. "8:04 AM" and "3:12 AM" are about 28 px tall before the push: readable, but small for a first read. | Use the same crop style for both avatars. Push starts at 12.9 as it does now; fine. |
| 10 | 10.6 to 12.3 | minor | continuity | His hair is near black on MA and browner on ML1. | Match the grade on ML1's hair, or leave it. |

No issues: frame 0 carries the preview (D0 at luma 35), no text under the Instagram UI (the PV rows end at x 830 and
the empty screen fills the bottom zone), no em-dash, Latin text only, no private data (a fictional "Nani" and
"Mummy").

## 3. Say-see table (no dialogue: the visual events)

| time | sound | on screen | verdict |
|---|---|---|---|
| 1.4 | creak 0.7 s, stops dead | D1 cut, slit opens | MATCH |
| 2.6 to 3.4 | gust | W1 curtain billowing | MATCH |
| 3.6 | thunder3 crack | W1 flash, frame 108 | MATCH (0 frames) |
| 5.0 | thunder4 crack, loudest in the night | D2 flash, frame 150 | MATCH (0 frames) |
| 6.5 / 6.9 | distant roll 0.4 s after | D3 small flash, empty bar | MATCH (by design) |
| 7.30 | hard stop, -23 to -56 dB inside 1 frame | cut D3 to D1 | MATCH |
| 8.12 to 8.57 (b only) | bangle clink, 4 small ticks | nothing (off screen, by design) | n/a, see below |
| 8.70 | bell, first strike | D1 jolt 2 px / 1 px | MATCH, weak picture (#8) |
| 10.60 | bell mid-burst | cut to MA, wakes | MATCH |
| 11.2 | ring stops mid-burst | MA hold | MATCH |
| 11.7 | cooker whistle | ML1 (off screen, morning world) | OK |
| 12.3 / 12.9 | (none) | PV, push onto the Nani row | OK |

## 4. Scripted results

- check_framing.py: ok (all camera scales <= 1.1). safe_zone_sheet.sh: clean (PV text clear of every red zone).
- Cuts 1.4, 2.6 and 4.2 checked as strips (frames 36 to 47, 72 to 83, 120 to 131): clean hard cuts.
- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 14.400 s (both).
- blackdetect: none. freezedetect (0.003, 1.5 s): none.
- flicker_scan: 2 flash frames, 3.6 and 5.0 = the designed lightning. dropout_scan: 9 suspects (108 to 111, 150 to
  153, 261) = lightning pulses and the 8.7 jolt; all viewed, all designed.
- ebur128: -14.0 LUFS, true peak -1.5 dBFS, LRA 15.8 (both versions).
- silencedetect -45 dB / 1 s: 7.297 to 8.701 (1.40 s) on v11.2. RMS in that window -57 to -59 dB: room tone, not
  digital zero. On v11.2b it is broken by the clink (8.12 to 8.57 at -41 to -53), leaving 0.82 s of silence before
  it and only about 0.13 s after it before the bell.
- Night build (0.1 s RMS): -40 dB to 1.4 s, about -28 after the creak, -21 to -25 from 6.0 to 7.3, so it rises
  steadily. Thunder cracks stand well clear of the bed. Ring bursts at -9 to -14.
- Night luma: mean 28 to 36 (the floor's moon patch lifts the mean, and the decor is crushed). Morning luma 90 to 117.
- Earshot sheet (`out/hook-test-v11.2-earshot.png`) agrees: a quiet lead-in, a rising short-term level, a 1.4 s
  drop at 7.3, AST tags "telephone bell ringing". Its "UI chat pop" and "notification ding" tags are the bell bursts,
  not stray SFX. 4 cuts without a hit are by design.

## 5. Bangle clink: v11.2 or v11.2b

**v11.2b is better, if the clink is moved.** A sound inside the held silence is the classic dread device: it turns
the silence from "the storm is over" into "something is in the room". It is also the only cue in the night that the
presence is a woman (glass bangles), which is what makes "Nani 3:12 AM" pay off for a cold viewer when the hem in
the light bar does not read (#1). The faint, high, dry level is right: it does not compete with the bell.

The problem is where it sits: it ends about 0.13 s before the bell, so the clink and the bell blur into one event
and the drop loses its last held breath. **Fix:** move it to about 7.85 to 7.95 (0.55 s into the silence), keep only
the first one or two ticks (it is four now, 0.45 s long, closer to a jangle than one clink), and leave at least 0.6 s
of pure room tone before the bell. If Sourabh feels it gives the reveal away, v11.2 is the fallback: clean, but
scary only in the abstract.

## 6. As a viewer

Scarier than v11.0, clearly. Darkness, a hand's-width slit, a rising bed, the hard drop into silence, and an old bell
in the dark all work now. It plays as dread, not a cosy room. It is not frightening yet, because the one image that
should make the viewer freeze (someone standing in the light) does not read (#1, #2). The call list lands as the
twist: "Mummy 8:04" sets up the ordinary call, and the red "Nani 3:12 AM" under it makes the dream real. The push
onto the red row is the right move. Whether a cold viewer feels a chill depends on knowing Nani is gone, which the
hook does not say. The bangle (b) and a readable sari hem are what carry that. Score as a hook about 6.5/10 now,
about 8 with #1, #2 and the clink fix.

## 7. Keep these (do not break)

- The sound curve: a near-silent open, a steady rise, the 2-frame hard stop at 7.30 on a picture cut, room tone in
  the silence, the bell as the one hit (+9 over the loudest thunder).
- The night grade: crushed decor, the moon patch and the slit as the only reads, grain and vignette.
- D0 to D1: the door opens a hand's width once and never moves again. D2 is registered onto D1 well.
- The morning cuts: MA to ML1 to PV land clean on the ring stop and the breath. No hard jump in grade.
- The PV UI: our own layout, big names, red Nani row, the push and the soft highlight band, all inside safe zones.
