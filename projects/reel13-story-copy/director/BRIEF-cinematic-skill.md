# Job: write the `cinematic` skill (one place for our cinematography rules)

You work alone, write files, then stop. Do not edit any other skill, doc or project file. Do not commit.
Plain simple English, no em-dashes, no Devanagari.

## Why

Sourabh (2026-11-28) wants our films "very cinematic": not the face every time; body language, different camera
angles and body positions; slow when we show feelings; the Japanese directors' way. Our cinematic knowledge is
scattered across several docs. A director and a QA critic need ONE skill to work from and to check a shot plan against.

## Sources (read all; they hold most of it)

- `.claude/skills/reel-direction/SKILL.md` (staging, 9:16, holds, joins; do NOT duplicate it, link to it)
- `docs/research/sad-emotion-visuals.md` (ma, pillow shots, Kore-eda, Shinkai, mono no aware, recipes)
- `docs/research/camera-and-cutting.md` (shot lengths, holds, moves, rules)
- `docs/research/composition-from-reference-reels.md`, `docs/research/pov-eyeline-storytelling.md`
- `docs/research/direction-learning/*.md`
- `/Users/sourabh/Desktop/ai-filmmaker/research/filmmaking-course-2026-11.md` Modules 1, 3, 4, 5, 6 (read only)

Then fill the gaps with a SHORT web search (WebSearch, standard mode, at most ~8 searches): how Japanese directors
show feeling through the body and the frame instead of the face: Ozu (low camera, pillow shots, backs), Kore-eda
(objects, hands, food, space), Takahata (Grave of the Fireflies: restraint, small gestures), Shinkai (light,
weather, empty places), Hosoda (static frames, wide shots for distance), Kurosawa (weather, depth staging),
Kon/Anno only if useful. Cite each source URL next to the claim. Do not invent quotes.

## Write

`.claude/skills/cinematic/SKILL.md` with frontmatter `name: cinematic` and a `description:` that starts "Use when"
(planning or checking shots for an emotional or story scene: angles, body language instead of faces, slow emotional
beats, composition, light, pillow shots; or when a board feels flat, all faces, all eye-level, or rushed).
Keep it under ~200 lines, practical, as rules a director applies per shot:

1. Shot grammar: sizes, angle and camera height and what each says; lens feel; depth layers; 9:16 notes.
2. Body over face: what hands, shoulders, backs, posture, distance between people, silhouettes tell; when the face IS
   the point (and then hold it).
3. Slow for feeling: holds, ma, pillow shots, still camera at grief, movement only for a turn; reel-length numbers.
4. Light, colour and weather as emotion (cold/warm, rain, lamp, dawn).
5. Variety rules: no two neighbouring shots same size and angle; motivated moves only.
6. A short "Japanese masters" table: director, technique, how we use it in a drawn 9:16 reel, source.
7. A per-shot checklist for a critic (pass/fail questions).
8. What our stills pipeline can and cannot do (drawn frames, slow camera, few in-betweens): keep plans shootable.

Also `.claude/skills/cinematic/SOURCES.md`: the URLs you used, one line each.
Then reply with one line: the file paths.
