# Hook test: Nani at the edge of your screen (locked v10.2, 2026-10-27)

## LOCKED: v10.2 (Sourabh, 2026-10-27): `out/hook-test-v10.2.mp4` (11.30 s); QA `reviews/qa-hook-test-v10.1.md`

v10.2 = the v9.8 timeline below plus: a 10% eased push in the empty first second (the empty room warped to strike 1's
room so the first flash does not jump), a 12% creep onto her eye from P1 into the rush, and NO rewind and NO card: after
the hit, black with grain and her laugh x3 to the end (7.73 to 11.30 s). Backup: ~/Movies/sourabh-anime/.

### The v9.8 timeline (10.93 s)

The sections further down describe v8.7 and are history. The final as built (one clock: `cues.py`):

| t (s) | Picture | Sound |
|---|---|---|
| 0.00 | the dark EMPTY room (H4 with the diya painted out, lifted to luma about 17), slow push | room tone + rain, no thunder |
| 1.00 | strike 1 (FAR): she stands back inside the dark doorway where the diya was (L1 = L1b-2) | thunder1, cut after its flash |
| 1.90 | r2: a brighter flash, the same doorway position | thunder5, the second, stronger roar |
| 2.70 | strike 2 (MID, L2) | thunder3 |
| 3.40 | strike 3 (CLOSE, L3) at the bed; she fades in the dark | thunder4, its roll gone by the fingers |
| 4.50 | the clean new room (grid K4's room, right side from P1), K1 fingertips rise | room tone only |
| 4.60 to 5.27 | K2 to K8: the open hand, touch, curl, grip at the jamb (hard cuts, on threes, short holds) | |
| 5.47 to 5.67 | P1, P2, P3 (the eye on a silent lightning pulse); P4 at 6.17. Peek at 70%, she takes about half the screen | room tone only (no peek thunder) |
| 5.97 | (P3) | "Beta..." |
| 7.40 / 7.53 | the rush onto her eye / the hit | the only hit |
| 7.73 | black, the laugh x3; 8.73 rewind; 9.73 "3 din pehle..." | laugh, its tail reversed under the rewind |

Layout: K and P panels play in one layout (P at 70%, K at 0.86 of that so the hand keeps its size), placed by the room,
the jamb fixed as the screen edge; the old K3 room fills above the panels with a 90 px seam (`matte.py`, `render_hook.py`
`kp_frame`). Every drawing change is a hard cut. No diya anywhere. Every thunder crack lands on its flash; no thunder
without light. Rejected along the way: v9.6 (roars without flashes, thunder from frame 0), v9.9 (strikes spaced 1.4 s,
13.1 s long). Known open items: the eye's slight halo, K1's fingertips under the bottom bar for a few frames.

Sourabh's hook, built as a test before any script. Goal: the VIEWER gets scared; Nani whispers "Beta..." to the person
holding the phone, and the hook ends on her low laugh three times, going away. Output: `out/hook-test-v8.7.mp4` (9.57 s).

History: v1 (a reel card with UI and a round glow) read funny; v2 to v7.1 built a feed post she climbed out of (QA and
taste rounds in `reviews/`). v8 (Sourabh + coordinator) dropped the post, the push-back and the ceiling: the hook is
full screen the whole time, and the second half is the left-edge grip from `ideas-chatgpt-screen.md`: the frame's left
edge IS the viewer's phone edge, and her fingers curl round it.

## Picture (1080x1920, 30 fps)

- v8.6 (more ghost): L1..L3 (hair over the face, one milky eye, grey skin) replace H1..H3 in the lightning; L4 (her head round the left edge, no hand) is the peek; the K hand is ash grey with long nails. Room panel H4 stays for the empty room. Earlier room panels H1..H4 (dim cold lightning, no window glare): H1 doorway, H2 halfway, H3 leaning in at the bed.
- Lightning rule (Sourabh): she stands in the dark the whole time and is seen only while a flash lights the room. Each
  dark frame is that position's own lit picture at a low exposure on a cool floor (`matte.dark_of`), mean luma 13,
  her saree +5.7 / +7.9 / +7.3 over the wall; never the empty room. Flickers `cues.FAR / MID / CLOSE` (2 pulses, 3, one
  brief brighter frame plus 2 aftershocks); the peak is a cold blue brightening of the drawn light (1.1x, close 1.3x).
- The room change (bed room H to the J room) is a hard cut inside the darkest frame (both at about luma 8), never a
  dissolve between two room drawings; she is gone when the room comes back.
- v8.4 the grab: eight hand-drawn key frames K1..K8 (tips appear, slide out, touch down, bend, wrap, full grip,
  squeeze with bangles, dig in and pull). Each hand is cut out of its panel (the clean room is the per-pixel minimum
  over the eight panels; the hand is what is brighter, plus its red bangles, filled to the left border) and laid over
  the J room with the panel's left border on the frame's left edge, scale 0.92 (v8.6: smaller and sharp), top at y 620 (K8 lowered 84 px to line up with K7).
  On twos: K1 to K5 three video frames each with 2-frame soft dissolves, K5 held 0.25 s, K6 (squeeze) 0.3 s, K7 0.25 s,
  K8 (the pull, 8 px right over 6 frames) held into the peek; a 1 to 2 px tremble on the holds. Starts 2.43 s.
- v8.7 the peek is drawn WITH the hand: P1..P4 (hair edge, top of head, half face with the white eye, tilt), cut out against the clean K room (a solid silhouette of what differs) and laid on K8's hand: their hand is a redraw, matched to K8 by a uniform scale and shift search (K8 = 1.12 x P + (-30, -130), IoU 0.72); K8 -> P1 and each P step on a 2-frame dissolve. P1, P2 four frames each, P3 (the eye) on the lightning at 4.30, P4 at 4.80; the rush zooms on P4's eye. Her hair fades out between y 300 and 235, under the app's top bar. All layers are uniform scale (K 0.92, P 1.03).
- (v8.3 note) The J4 face layer was 1.55x about the left edge; v8.6 uses L4 at 0.95, 70 px in, its milky eye at y 420, behind the hand; the rush zooms on that eye.
- The face layer is 1.55x about the left edge (Instagram on tall iPhones crops about 48 px off each side):
  every finger reaches at least about 190 px into the frame. The bangles now sit at about y 1500 to 1580.
- The peek: J4's face (`J4face.png`, cut from J4 without its own hand) slides out from behind the edge over 12 frames
  (4.60 to 5.00), behind the hand; on its arrival the lightning: one cold whole-room pulse (room to about luma 24), a
  dip, a smaller pulse, then her face settles at the held level (eye, bindi, hair readable).
- Grain over the whole frame last (new seed per frame), including the black.

## Timeline (as built; one source: `cues.py`)

| t (s) | Picture | Sound (`SOUND-PLAN.md`, `media/sfx/hook-v2/`) |
|---|---|---|
| 0.00 | strike 1, far (H1), lit on frame 0; one slow 6% push across the room until the fingers | room tone + rain; thunder 1 |
| 0.37 | strike 2, mid (H2) | thunder 3 (fades to -20 dB within 0.12 s after its flash) |
| 1.07 | strike 3, close (H3); then H3's dark frame (her faintly there) | thunder 4, its roll dying out in the dark |
| 1.53 | H3's dark frame sinks to near-black (0.3 s) | rain fading out |
| 1.83 | hard cut in the darkest frame to the empty J room, which rises to its dark level (0.6 s) | near silence (room tone) |
| 2.43 | her top finger round the left edge | room tone only |
| 2.93 | the second finger (only it fades in) | |
| 3.43 | all four fingers and the bangles: the full grip, held 0.8 s | |
| 4.23 | J4: her face peeks round the edge on the lightning pulse, dip, smaller pulse; then held; slow 4% push on her eye | a soft distant thunder, ending before "Beta" |
| 4.53 | (J4) | "Beta..." (dry, highpass 120 Hz, "Be" +5 dB) |
| 5.40 | (J4, push creeping) | 0.55 s of room tone only |
| 5.97 | THE RUSH: 4 accelerating zoom frames centred on her eye | |
| 6.10 | last frame: her eye at 5x, rendered sharp from the panel, 2 frames of shake, held 6 frames | the ONLY hit, cut dead at the black |
| 6.30 | black 1.0 s with grain | the laugh x3 (`laugh-3b-triple.wav`, from 6.27) |
| 7.30 | VHS rewind 1.0 s back through the hook | the laugh; its last 0.4 s reversed |
| 8.30 | "3 din pehle..." in Baloo 2 800, 1.2 s | the third laugh fades |

## Measured (`measure_hook.py`: mono mix of the MP4's audio, phone band 250 Hz to 8 kHz, loudest 200 ms RMS, 25 ms hop)

"Beta" -15.1 dBFS ("Be" -21.8, "ta" -16.5 as 0.2 to 0.3 s RMS), the hit -6.4 (+8.7 over "Beta"), the loudest
thunder -13.5 (the hit +7.2 over it), the peek thunder -22.1, laughs -11.3 / -18.5 / -25.0, the gap before the hit
-45 dBFS full band. ebur128: -14.9 LUFS integrated, LRA 13.4 LU, true peak -1.3 dBTP.

## Sound rules

No music. No synthesized tonal or sweeping effect (no creak, slam, stinger, whoosh, whirr); nothing moves in pitch,
wobbles or loops. One loud hit only, after near silence. The hit stays the loudest event in the phone band, at least
8 dB over "Beta" and 6 dB over any thunder. Master: fixed gains (room, rain and thunder lifted 5 dB, `AMB_LIFT`) and a
true-peak limiter; a plain gain toward -14 LUFS may push the hit up to 3.5 dB into the limiter (`MASTER_PUSH`) only
while those margins hold.

Build: `mux_hook.sh` -> `out/hook-test-v8.7.mp4`. Scripts: `matte.py`, `fix_art.py`, `render_ui.sh` + `ui/`,
`cues.py`, `render_hook.py`, `make_sfx_v2.py`, `mix_hook.py`, `measure_hook.py`, `contact.py`, `lightning_sheet.py`.

## Exceptions, written down so QA judges them as choices

- The rush onto her eye fills the frame: deliberate, the scare.
- Hard cuts are the language of this hook, not dissolves (only the new finger and the peek fade in, over 3 frames).
- The dark frames are intended: dark but visible.
- The fingers and the held face are lit without a flash (decision for Sourabh: QA v8.1 issue 6).
- Her mouth is not on screen and does not move under "Beta...": the voice is in your head.
