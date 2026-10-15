# S1 v13: art swap and re-render

State on 2026-10-07 14:45: every new panel AND the approved clang had already landed when the build ran, so draft 1
(`render/s1v13-draft1.mp4`; draft4 = the flashback removed, the crash tightened) uses the real art. Nothing is a placeholder now (`placeholders.json` = []).
`sync_art.py` copies the art on every run. A panel whose file is missing gets a labelled placeholder under the final name.

| Composition image (`video/assets/img/...`) | Art file it is copied from (`media/art/...`) | Shot |
|---|---|---|
| `p2/p2s1v13-room-wide.png` | `p2s1v13-room-wide-hd.png` | 1 |
| `p2/p2s1v13-window.png` | `p2s1v13-window-hd.png` | 2 |
| `p2/p2s1v13-bed-foot.png` | `p2s1v13-bed-foot-hd.png` | 3 |
| `p2/p2s1v13-bed-side.png` | `p2s1v13-bed-side-hd.png` | 4 (eyes open) |
| `p2/p2s1v13-bed-half.png` | `p2s1v13-bed-half-hd.png` (E1) | 4 |
| `p2/p2s1v13-bed-closed.png` | `p2s1v13-bed-closed-hd.png` (E2) | 4 |
| `p2/p2s1v13-bed-wet.png` | `p2s1v13-bed-wet-hd.png` (E3) | 10 |
| `p2/p2s1v13-bed-startle-wet.png` | `p2s1v13-bed-startle-wet-hd.png` (E4 face on E3, `make_startle_wet.py`; re-run it if E3 or E4 is redrawn) | 11 |
| `p2/p2s1v13-door-dark.png` | `p2s1v13-door-dark-hd.png` | not used since draft4 |
| `p2/p2s1v13-rise-mid.png` | `p2s1v13-rise-mid-hd.png` (landed 15:30, in use since draft7) (art after 9:16 PM: half sitting up, propped on one elbow, blanket sliding, eyes on the door; same camera as bed-side). Until it exists there is no rise shot: startle-wet cuts straight to sit-talk at 5.57 and the call starts at 5.82. When the file lands, `make_s1v13.py` switches automatically: rise-mid 5.47 to 5.70, sit 5.70, call 5.90. Re-check the `rm` origin in `MOVES` | rm |
| `p2/p2s1v13-sit-talk.png` | `p2s1v13-sit-talk-hd.png` | sit (5.70), freeze: REDRAWN 15:30 (matching room, braid left), mouths box 590 710 360 |
| `mouths/p2s1v13-sit-talk/mouth0..3.png` | `mouths/p2s1v13-sit-talk/mouth0..3.png` (box 540, 860, 400) | 13 |
| clang (audio) | `media/sfx/clang/clang-through-door.wav`; if missing, `sfx/clang-placeholder.wav` | 11 |

Reused as they are: P2 `video/assets/img/p1/` s5r-door, s5r-angry-b (+ s5r-angry-scr, s5-game), hk-grip, hk-open,
hk-floor, plus hk-spoon and hk-open-hand (copied from P1 `video/assets/img/v9c/`); mouths `s5r-angry`.

If a panel is redrawn, keep the file name. If `sit-talk` is redrawn, re-cut its mouths and put the new crop box in `FACE`
in `make_s1v13.py`. If a face moves, update its `MOVES` origin and `MOON` glow there too.

## Narrator (draft5)

`media/voice/s1n3/approved/narr-short.wav` (the link part removed) plays at NARR_AT. After a 0.6 s pause (`NARR2_PAUSE`) comes
"Ek ghanta pehle..." from `media/voice/s1n2/approved/ek-ghanta-pehle.wav` (take B, the creator's pick), and the text lands
on its speech onset. If that file changes, `NARR2_WAV` in `make_s1v13.py` re-measures the onset, the length and DUR.

## The one command (from P2)

```
zsh video-p2/s1v13/sync_render.sh && (cd video-p2/s1v13/render && npx --yes hyperframes@0.8.78 lint && npx --yes hyperframes@0.8.78 render --quality standard --output s1v13-draft2.mp4)
```
Then: `.venv-parler/bin/python video-p2/s1v13/cuts_sheet.py render/s1v13-draft2.mp4 snap/draft2-sheet.jpg` (run it from
P2 with the repo's venv path). For the framing gate on this scene alone, copy `video/compositions/s1v13.html` into a
scratch `video/compositions/` folder and point `scripts/check_framing.py` at that folder. The full-project gate fails on the
pre-existing `s5.html` (1.101, 1.1645).

`p2s1v13-head-lift-hd.png` (landed 15:30) is NOT used. It is drawn from a wider camera than bed-side, so a 4-frame flinch would jump the framing twice.
