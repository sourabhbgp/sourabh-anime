# Brief: independent cinematography research, composition and frame space (2026-12-04)

Never call the advisor. Time box: 50 minutes. You are a researcher, not an artist: draw nothing, change no frames.

## Why
Sourabh keeps catching composition faults by eye in reel 14 (Darwaza) frames, and asked for independent research on
cinematography: "how to place the object and everything... in which position... how much frame should be given to
the person or place". Faults he caught today, all in `projects/reel14-darwaza/board/frames/`:
- S2-01a/01b: young Mummy tiny (~15 % of the frame height) in a wide hall: "on a phone, too small".
- S2-01c/01d: she walks straight at the camera: he did not like it; the viewer must see WHERE she is going (the door).
- S2-01e/01f: side view, she looks back over her shoulder at the camera while opening the door ("looking backward").
- S2-00a (first version): she walks parallel to the back wall: it does not read that she is going to the door.
- S2-00a/00b: a floor-level camera kept for a match cut: the empty floor takes ~50 % of the frame.
Earlier rules (memory): giant faces filling 70-80 % rejected; figure about 50-65 % of frame height wanted; the room
must stay visible; nothing important in the bottom 20 % or right 13 % (Instagram UI).

## Read first (what we already have, do not repeat it)
- `.claude/skills/cinematic/SKILL.md` (+ SOURCES.md), `.claude/skills/reel-direction/SKILL.md`
- `docs/research/composition-from-reference-reels.md`, `docs/research/camera-and-cutting.md`,
  `docs/research/filmmaking-shorts.md`, `docs/research/direction-learning/` (skim)
- `~/Desktop/ai-filmmaker/` (Sourabh's own filmmaking course and notes: look for composition, framing, blocking)

## Research (web: use WebSearch / the web-fetch agent; cite every source)
Focus on what is MISSING above, for VERTICAL 9:16 phone video and anime/2D film:
1. Shot sizes in 9:16: how much of the frame height the subject takes per shot size (wide, full, medium full,
   medium, medium close, close), and when each is used; how vertical changes this vs 16:9.
2. Headroom, lead room / look room / walking room, the line of action and screen direction (where a character
   walking to a goal must be placed and face; why walking straight at the lens or parallel to the back wall fails).
3. Frame space division: how much floor vs wall vs ceiling, horizon placement, camera height (eye level, chest,
   hip, floor) and what each does; when a low camera is right and when it wastes the frame.
4. Placing objects and set dressing: the goal object (door, phone, switch) in the frame with the character;
   foreground / midground / background layers; leading lines; negative space used on purpose vs empty space.
5. Blocking: where the character stands relative to the door/prop and the camera so the action reads in one look;
   staging in depth; over-the-shoulder rules; a character's eyes and body pointing at the goal.
6. How anime directors (e.g. Kyoto Animation, Makoto Shinkai, Mamoru Hosoda, Satoshi Kon layouts) compose
   domestic interiors; the layout (genga layout) sheet idea.
7. Phone-specific: what reads at phone size; Instagram/TikTok/YouTube Shorts UI safe zones in 9:16 (pixel boxes).

## Deliver
1. `docs/research/composition-9x16-2026-12-04.md`: findings with sources, short and concrete (numbers where they
   exist), and for each of the 5 faults above: which rule it broke and the right framing.
2. A ready-to-merge section for the cinematic skill: `docs/research/composition-skill-section.md`, max 60 lines:
   "Composition and frame space (9:16)" with numeric rules + a 10-line per-frame checklist that an art brief and a
   frame checker can apply mechanically (subject % height, headroom, look room, goal object in frame, floor share,
   camera height, layers, safe zones, eyes and body to the goal, no looking at the lens unless meant).
Do not edit the skill files yourself. Reply in the pane: the two paths and the 5 most important rules in one line each.
