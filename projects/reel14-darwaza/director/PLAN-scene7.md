# Reel 14 Darwaza, scene 7 plan "The fall, her side" (r3: on the hook's end frame, faint mark, close-up for the line)

**r3 changes (Sourabh 2026-12-05 ~12:55):** (1) a fully swollen bump the moment after the fall is not believable: in
every S7-H drawing it is now a FAINT pink-red mark on her LEFT forehead, same place, flat, no swelling, no purple
(forehead and hair region only, registered; the full swollen bump starts in scene 8, later that evening).
(2) The line and the hold play on a CLOSE-UP, S7-HC (a crop of S7-H2 redrawn at full detail: same set, closer; face
about 44 % of the width, eyes 38 % from the top, the door and its warm light at picture left). This answers my r2
push back (her face was 15 % of the width in the H9fa camera).

Scene 7 (script-roman.txt scene 7): minutes after the hook's fall, from her side, ON THE FLOOR, in the hook's own last
camera. Mummy 68 with a faint mark (the `S0-mummy68-bump` ref, swelling removed for scene 7), the old-era hall at dusk (`S0-hall-old`).
Voice: `voice/s7/scene7-voice-r2.wav` (`s7-r2.json`, built by `voice/s7/make_s7.py`): its timing fits r3 unchanged.

**History.** r1 (14.83 s: wide in her chair, the bell, the door POV) and r2 (a new reverse floor angle) are dropped;
their frames (S7-01a, 01b, 02a, 02ab, 02b, 02b-m, 02c, 02c-a, 02c-o, 02d, 03) are rejected in Studio as unused.
**r3, Sourabh 2026-12-05 12:40:** scene 7 continues from the same place as the hook's end frame `S1-H9fa` (her on the
floor, face view, the door at picture left, the trunk behind): the same camera, the same plate. Scene 6 ends inside on
H9fa and then goes outside; scene 7 cuts back to H9fa's framing and continues.

**Length: 7.93 s = 238 frames at 30 fps** (the line alone is 5.4 s).

**The bump on this camera (checked):** in H9fa her face is turned to picture left, so her LEFT side faces the camera:
the left forehead above the left brow is in view, and the bump can show honestly. The hook frame has no bump (the hook
never shows it). The smallest honest fix: scene 7 does not reuse H9fa itself; it opens on **S7-H0**, H9fa minutes
later (scene 6 went outside in between), with a FAINT red mark there (r3: no swelling yet). The hook's tear on her cheek is removed in
H0 (scene 7 faces are LIGHT).

**Camera:** the H9fa framing exactly (floor height, the door far left with the warm line under it, the trunk behind),
one constant slow push at the r8 rate (+6e-4 per frame, 1.000 to 1.143), no tilt, drift or pan.
**Sound:** near silence (a very low room). No bell, no thud, no music.
**Joins:** in from scene 6 (outside, the boys): a HARD cut back into the hall's silence (same place as before, minutes
later). Out to scene 8: a dissolve from the hold (later that evening).

## The line (measured, `voice/s7/s7-r2.json`)

