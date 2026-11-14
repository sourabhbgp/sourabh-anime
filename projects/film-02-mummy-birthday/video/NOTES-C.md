# Block C notes (S6, S7, S8): rough-v2 rebuild, 2026-11-14 (timeline v5, BRIEF-rebuild-v2)

Builder: `video/cuts/S6-01/build_C.py`, now on `video/lib/motion.py` (`import motion as M`): every camera is
`M.cam_keys` (eased, residual drift after the last key, hard cuts entered/left linear, dissolve joins eased, S7-09 the
dead-still one), lights are `M.pool` / `M.scrl` (breathe, flicker with flashes on the `gunfire` events, steady after
ELIMINATED), `M.lamp_breath` on the film clock, `M.adapt_in`, `M.bloom`, `M.grade`, `M.memory`. Only MOTION-DESIGN
section 4 items that need no matte and no new drawing; drawn animation only from drawings that exist. Every event time
comes from `audio/timeline.json` by name. Every frame function is pure in f and was run on handle frames (-12 and
n+11) too. All 24 cuts: 1920x1080, 24 fps, crf 14, no audio, exact v5 frame counts (checked on the files).
Frames: the FINAL rows of `frames/C-s6-s8/FRAMES.md`; `frames/CHECK-1.md` did not exist yet, so no checker fails to
report. Block C frames checked against `LEDGER.md` rows S6-01 to S8-04 (notes below).

