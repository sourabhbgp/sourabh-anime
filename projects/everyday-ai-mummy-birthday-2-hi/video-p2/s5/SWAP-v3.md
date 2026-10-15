# S5 v3: art swap

Art files expected in `media/art/` (DOCTOR.md names). Until a file exists, `make_art_v3.py` writes a labelled placeholder
and lists it in `placeholders-v3.json`: `p2s5-hpon-lift`, `p2s5-pov-hand`, `p2s5-camfeed`, `p2s5-listen2`,
`p2s5-listen2-smile` (the Grid S5-B BR spare, shot 8; falls back to listen2), `p2s5-cut2`, `p2s5-draw-a`, `p2s5-draw-b`,
`p2s5-side2`. Optional: `p2s5-whisper-plead` (shot 4, else whisper). The small-fix sheet's hpon and whisper rug edits
replace `p2s5-hpon-hd.png` and `p2s5-whisper-hd.png` in place.

When the art lands, measure on 40 px gridded full-size crops and set these:
- `make_art_v3.py`: `CAMFEED_CARD`, `DRAW_L`, `DRAW_R`, `SIDE_L`, `SIDE_R` (the card quads the faces are baked onto).
- `make_s5v3.py`:
  - `POV_SCREEN`: the phone screen in pov-hand.
  - `CAM` view centres: his face or the action.
  - `FEED` fractions: card, pens and old card in camfeed.
  - `LISTEN_GLOW`.
- Mummy: the full `card-new-mummy` layer goes on at the 19.35 swap. No outline-only asset exists.

Then, from P2:
```
zsh video-p2/s5/mix_v3.sh && zsh video-p2/s5/sync_render_v3.sh && (cd video-p2/s5/render && npx --yes hyperframes@0.8.78 render --quality standard --output s5-v3.mp4) && .venv-parler... cuts_sheet_v3.py render/s5-v3.mp4 snap/v3-sheet.jpg
```
For the music gate (100 ms / 400 ms levels against the cue sheet), run `.venv-voice/bin/python video-p2/s5/levels_v3.py`.
