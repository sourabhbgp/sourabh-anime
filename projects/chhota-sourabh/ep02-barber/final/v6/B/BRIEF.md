# v6-arm: betrayal B, the barber brushes his own FOREARM (time box 55 minutes)

Read `../PLAN.md` and `../../../V6-BRIEF.md` (point 6) first. Load skills `reel-art`, `hand-action`, `reel-expression`,
`continuity-check`. Do not call the advisor, do not start agents.

## Why
v5's B shot (`../../render/f0280..f0351`, plate `board/frames/S1-05r1.png`, built by `betrayal-test/build2.py` and
`final/v5/build_betrayal5.py`) has the barber's left forearm folded across his own chest and the brush up at the
elbow against his body: Codex blind read it as "his armpit". The boy's shock face is tiny in the wide.

## Build: 80 frames, `final/v6/B/frames/f0000.png .. f0079.png` (1080x1920)
- **The arm:** the barber holds his LEFT forearm (steel kada + red thread on that wrist) straight out, level, palm
  down, well AWAY from his body, with clear background (wall or bench) above and below the whole forearm. The brush in
  his RIGHT hand strokes along the top of it from wrist to elbow, three strokes, cut hair flying off each one. Nothing
  near the armpit, chest or shoulder. He looks at his own arm, absorbed; he never looks at the boy.
- **Beats (frame in B):** 0 to 25: the forearm comes out and the brush comes down (2 to 3 drawings; the boy still has
  his hopeful pickup smile, chin up, waiting). Contact 1 at 26, contact 2 at 42, contact 3 at 58 (the song's words land
  on them: do not move them). The boy: smile until contact 1, frozen stun 2 to 4 frames after it, then the big shock
  (eyes wide, jaw dropped), held to the end.
- **The shock must read at 360 px:** choose (a) a closer framing for the whole shot (the boy's head big in the
  foreground, about a third of the frame width, the forearm and brush across the middle of the frame), or (b) the wide
  plus a hard cut to a shock close-up of the boy (about frames 32 to 52, drawn sharp from a crop of the wide, contact 2
  heard off screen) and back for contact 3. Pick what reads best; (a) is the stronger picture if it draws cleanly.
- Joins are hard cuts: from A's last frame (`../../v5/betrayal-frames/f0047.png`: pickup wide, he smiles) and into C
  (`../../v5/betrayal-frames/f0120.png`: set-down wide). Same clothes, kada, brush, chair, cape, room.
- Method: one locked plate; each arm state a Codex in-place edit of the sharp key, composited with tight limb mattes
  (hand-action skill); face changes are features only on the locked head. Hair particles as in `build2.py`.
- Refs: `board/frames/S0-barber-B.png`, `S0-barber.png` (it has the left forearm level), `S0-brush.png`,
  `S0-boy-barber.png`, `S1-05r1.png` (room, style, both characters). Boy's faces must be CLEAN of old face hair; the
  hair goes on with `../hair.py` (see PLAN; until it exists build with clean faces, then re-run).
- Brush head above y 1500. One brush.

## Check, then report
Full size and 360 px check of every drawing (count hands, fingers, kada side, one brush). Codex blind on a strip of
the B frames ("what does the barber brush?", brief alone in a scratchpad folder, `codex exec --skip-git-repo-check ...
</dev/null`) until it says his forearm or arm. Write `timing.json` (`frames`, `stroke_contacts`, cut frames if any),
`build_B.py` (re-runnable), `NOTES.md`, `look/strip-360.jpg`. Reply with one line.
