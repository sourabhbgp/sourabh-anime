# Scene 3 v5: motion design layers (worker "motion", 2026-11-17)

Code: `layers_s3.py` (new section "v5: MOTION DESIGN", `apply_v5`, on only when `V5 = True`, so v4 rebuilds unchanged)
and `build_slideshow_v5.py` (= v4: same cut, clock, camera, faces patch, audio; output `S3-slideshow-v5.mp4`, numbers
`timing-shots-v5.json`, joins and shots identical to v4's). Flags: `--v4` (v5 layers off, for A/B), `--no-scooter`,
`--scooter-standin`, `--parallax`. Clock: v4 only (`timing-shots-v4.json` + `audio/S3/timing.json`).
Tests: `work/motion-v5/` (one short mp4 per shot, heat maps of |v5 - v4|, full-size crops; `check_v5.py LABEL T0 T1`).
The whole scene was NOT rendered (the orchestrator's job).

| # | Layer | Shot (v4 time) | Status |
|---|---|---|---|
| M1 | dust motes in the sunbeam (few, soft, a few out-of-focus discs, twinkling, only inside the light, people masked) | S3-01, 01b, 02a/b (0 to 8.35) | done; subtle by design (the wall already has drawn sparkles); never on his face |
| M2 | thali steam starts on the clink: fades in 5.78 to 6.30 (before: none) | S3-02a/b | done |
| M3 | her soft shadow on the right desk/wall, slides right and fades 6.55 to 7.30 (appears with the 02a>b swap) | S3-02b | done; soft, low (max 17% darker) |
| M4 | light sweep: one soft diagonal band crosses during each time dissolve, colour turning warm>cool / cool>warm | 7.65-8.35, 19.25-19.95, 28.75-29.45, 41.25-41.95 | done; people of BOTH plates kept out (wide 70 px soft mask: no box edge); the 28.75 one now only on S3-08a (S3-07 being redrawn) |
| M5 | desk lamp breathes (+-4%, the bulb's 2.6 s rhythm), on the lamp, its desk and floor light | S3-03, 03c, 05 (7.65 to 19.95) | done; very gentle |
| M6 | phone glow on his face dips a touch on the stop 12.4 (-7%, back to -2.5% in 0.3 s) then the flicker goes steady | S3-03c | done |
| M7 | far two-wheeler's headlight: a pale slanted band slides right to left over the ceiling and side walls | S3-05 (18.0 to 19.2) | done; him and the window masked |
| M8 | SCOOTER with rider (real sprites, layered: wheels spin with rotational blur, 1/48 s motion blur, soft cast shadow), left to right, centre on 20.05, lane ground y 95%, height 33%, 150% of width per s | S3-06 (in 19.5 to 20.6) | done; enters at the very end of the 19.6 dissolve (the sound's centre fixes this) |
| M8 | 3 leaves fall slowly, sway, turn over (pointed, two-tone) | S3-06 (19.2 on) | done |
| M8 | 3 small birds cross the far sky, wings beating, drawn only on sky (behind leaves and wires) | S3-06 | done |
| M9 | sun flicker on the tarp | S3-07a/b/c | DROPPED for now (orchestrator: S3-07 is being redrawn with a new camera). Code kept: `TARP_07` flag, re-aim `TARP07` polygon |
| M9 | parallax on A's foreground shoulder | S3-07a/b/c | DROPPED (same reason; it was also risky: A's soft out-of-focus edge over the textured trunk). Code kept: `PARALLAX_07` |
| M10 | gas flame flickers (blue pixels only, per-tongue phase); chai pour flows (non-periodic texture moving down inside the orange stream only); slow morning light rays in the top background (chaiwala and the three kept out) | S3-08a/b (28.75 to 34.45) | done |
| M11 | thin rain streaks falling outside the glass, behind the grille bars (dark bars masked), grow from 34.1 over 1.6 s | S3-09 (34.1 to 36.77) | done; low opacity, reads in motion |
| M12 | same scooter at dusk, HEADLIGHT ON: glow at the lens + a pool of light on the asphalt ahead of it, cast shadow; centre 43.0 | S3-12 | done |
| M12 | sky deepens (-11% over the shot, a touch bluer), faint cloud wisps drift, two house windows light up (right window 42.75, small window 44.30), 4 birds fly home behind the leaves | S3-12 (41.25 to 45.6) | done |

## Checks (per shot, v5 against v4 strips at 24 fps)
- Frame-to-frame change: no spikes. Extra change over v4 is under 0.4 everywhere except the scooter passes (about 5,
  smooth ramp over the frames it crosses: a big object moving, not a flicker) and the dissolve sweeps (0.36).
- Heat maps (`heat_*.jpg`): every change sits where the layer belongs; faces untouched (the S3-03c glow change is the
  approved phone glow on the chin/neck area). Heat seen on faces in dissolves was the other plate's layer at blend
  weight; the sweeps now keep both plates' people out.
- Fixed during checks: stepped ghost edges in the scooter blur (now one copy per px), wagon-wheel spokes (rotational
  blur), sweep exclusion box edges (wider mask), rain hidden by the grille mask (threshold), leaves too small, windows
  too faint, headlight sweep too faint.
- Stand-in path tested with the grey shape (`--scooter-standin --no-scooter`), then the real sprites.

## Open
- S3-07 layers to re-aim after the redraw (tarp polygon, sweep exclusions `SWEEP_EXCL["S3-07"]`, then add the plates
  back to the 28.75 sweep).
- The S3-06 scooter shows faintly inside the last 0.45 s of the 19.6 dissolve (its sound is centred at 20.05); if
  unwanted, raise its speed in `SCOOT` (it then passes quicker).
