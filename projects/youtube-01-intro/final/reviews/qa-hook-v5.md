# QA: hook-v5.mp4 (YouTube intro, part 1 hook copied into 16:9)

Reviewer: independent QA (reel-qa skill, 16:9 adaptation: no Instagram safe zones or check_framing). Render
`final/render/hook-v5.mp4`. Composition `final/video/compositions/hook-yt.html`. Compared frame by frame with part 1
`out/final-instagram-c.mp4` (first 8.4 s).

## 1. Verdict: PASS on the rubric, but fix the 2 seams before Sourabh sees it

0 critical, 2 major, 4 minor. Both majors are the same kind of problem: the join between the original 9:16 panel and
the drawn 16:9 sides in the close-ups (shots c and d). The freeze holds that frame still for 1.5 s, so the eye has time
to find the seams.

## 2. Issues

| # | timecode (frames) | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 4.27 to 8.33 (128 to 249, incl. the freeze) | major | seam, right | At the panel's right edge (canvas x about 1264, moving to about 1274 with the push), the backsplash tiles change in three ways at a vertical line. Left of it they are soft (the panel's depth blur), larger and warmer; right of it they are crisp and smaller. The grout lines do not continue across the line (different row heights), so there is a visible band. In the frozen tinted frame it reads as two pictures side by side. Frames `0128`, `0186`, `0204`, `0249`; crop x 1140 to 1420, y 0 to 760. | Make the drawn side match the panel: blur the side's tiles to the panel's softness near the edge (a gradient over about 150 px) and redraw or warp the side's grout so its rows line up with the panel's at the join. Or widen the feather from 12 px to about 80 to 120 px over the tiles only. |
| 2 | 4.27 to 8.33 (128 to 249) | major | seam, left (arm) | At the panel's left edge (canvas x about 656, moving to 645), her forearm crosses the join. The lower outline of the arm has a small kink there, and there is a vertical tone step in the skin (lighter to the right). The saree fold lines under the arm also bend slightly at the same x. Frames `0128`, `0186`, `0204`; crop x 560 to 800, y 200 to 560 at 1.4x. | Repaint the forearm across the join on the side layer (continuous outline, matched skin tone and shading), or move the left feather so it runs through the saree, never through skin. |
| 3 | 5.10 to 8.33 | minor | sound | Pure digital silence (-240 dB) for 3.2 s: part 1's approved silence from 5.1, then the 1.5 s freeze. It is identical to part 1 sample for sample up to the cut. It does not read as broken: the silence over the hand, then a silent pause screen, feels intended, and the "Pause" line will sit in it. On good headphones digital zero can feel like a dropout. | Optional: a room tone bed at about -60 dBFS from 5.1, cut dead at the freeze, so the freeze is the only true silence. |
| 4 | whole | minor | loudness | I -12.4 LUFS (target about -14, to be set in the film mix). True peak -1.5 dBTP: inside the limit. | Set the level in the film mix. |
| 5 | 0.00 to 4.27 | minor | readability | In the wide, her face is about 90 px tall. The lip flap and the face dropping in shot b read at 1080p but are small on a phone. This is part 1's choice moved into a wider frame. | Optional: a slightly stronger push in b (1.06 to about 1.12) so the hurt face is bigger when his shout lands. |
| 6 | 6.21 to 6.83 | minor | spoon | The spoon moves for only 0.6 s before the freeze, mostly a tilt away from her fingers. It still reads (see section 4). | None needed. |

## 3. The wide shots (a, b): seams clean

The left and right joins at x about 656 and 1264, followed through the 1.00 to 1.06 push (frames 0, 82, 127), sit in the
door frame and the wall. There is no step, no line and no softness change. The panel swap from the call pose to the
hurt pose at 2.75 (frame 83) changes only her pose and face. There is no pop, and the push carries on through it.

## 4. The spoon and the freeze

- The spoon reads as falling. From 6.21 the hand opens (the open-hand panel stays on top), and a clear gap opens
  between her fingers and the handle by frame 201. At the freeze (frame 205) the spoon is in mid-air, clear of her
  fingers and in front of the pot wall. That is a good "caught mid-fall" frame.
- The freeze is truly still. Frames 214 to 249 have zero difference. In frames 206 to 213, after removing the tint as
  a per-channel linear change, nothing in the picture moves (0 changed pixels outside the icon and the bar). The steam,
  spoon, push and hand all hold.
- The tint, the pause icon on the tiles (clear of the hand and the spoon) and the thin bar at 7% read at once as
  "paused". There is no text.

## 5. Lip flap vs part 1

Her face was compared every 3rd frame, 0 to 81, against part 1: the same mouth shape on the same frame throughout
(closed in the 0.4 to 0.6 and 1.0 to 1.15 gaps, open on the syllables). There are no seams or ghosting around the
mouth, and it stays locked to the face through the push.

## 6. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| 0.15 to 2.66 | "Beta! Aaj kheer banaun ya gajar ka..." | Mummy in the wide, lip flap identical to part 1 | MATCH |
| 2.66 to 5.00 | (off screen) "Kya hai yaar Mummy! Subah se dimaag kha rahi ho!" | her face drops (b from 2.75), then her hand on the spoon (c from 4.27) | MATCH: an off-screen voice, part 1's approved choice |
| 5.1 to 8.33 | (silence) | the hand, the slip, the freeze | MATCH |

## 7. Scripted results

1920x1080, 30 fps, 250 frames, H.264, AAC 48 kHz stereo, 8.333 s. No black frames. freezedetect: one freeze from
7.07 to the end (the designed hold). flicker_scan: 0 flash frames. dropout_scan: 0 suspects. ebur128: I -12.4 LUFS,
true peak -1.5 dBTP. silencedetect: 4.99 to the end (part 1's silence plus the freeze). The audio matches part 1
exactly up to the cut. One hard cut, at frame 128 (4.27); the grip-to-open change at 6.21 is a swap inside the
same framing.

## 8. Good (keep)

The part 1 performance carried over exactly (the flap, the steam, the spoon rig). The wide seams are invisible. The
freeze is clean and truly still, and the pause design is simple and readable. No music, no part warps, no tears, no
em-dashes.