| Clip | Speech | Phrases (s, aged clip) | Mood check |
|---|---|---|---|
| `07-mummy-ungli.wav` (take s07-b, Kahani, + the approved old-Mummy post chain, the hook's exact settings) | 5.43 s | exhale 0.02-0.46, "Beta...?" 0.77-1.46, "Abhi toh daanta bhi nahi..." 2.18-3.67, "ungli kyun hata li?" 4.26-5.42 | **hopeful, puzzled, fond, voiced: yes.** Pitch median 240 Hz after post; recipe target about 210 to 225 Hz (the take predates the `[old voice]` cue). Usable; one re-take with the cue (ElevenLabs, his call) if his ear says "too young". |

Direct, on her face (lip flap). Split in its gap after "Beta...?" (0.72 > 0.85 s) so the smile arrives first.

## The shots (frames, 30 fps)

**Shot 1, S7-H** (the H9fa camera, f0-91, one push +6e-4/frame from 1.00), all in-place edits on S1-H9fa:

| Frames (time) | Drawing | What is seen | Heard |
|---|---|---|---|
| 0-17 (0.00-0.60) | **S7-H0** | Hard cut back in: H9fa minutes later, her head down on the tile as in the hook, eyes toward the door, the FAINT pink mark on her LEFT forehead, cheek dry (the hook's tear removed). | very low room |
| 18-23 (0.60-0.80) | **S7-Hi** | in-between: head half lifted | |
| 24-74 (0.80-2.49) | **S7-H1** / **S7-H1-m** | head lifted a little (chin off the tile), eyes on the door at picture left, brows up, lips parted: dazed hope. Lip flap f27-70. Her right hand just visible under her chest. | exhale f27, "Beta...?" f50-70 |
| 75-91 (2.49-3.07) | **S7-H2** | H1 > H2: a 10-frame dissolve on the face only (f75-84): the fond puzzled smile arrives. | silence |

**Shot 2, S7-HC** (close-up on the same axis, hard cut IN at f92 because her face changes size; f92-238, its own push
+6e-4/frame from 1.00):

| Frames (time) | Drawing | What is seen | Heard |
|---|---|---|---|
| 92-192 (3.07-6.43) | **S7-H2-cu** / **S7-H2-cu-a** / **S7-H2-cu-o** | fond puzzled smile, glistening eye (lower lid lightly filled), the faint mark; lip flap f96-193 (closed / aa / half). | "Abhi toh daanta bhi nahi..." f96-140, "ungli kyun hata li?" f158-193 |
| 193-238 (6.43-7.93) | **S7-H3-cu** | short HOLD 1.5: the same smile, eye a little wetter (no drop, no red); 12-frame dissolve on the eye. Nobody comes. Dissolve out to scene 8. | the room only |

Spares (drawn, not in the cut): S7-H2-a, S7-H2-o, S7-H3 (the line and hold on the wide camera), if he prefers no cut-in.

Registration: shot 1 drawings are H9fa with only the head, face and hair pasted back in fixed feathered boxes; the faint
mark was moved with a difference mask so each frame's own brow and eye stay. Shot 2 mouths and eye are pasted in their
own small boxes on S7-H2-cu.

## State ledger

| | The shot |
|---|---|
| Time, light | dusk, minutes after the hook's fall: the hook's light (cool hall, warm line under the door at picture left) |
| Mummy 68 | as in H9fa: faded rose saree, maroon blouse, white hair half out of the bun; NEW: a FAINT pink-red mark on her LEFT forehead above the brow (no swelling; the swollen bump from scene 8), no blood; no tear |
| Door | shut, picture left, warm porch light under it; her eyes on it from H1 on |

## Drawings (12)

Shot 1 (cut `S7-H`): S7-H0, S7-Hi, S7-H1, S7-H1-m, S7-H2; spares S7-H2-a, S7-H2-o, S7-H3.
Shot 2 (cut `S7-HC`): S7-H2-cu, S7-H2-cu-a, S7-H2-cu-o, S7-H3-cu. All Studio `needs_approval`.
Sheet: `board/reviews/s7-frames-r3.png`.

## Every SEE line -> its frame

| Script SEE (scene 7) | Frame(s) |
|---|---|
| The same seat, alone; the long ring; her head comes up | in the HOOK (not repeated, Sourabh) |
| The run and the fall are NOT shown again | nothing of them: scene 7 cuts back to the hook's last framing |
| CUT TO: the floor, silence | S7-H0 (the H9fa framing, silence) |
| She lifts her head | S7-Hi > S7-H1 |
| a red bump on her forehead (no blood) | a FAINT red mark only (Sourabh r3: just after the fall); LEFT forehead, the side this camera sees, every frame; the swollen bump from scene 8 |
| eyes on the shut door | S7-H1 to H3-cu: her eyes on the door, in frame at picture left in both shots |
| And she is smiling | S7-H2 (arrives), S7-H2-cu, S7-H3-cu (close-up) |
| [line] "Beta...? Abhi toh daanta bhi nahi... ungli kyun hata li?" | H1/H1-m ("Beta...?"), H2-cu/H2-cu-a/H2-cu-o (the rest, close-up) |
| HOLD (nobody comes) | S7-H3-cu, 1.5 s |

## Refs

`S0-mummy68-bump`, `S0-hall-old`, and the approved hook frame `S1-H9fa` (the plate).
