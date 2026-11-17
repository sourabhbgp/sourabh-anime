# Picture QA of one range of Thoda Waqt S1-S5 (parallel worker; REPORT ONLY, change nothing)

Repo root `/Users/sourabh/Desktop/sourabh-anime`, project `projects/thoda-waqt-hi` (P below). You are one of 5 parallel
picture reviewers; another session does audio, loudness and the 30 fps file. Never call the advisor. Never edit,
render, commit or delete anything outside your own folder `P/anim/JOIN/work/qa15/<PART>/`.

File under test: `P/anim/JOIN/thoda-waqt-S1-S5.mp4` (1080x1920, 24 fps, 3110 frames, 129.583 s). Join map (film time):
S1 0 to 36.458 (hard match cut at frame 875) | S2 36.458 to 64.417 (dissolve 64.067-64.767) | S3 64.417 to 110.017
(S3 file clock 0 = 64.417; dissolve 109.667-110.367) | S4 109.667 to 117.267 (dissolve 116.917-117.617) | S5 from 117.267
(S5 file clock 0 = 117.267) to 129.583. Details: `P/anim/JOIN/JOINS.md`, `P/anim/JOIN/REPORT.md` (re-verify, do not trust).
Script: `P/script.md` (Hindi in Devanagari: never print Devanagari in your output, romanize). Voice line timings:
`P/audio/S1/timing.json`, `P/audio/S2/timing-v12.json`, `P/audio/S3/timing.json`, `P/audio/S4/timing.json`,
`P/audio/S5/timing.json` (scene clocks; convert to film time with the offsets above; for S1 and S2 confirm the clock
against the scene's own REPORT, e.g. `P/anim/S1/REPORT-*.md`, `P/anim/S2/REPORT-v12.md`). Shot timings:
`P/anim/S2/timing-shots-v12.json`, `P/anim/S3/timing-shots-v5.json`, `P/anim/S4/timing-s4-v4.json`,
`P/anim/S5/timing-s5-v1.json` and the scene REPORT files.

Load and follow these skills: `reel-qa` (sections 2, 3 and 5 are yours), `continuity-check`, `reel-expression` (review
part only). Rules from Sourabh to check against:
- Mouths frame by frame: every talking stretch gets a mouth strip of every 2nd frame; closed in silence, open on
  syllables, one mouth style per shot.
- Blinks only where they hide a same-face picture change (plus at most one expressive slow blink per scene); no idle blinks.
- Laughing/happy faces keep eyes OPEN (no closed crescents on held frames).
- Hands at full size: crop every hand 1:1 (no resize) in every shot, count fingers, thumb side, grip physics, arm from
  the right shoulder; heads about 1/7 of body. Dark shots: lift gamma before judging.
- Sad beats: no random smiles; transitions smooth; no dissolve between two drawings of one face (double nose/jaw);
  every shot moves (no dead still over about 1.5 s, including scene ends).
- Any on-screen text: spelled right, readable on a phone, bold readable font, not over a face, at least 1.2 s, no
  em-dash, inside the safe zone. No sticker-style labels/counters.
- Instagram safe zones on 1080x1920: top 230 px, bottom 420 px, right 140 px between y 900 and 1500, 60 px sides. The
  point of each shot must not sit under them. Frame 0 of the film carries the preview.
- Continuity across every cut: who holds what, clothes, wet/dry hair and clothes, props (phone, cup, plate, glass),
  set, light/time of day; left/right hands from the master wides.
- Nothing private on screen (no real names, numbers, chats readable on a phone screen).

Method (keep it light: the Mac has 16 GB and 4 other reviewers run; use `ffmpeg -threads 2`, extract only your range,
JPEG not PNG except 1:1 crops): 2 fps contact sheets of your range (`fps=2,scale=270:-1,tile=6x3`) and look at every
sheet; every cut/dissolve: every frame from 6 before to 12 after (whole length for dissolves); faces at 2x every 3rd
frame in emotional beats; mouth strips on every line; 1:1 hand crops per shot; a frame-difference pass (e.g. ffmpeg
`select` scene score or python numpy) to find pops, held/doubled frames and near-stills in your range.

Write `P/anim/JOIN/work/qa15/<PART>/FINDINGS.md`:
1. Issues table: `# | film timecode | scene/shot | severity (blocker / should fix / nice to have) | what is wrong |
   proof path (frame or strip in your folder) | exact fix`. Blocker = broken/blank/frozen frame, continuity break,
   wrong text, anatomy error on a focus action, mouth moving in silence on a held face, face-over-face dissolve.
2. Say-see table for every spoken line in your range: `time | words (romanized) | on screen | MATCH/EARLY/LATE/MISMATCH`.
3. One line per hand per shot (pass/fail), one line per cut/dissolve (pass/fail).
4. What is genuinely good (keep).
Be strict and concrete; "probably fine" is a fail until checked. Reply to the orchestrator in under 150 words: counts
by severity and the top issues with timecodes.
