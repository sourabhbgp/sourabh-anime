# Reel six v5 scene builders: shared brief (2026-10-22)

You build ONE part of reel six "Agli Diwali" in HyperFrames. Work only on your own files.
Read first: CLAUDE.md; .claude/skills/reel/SKILL.md (steps 8 and 9, framing gate, traps, reel four lessons);
.claude/skills/reel/references/scene-agent-brief.md; video/DESIGN.md; ~/.agents/skills/hyperframes-core/references/
sub-compositions.md and determinism-rules.md; the storyboard STORYBOARD-v5.md (your shots, "Changes after critic",
"Orchestrator decisions", "Timing after R1-R6" = THE clock, "Light dies with the diyas"); SCENES-v5.md (approved
script); ART-MAP.md v5 section (panels, patches, registration numbers); media/sfx/v5/timeline.json and
media/voice/timing-v5c.json; the model composition video/compositions/s1-v3.html (how lip flap, blink and face
patches, grain, and grade were done in this reel; reuse its code).
Panels: video/assets/img/v5/ (+ patches/), older Nani art in video/assets/img/s1/.

Rules (Sourabh's, all hard):
- Times come ONLY from the "Timing after R1-R6" table (waveform-measured). Your composition starts at your first
  shot's reel time and is exactly your part's length.
- Sad mode: no stickers, pops, bouncy easing. Long held shots; everything still moves (slow drift, blink, breath,
  flame flicker, smoke, cloth); never a frozen frame. Never warp part of a still: swap drawn poses/patches only.
- Framing: characters at most about half the frame; camera scale at most 1.10x unless the storyboard marks a moving
  shot over its own larger image (mark /* moving-shot */). One camera move per scene, with a reason.
- Lip flap on every on-screen talking line (Nani; Mummy in S1) from the beat wavs (scripts/lipflap.py); phone-side
  voices are heard only. Speaker on screen for their line.
- LIGHT: apply the "Light dies with the diyas" grade as whole-frame filters per year (brightness, saturation, warm
  to cool, tightening vignette); their flat always bright; her eyes and mouth always readable; flame-out = true black
  but the smoke; S7 cold grey day. Panels made before the rule (CF-3, CF-4, CF-6, E') rely on your grade.
- Safe zones: nothing that matters in y < 230, y > 1500, the 60 px side margins, or x > 940 between y 900 and 1500.
  A few diyas sit below y 1480: crop in slightly (within 1.10x) or accept that they are atmosphere, not the count.
- Continuity across every cut: the bag, charpai, stick, shawl, phone (keypad 2019/2022/2026; black smartphone with
  plastic film 2024: if a panel shows the smartphone with a coloured case, recolour the case to plain black
  locally), diya counts 20/10/4/1/0, day/night, who holds what. Year card: a small paper calendar leaf, top-left
  safe area, soft paper turn, our own UI, Baloo 2.
- No em dashes; no Devanagari anywhere.
- Audio: the reel-wide mix is media/sfx/v5/radio-C.wav. For your preview renders, lay your slice of it under your
  scene; the final join uses the one continuous mix.
Verify: video/tools/scene_snap.sh at 6 to 10 times and LOOK at each; lint 0 errors; python3 scripts/check_framing.py
(must pass); render a draft MP4 of your part to out/v5/<part>-draft-1.mp4 with its audio slice. Then reply under
200 words: files, motion summary, snapshot times checked, doubts. Do not spawn agents. Do not commit.
