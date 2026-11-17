# Brief: Scene 4 v2 build (worker "build4v2", Opus). Never call the advisor. Do not commit.

Load `reel-sound`, `sound-mix`, `reel-qa`. Follow the NEW `board/S4-PLAN.md` (v2) exactly; research in
`docs/research/timelapse-months-anime-2026-11-17.md`. Start from v1's builder and mix (`anim/S4/build_s4.py`,
`audio/S4/mix_s4.py`, `anim/S4/REPORT-v1.md`). Plates: `anim/S4/work/day.png`, `monsoon.png`, `winter.png`,
`dusk.png`, `night2.png`, `board/frames/S0-window-night.png`, `S0-window-bloom.png` (+ the glass mask). Monsoon and
winter wait for Sourabh's OK in Studio; build with them.
- The fast months: many day/night cycles accelerating through monsoon > October > winter > landing on the bloom, as the
  plan; light changes over big areas under 3 a second (flash safety); the light shafts racing across the room each day;
  clouds as streaks; the razai only in winter. The corner camera push of v1 (to 1.20), desk graded darker by day.
- TITLE: Devanagari "कुछ महीने बाद" + small spaced "A FEW MONTHS LATER" in Tiro Devanagari Hindi (OFL, Google Fonts)
  rendered ONCE as a transparent PNG in headless Chrome (PIL cannot shape Devanagari) per the plan's size/position,
  blur-in on the settled bloom only, hold, fade. Check the Devanagari joins at full size (matras, the conjunct in
  "महीने"). Never print Devanagari in the terminal; write it in files only. If `board/ref/title-ref.png` exists, match
  its look.
- Sound per plan (swell under the speed-up stopping on the first sun, pulses per day, rain/thunder, dry leaves, one
  koel, Simple Duet continuous); scene length per plan (about 7.25 s); update `audio/S4/timing.json`.
- Outputs: `anim/S4/S4-v2.mp4` (+30 fps), `anim/S4/S3S4-join-v2.mp4` (S3's end into S4 v2), `anim/S4/REPORT-v2.md`
  with the technical checks (black/freeze/flash-rate/loudness/dropouts, the text at phone size). One render at a time.
Report in 4 lines, stop.