cut | frames | built from | method | status
---|---|---|---|---
S6-01 | 60 | S6-01, S6-01-b | push 1.00 to 1.04 (eased both ends: XD in from S5-16); light off on the switch event (3 f); DARK: the last 6 f sink to 0.35 | OK. LEDGER asks for her phone charging on the bedside table (white cable): not in the drawing (no new drawing this loop)
S6-02 | 48 | S6-02-v2 | ADAPT in from 0.35 over 30 f, the moonlit window held bright (a code mask of the bright blue glass); pull 1.06 to 1.00 | OK. Not done: FAN (needs the colour-picked metal matte and hand-set ellipse), optional scooter light pass
S6-03 | 84 | S6-03 | push 1.00 to 1.06; she wakes the phone (face dark, the light comes up once), then SCRL breathe on her face | OK
S6-04 | 96 | S6-04-v2 + the lettered class 2 photo | the whole photo inside the phone (perspective warp at 2x, smooth outline, her fingers on top); push 1.00 to 1.10 | OK. Not done: static shallow focus on the room (needs a phone matte; the drawing's room is already soft)
S6-05 | 108 | S6-04-v2, S6-05-ib2-01..06, S6-05-ib2-end-full | one shot with S6-04 (camera starts on S6-04's last frame): the thumb leaves the edge at f30 and settles on his cheek at f49 (6 drawn in-betweens on threes); lettering visible below the thumb | OK
S6-06 | 84 | S6-06-fix | near-locked 1.00 to 1.04, stops 1.5 s before the cut then drifts; SCRL breathe phone light from below | OK
S6-07 | 84 | S6-07 | pull 1.08 to 1.00 over the whole cut, exit linear into S7-01 | OK. Not done: FAN (matte)
S7-01 | 36 | S7-01 | push enters at full speed; B's game (one game image), muzzle flash per gunfire, hit marker; SCRL flicker on the room with flashes on gunfire; BLOOM 0.20 | OK
S7-02 | 36 | S7-02 | SCRL flicker on his face; a cool pool rises from the lower edge on the phone-buzz event | OK
S7-03 | 68 | S7-03-v2, S7-03-v2-tap-full | bare forearm; our indigo voice-note card, play button under his fingertip, tap on its event; SCRL flicker over the dome and desk | OK
S7-04 | 48 | S7-02, S7-04-mid-full, S7-04-shock-full | grin frozen on "Kya gift diya?", 0.6 s later hands rise (4 f), then shock with both hands on the headphones; camera nearly stopped (1.050 to 1.056); flicker keeps hitting his face | OK. ELIMINATED is not behind him in this setup (monitor on the camera side): it lands in S7-05; a side-on restage is the director's call
S7-05 | 60 | S7-05, -b, -c | headphones on / half / neck around the slide-off event; game: hit flash, then ELIMINATED; light: flicker with the hit flash, then on ELIMINATED steady, falling to 60 % and red-grey over 12 f; last 8 f saturation 1.0 to 0.6; exit eased (BLEACH is the assembly's) | OK
S7-06 | 50 | A: S1-03-b (settled twirl, as LEDGER) | his foreground head and phone blurred as block A does; M.memory 1.0; holds, then push 1.04 to 1.08 from the first echo word | OK. MISSING-MOUTHS: S1-03's mouth set is fitted only to S1-03 (S1-03-b is a laughing, eyes-closed face), so no flap here
S7-07 | 60 | B: S3-02-v2-norang + B's S3-02 mouths | M.memory 1.0; lip flap on L12 (states from the CURRENT voice stem); push from the word | OK
S7-08 | 48 | B: S5-04-fix-n | M.memory 1.0 (same look as the other echoes, QA 18); push 1.04 to 1.10 linear from the first frame | MISSING-MOUTHS: block B dropped the S5-04 mouth patch (visible seam)
S7-09 | 36 | A: H4 | M.memory 1.0, DEAD STILL | OK
S7-10 | 48 | S7-10 | grade back from memory 0.6 to full colour over 14 f; pan to the covered plate; dead game; light steady red-grey | OK
S7-11 | 84 | S7-11-v2, S7-11-v2-lift-full | bare forearm; framed toward S5-13's last frame (z 1.08 at the legal corner); lid lifted on its event; push to 1.17 onto the two kaju katli; steady warm lamp POOL on the thali | OK, KNOWN: not an exact MATCH with S5-13 (dome about 10 % larger and 4 % of the frame off); exact needs a redraw framed like S5-13
S7-12 | 72 | S7-12, S7-12-b mouth/throat | near-locked; swallow f36 to f47; monitor light steady | OK
S7-13 | 96 | S7-13, S7-13-b | pull 1.07 to 1.00, hands on head at f40 (hard swap between the two drawings); exit eased for the XD | OK, KNOWN: the two drawings differ (a pose jump, no GIF drawings exist)
S8-01 | 84 | S8-01 | entry eased (XD); our hands at 11:05, the second hand steps 6 degrees in 2 f on each tick and holds; lamp breath POOL on the wall | OK
S8-02 | 84 | S8-02 | push toward her door; lamp breath POOL | OK. Not done: PLX-G on his door leaf (needs a matte)
S8-03 | 108 | S8-03-v3, S8-03-v3-blink (eyes only) | eyes on her door; warm touch on his door-side cheek grows 0.04 to 0.09, complete as L14 ends, then held; blinks at f30, f84; push 1.00 to 1.09 | OK. Not done: shallow focus on his room (matte)
S8-04 | 96 | S8-04-norangoli | starts on S1-01's last crop (z 1.05, centre 0.529, 0.530: the MATCH), very slow pull to 1.01, exit eased; lamp breath POOL | OK. The fade and title are the assembly's (job 6 not built)

## For the orchestrator

1. **`video/lib/handles.py` bug (blocks every handle):** in `make()`, the loop
   `for j in (0, n - 1): d = float(...)` overwrites `d` (the cut folder), so `encode(os.path.join(d, ...))` fails with
   "expected str ... not float". Rename the loop variable. I did not edit the shared file. My frame functions run on
   handle frames (checked), so `handles.py S6-01 S7-13 S8-01` will work after the fix.
2. **Block B's lip flap reads a stale states file:** `video/cuts/_B/voice-states-24.json` is from 17:06; the voice
   stem was re-timed at 17:29 (it gave all-closed mouths on L12). Block C uses its own fresh copy
   (`video/cuts/S6-01/voice-states-24.json`, `scripts/lipflap.py` on the current `audio/stems/voice.wav`); block B
   should regenerate its file (delete it; `flap_states()` rebuilds it).
3. **FIN vignette for memories:** S7-06 to S7-09 now use `M.memory` (it bakes its own 0.40 vignette); keep the
   assembly's memory vignette low (0.06) so it is not doubled.
4. Not done (need a matte, a new drawing or Sourabh's yes): FAN in S6-02 and S6-07, shallow focus in S6-04 and S8-03,
   PLX-G in S8-02, the exact S5-13 MATCH in S7-11, ELIMINATED behind him in S7-04, the S6-01 charging cable.
5. Still open from before: the moonlit window behind the phone in S6-04/S6-05 (eye-line cheat, Sourabh's call).
