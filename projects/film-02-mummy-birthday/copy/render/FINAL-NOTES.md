# Film 02 copy: finisher notes (2026-11-15, updated ~01:10)

`render/film02-copy-final.mp4` is COMPLETE except the struggle clip (rough-v2): every scene is on approved art. s5k-call and s5k-hurt (recomposed, doorway picture-right) were APPROVED 00:51 and are used.

## Done (fresh renders, all art APPROVED and current)
- s1, s3, s4, s6, b-s7, s8 rebuilt (`to_wide`, b4 `patch.py`, phones `patch.py`) and rendered. First frame of every shot checked; no black edges, subjects in frame.
- Redrawn faces (twirl, ask, falter, odd, give) did not move: phase-correlation shift 0 against the versions the builders measured, so places/origins stand.
- Mouth sets remade from the current faces: s1a-twirl, s1b-ask, s3h-give, s5r-door (mouth0 = the approved face exactly, soft ellipse alpha; 1 to 3 from a ChatGPT grid via `align_mouths.py cut`; door via `b2work/mouths.py cut`). Checked at 200% on sheets and in the s1/s3 renders: on the lips, no seam, same expression. s3h-wave and s1a-beta kept (art older than their mouth sets, unchanged).
- s7a-freeze was redrawn (closer shot): monitor quad (MON_F), desk phone polygon (DESKPH_F), ckb origin [1579,413] and cgl/cred glows re-measured in `new/derived/b4/build.py` and `panel-map.d/b4.json`. s7b-guilt2 quad still fits.
- Join: `tools/join_final.sh` -> `render/film02-copy-final.mp4`, 1920x1080, 4215 frames, audio 140.524 s. Frames either side of all 8 scene starts checked.

## Second pass (s5k-call / s5k-hurt approved)
- s5k-call re-measured in `b2work/anchors.py` (eyes 456,328 / 504,321, face 480,330, mouth crop centre 492,341); mouth set remade (`b2work/mouths.py prep/cut`, crop box 437,286,110): mouth0 = approved face, set checked at 200%, on the lips, no seam.
- `b2work/b2_build.py` rerun (only the call-related values changed), `to_wide` b-s5 + hook-c, `b2_post.py`, b-s5 rendered, `new/derived/b-frame0-comp.png` = frame 0 of the NEW b-s5 render with the old colour fit (+4.1/+1.0/+2.7), then hook-c rendered. Shots checked: first frames, call mouths in hook-c, door mouths in b-s5.
- Re-joined (4215 frames, audio 140.524 s); joins at 417, 2038, 2670 checked.
- Lip sync: audio loudness per frame vs mouth open/closed in the final at 3 moments (hook call 0.2 and 0.67 s, s1 twirl ~20.4 s, b-s5 door ~17.6 s): mouth opens within about 1 to 2 frames of the voice onset and closes in the gaps. (A cross-correlation attempt was too noisy because of music and camera pushes; this was read by eye.)

## Not done / watch
- Phone plates phone-s4, phone-s6, phone-s7 are checker PASS but have no Sourabh APPROVED file; s4, s6, b-s7 use them (brief said to). Approve or redraw.
- Struggle segment is still the rough-v2 clip (AI scene to be replaced, per brief).
- hk-floor tile-line shift (b2) unchanged.
