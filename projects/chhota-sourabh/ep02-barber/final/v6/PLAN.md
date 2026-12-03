# Final v6: shared plan (builder ep02-v6, 2026-11-28). Brief: `../../V6-BRIEF.md`

Four jobs. Each writes only inside its own folder (and the files named in its brief). 30 fps, 1080x1920.
Every script reads its inputs at run time, so a re-run picks up a changed hair map or timing.

| Job | Who | Folder | Delivers |
|---|---|---|---|
| Opening (clean face, 3 landings, 3 itch beats, 2 inserts, pinned head) + hair look + final join | ep02-v6 (me) | `final/v6/open/`, `final/v6/hair.py`, `final/v6/hairmap.json`, `final/build_v6.py` | `final/v6/open/frames/`, `final/timing.json` |
| Betrayal B: the barber's own FOREARM, boy's shock big | v6-arm | `final/v6/B/` | `frames/f0000..`, `timing.json` |
| Ending + every later face in the v6 hair | v6-end | `final/v6/end/` | `frames/f0000..`, `timing.json`, haired face files |
| Sound | v6-sound | `final/v6/sound/` | `out/final-v6-nomusic-clean.mp4`, `out/preview-sarjo-v6.mp4` |

## Picture timeline (P = the pickup cut, first frame of betrayal A)
| Shot | Frames | Source |
|---|---|---|
| open | about 204 (see `final/v6/open/timing-open6.json` when it exists) | me |
| 02 brush insert, 03W wide, 03c close | 24, 48, 24 (as v5) | `final/build.py` v5 path, faces re-haired by v6-end |
| A pickup + smile | 48 (P .. P+48) | `final/v5/betrayal-frames/f0000..0047`, face re-haired by v6-end |
| B strokes on his own forearm | 80 (P+48 .. P+128); contacts at B+26, B+42, B+58 = P+74, P+90, P+106 | v6-arm |
| C set-down, D looks up at the barber, E looks back at the brush, last shot (08r2: the barber cuts on, cute hurt look) | about 30, 22, 22, 60 (P+128 .. about P+262); 08r1 (front close with tears) is dropped | v6-end |

## Song (source seconds of `final/music/preview/sarjo.wav`, bars in `final/MUSIC-PREVIEW.md`)
No song before the pickup. Source 64.90 ("aaja" word start) = P exactly, so "paas hamaare" (67.37) = stroke 1 (P+74),
"kaahe ghabraaye" (68.43) = stroke 3 (P+106), the second "kaahe ghabraaye" (70.82) = P+178 (start of E), held
"ghabraaye" from about P+7.0 s, fade out over it; the interlude hit (75.05 = P+10.15 s) is never heard.

## Hair (the look every face shares)
`final/v6/hair.py`: `draw(img_bgr_float32, A, level=1.0, skip=())` draws the v6 stuck hair (many short fine hairs with
a highlight, in drifts) from `final/v6/hairmap.json` through the 2x3 affine `A` that maps the opening plate's
landmarks (in the json: amber eye, brown eye, mouth) to the face. Ready about 20 minutes after the start; until then
work on the drawings. Faces must be CLEAN under it: no old hatch clumps (they read as scars or dirt).

## Rules for all (from the brief)
No two-head dissolves (hard cuts; head locked, features only). Brush head above y 1500 of the 1080x1920 frame. Kada
and red thread on the barber's LEFT wrist only. One brush. Eyes brimming at most, never a tear on the cheek. No
em-dashes in any text. Do not call the advisor. Do not start agents. Art: `scripts/codex_image.py` (quality first,
floor 98 % of the weekly limit; 25 % used at the start), in-place edits on locked plates, full size and 360 px check of
every new frame. Report: one short NOTES.md in your folder (what, files, checks, open points), then one line.
