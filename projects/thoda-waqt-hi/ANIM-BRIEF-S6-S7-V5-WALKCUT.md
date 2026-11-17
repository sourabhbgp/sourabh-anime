# Brief: Scenes 6+7 v5: the walk cut on the gate touch (worker "walkcut", Opus). Never call the advisor. Do not commit.
Sourabh (23:38) on `anim/S6-S7/S6S7-v4.mp4`: v4 made the walk FASTER (it started at walk clock 0.75 and/or was
retimed): wrong, "everything was fine before". Also v4 still shows the gate opening and him going through.
Do: the walk exactly as approved in v3 (`S6S7-v3.mp4` 0-2.5 s: same start, same speed, same drawings
`anim/S6-S7/moves/walk/frames/`, chart.json), and END the S6-01 shot on the first drawing where his RIGHT HAND
TOUCHES the gate while the gate is still CLOSED (his screenshot: him at the gate, hand on the bar, gate shut). No
drawing after that (no gate opening, no stepping through). Cut straight to S6-02 (the feet, 0.69 s as v4). Everything
from S6-02 on = v4 (warm smile, kitchen, ending, Mummy's blink).
Audio: start from v4's audio build (`audio/S6-S7/mix_s67.py` END_V=E1 V6=1, `timing-v6.json`, `S6S7-v6-E1short.wav`;
REPORT-v4.md "Audio v6"): the walk section must follow the new walk length (v3's walk timing up to the touch); gate
sound = the touch/latch on the touch drawing (no hinge swing); the one music splice re-placed to land on the S6-01 >
S6-02 cut (bar-aligned, chroma-matched, equal-power, no fade, no hard cut mid-phrase); from the hall line on identical
to E1 (null test, shifted). Write `S6S7-v7-E1walk.wav` + `timing-v7.json`, listening page `audio/S6-S7/listen-v7.html`.
Render `S6S7-v5.mp4` + `-30fps` + `S5S6-join-v5.mp4`, scripted checks, `REPORT-v5.md` (say the new length), and a
strip of the walk's last 8 drawings + the cut. RENDER LOCK (anim/RENDER.lock). No Modal. Report in 2 lines.
