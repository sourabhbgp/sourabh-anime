# Plan one scene of reel 13 (planner worker brief): Scene 4, 5 or 6

You are a worker agent. Never call the advisor; if stuck, write what blocked you and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Your scene number is in your prompt.
Do for your scene exactly what was done for Scene 3 before drawing: read `projects/reel13-story-copy/HANDOFF.md`,
`S3-PLAN.md`, `scene3.html`, `ref/ANALYSIS.md` (beat table), `ref/transcript_vocals.txt`, `ref/cuts.txt`.

Scenes (reference times): **Scene 4** = 96.0 to about 117.4 (day three: gold classroom, the bully waits, he hesitates,
the third lid lift shows perfect food, the bully sulks, he tastes it: "I think Mom cooked it differently this time");
**Scene 5** = about 117.4 to 126.5 (flashback, dark kitchen before dawn: alarm clock, knob, burn marks, her face by
the flame eyes closed, the food coming out golden); **Scene 6** = 126.5 to 151 (back at school, long close, tears
fall while he eats, his line; wide two-shot; then the end text card "She lost her sight. Never her way to you." and
black). Confirm the exact scene borders with scene detection (`select='gt(scene,0.12)'` on the band crop) and say
where you put them.

Do:
1. Reference frames per cut (`ref/copy/c<t>.png`, band crop then 1080x555 like the others; two moments where a shot
   changes), the cut table with times, what each shot shows (copy it exactly), the reference lines with times.
2. Hindi lines (romanized, plain spoken, short, our rules: Mummy/Maa says "beta", the boy says "Mummy", no
   em-dashes) as PROPOSALS for Sourabh; for Scene 6 also the end card text in Hindi/Hinglish (a proposal, with the
   English kept as an option). Indian food for the perfect tiffin: parathas and aloo, golden, not burnt.
3. The sheets the scene needs: which approved S0 sheets apply (see `board/konte.json` first cut) and which are not
   approved yet (`S0-class-top`, `S0-kitchen-sun`, `S0-maa-dawn`, ...). If a needed character or place has NO sheet
   (for example the classroom in day-three gold light), say so and propose it; do not draw anything yet.
4. Write `projects/reel13-story-copy/S<N>-PLAN.md` (like S3-PLAN.md) and `scene<N>.html` (like the first version of
   scene3.html: sheets to approve on top, then per cut the reference frames, what it shows, the line). Add your
   scene's cuts to `board/konte.json` (read, change ONLY your scene's cuts, write back in one quick step; other
   planners edit it too, so re-read right before writing and keep every other cut).
Open nothing in a browser. Reply with one line: the page path, the sheets to approve, the number of frames to draw.
