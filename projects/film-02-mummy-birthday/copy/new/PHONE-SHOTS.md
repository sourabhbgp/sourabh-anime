# Phone-screen shots, 16:9 (phones agent, 2026-11-15)

Rule for all: a drawn close plate (our style, film 02 cast), phone three-quarter and tilted, blank flat screen; the UI is
composited into the screen with a 4-corner homography (CSS matrix3d), fingers in front via a cut-out front layer
(colour key of the blank screen), plus a faint glass sheen and screen glow. No flat UI rectangle, no vector hands.
Posted timing, moves and element entrances unchanged (the composition timelines drive the same ids).

| Shot | Camera | Plate |
|---|---|---|
| S4 shot 1 (fs, 0 to 3.0 s; cards 0.3 / 1.4 / 2.5) | over her LEFT shoulder, close, chest height, looking slightly down at the phone in both hands; phone on the LEFT third, tilted about 12 degrees, screen about 55 % of frame height; her bangles and the rani-pink pallu edge at bottom left; behind on the RIGHT third, soft (depth of field): him at the sunlit window on his own call. Same axis as the approved ots (s4i-ots), one step closer | NEW `phone-s4` |
| S4 shot 3 (ots, 5.0 to 7.9 s) | approved art s4i-ots kept; screen refit with a true 4-corner quad, front layer re-cut, sheen | s4i-ots (approved) |
| S6 shot 4 (fs, 6.4 to 9.35 s) | her POV from the pillow, as the approved s6a-thumb: phone in her right hand, tilted, screen about 55 % of frame height on the left-centre, bed and lamp-lit side table soft behind. Thumb resting on the phone's right edge, OFF the screen, so the class 2 photo reads whole | EDIT of s6a-thumb -> `phone-s6` (only the thumb region pasted back) |
| S6 shot 5 (th, 9.35 to 12.0 s) | the same plate and camera; her thumb now on his cheek (the approved s6a-thumb). The cut becomes a 4-frame fade of the thumb under the continuing push | s6a-thumb (approved) |
| S7 shot b (b-s7 0.80 to 3.15 s, Neha's voice note) | close, low over the desk edge, his right hand from the right edge (navy sleeve, mustard cuff), index finger on the play button; phone flat on the desk, three-quarter, on the LEFT third, screen about 45 % of frame height; the steel dome and lamp soft behind | NEW `phone-s7` (fallback: approved s7a-phone with the refit quad) |

Checked and not phone shots: hook-c and b-s5 (monitor game screen, b2), s8 (monitor, b4), b-s7 a/c/h (desk phone
lit face down / monitor, b4).

## Wiring (all in `new/derived/phones/`)
- `fit.py`: screen corners from the blank screen (line fits on the edge that borders the dark bezel, so fingers and the
  notch do not bend it) + the front layer (screen keyed out, fingers and palm kept, soft edge).
- `s6_plate.py`: shot-4 plate = approved s6a-thumb with only the thumb region of phone-s6 pasted back (corners match
  within 0.6 px); also the soft thumb layer for shot 5.
- `build.py` (.venv-parler): fits, front layers, matrix3d, photo/button placement -> `data.json`. Rerun if a plate changes.
- `patch.py` (python3): rewrites the shots in `video/wide/{s4,s6,b-s7}.html` (UI, front layers, kb origins in the
  shim config, s4 ots drift damped to xy [0, 0.55] (it opened a 40 px black band), s6 continuous push + thumb fade).
  Order: `to_wide.py <sid>` -> (b-s7: b4 `patch.py`) -> `phones/patch.py <sid>` -> `tools/render.sh <sid>`.

## Result (renders 2026-11-15 00:3x: render/s4-wide.mp4, s6-wide.mp4, b-s7-wide.mp4)
- S4 shot 1: wish text about 35 px; cards slide in at 0.3 / 1.4 / 2.5. Shot 3: same UI on a true quad, screen-off at 6.9.
- S6 shots 4+5: one plate, the push runs through the old cut; the thumb arrives in 4 frames at 9.35 (2 frames show a
  soft double thumb; drawn in-betweens would remove it, about 1 image). Thumb lands on his cheek and mouth as posted.
- S7 shot b: play button under his fingertip; tap ripple, play/pause, waveform fill and timer as posted; "Neha" ~40 px.
- Open: Sourabh approves phone-s4, phone-s6, phone-s7 on the live page (checker PASS on all three).
