# Brief: r14j, trim scenes 5 to 10 (Sourabh 2026-12-09 morning, after watching r14i)

Worker agent, reel 14 "Darwaza" (branch `reel/14-darwaza`, folder `projects/reel14-darwaza/`). Do not call the advisor.
Read: repo `CLAUDE.md`, `video/r14/R14I-REPORT.md`, `video/r14/CUT-R14I-PLAN.md` (section "Further cuts"; its times
are r14h: r14i = r14h minus 15.97 s after the opening), `video/r14/SPLICE-r14i-cut.md`, `director/R14-S8-PLAN.md`,
memories `fix-only-the-shot`, `cut-safe-keep-emotion`, `new-name-per-render`. Load skills `sound-mix` and `reel-qa`.
Same method as r14i: `cut_r14i.py` / `verify_r14i.py` / `sound/r14/mix_r14i.py` are your templates; base =
`video/r14/darwaza-r14i.mp4` and the r14i stems.

## His notes and decisions
- Target length: 2:10 to 2:15 ("if it gets longer, people skip"). Realistic with his keeps: about 2:19. Get as close as
  these cuts allow; do not cut anything outside this list.
- KEEP the scene 8 gate exchange ("Suno! Mera Beta nahi dikha?..." and "Pagal Dadi!"): it is how viewers understand
  her mind went. Do not cut it.
- Scene 7 floor face: keep only "Beta...?". Cut "Abhi toh daanta bhi nahi... ungli kyun hata li?". Her mouth must be
  closed (no flap) after "Beta...?"; keep about 1.5 s of hold on her face after it (nobody comes), then on.
- Scene 8 shoe beat: "the in-betweens look off" (the polish: her forearm inside the shoe like a sleeve, r14i 1:12).
  Cut the POLISH entirely; keep LIFT (from the trunk) and SET (by the door). If lift > set jumps (the shoe pops
  position) and no clean cut exists, fall back to r14g's old 3.3 s scene 8 shoe beat for that range. Say which.

## Also cut (from the plan's list, r14h times)
1. Scene 6 inside hook echo, whole (1:11.43-1:14.27): open on the boys outside; the thud carries the fall.
2. Scene 5 "next evening" wide: 3.0 > 2.0 s, keep the whole age change.
3. Scene 10 opening wide (2:01.67-2:02.53): open on his finger on the switch.
4. Scene 9 corridor last shot: 1.8 > 1.0 s.
5. Scene 10 finger on bell: 2.0 > 1.5 s (the long ring still runs under her rising).
6. Scene 8 her alone at the gate after the boys run: 2.0 > 1.5 s.
7. Scene 10 switch, his hand falls: 1.6 > 1.2 s.
Never touch: scene 7's face beyond the line cut, his close after "Rakhti hoon", every scene 10 face from "Aa gaya!" to
the last picture.

## Build and checks
- Output `video/r14/darwaza-r14j.mp4`, copy to `~/Desktop/darwaza-r14j.mp4`. Nothing outside the cut ranges changes
  (frames and packets identical, shifted; audio PCM proof), as r14i.
- Sound: no voice take changes, no time-stretch. Score rejoined at pitch-matched points, never on an attack; beds
  crossfaded. -14 LUFS, true peak under -1 dBTP.
- Whisper every remaining line (none lost except the scene 7 words). Strip of every new cut
  `reviews/r14/r14j-cuts.png`; watch each join at phone size (jump cuts, a held drawing jumping, a mouth flapping
  on silence, music jumps).
- No em-dashes; new names only; heavy jobs one at a time (16 GB Mac); delete your scratch renders.

## Report
`video/r14/R14J-REPORT.md`, 10 short lines first (new length, seconds per cut, the S8 shoe choice, what reads weak,
what to look at first with r14j times). Then stop and reply with only its path.
