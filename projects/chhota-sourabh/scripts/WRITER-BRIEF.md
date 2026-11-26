# Writer brief: Chhota Sourabh, 5 scripts of 30 to 60 s (2026-11-26)

You are the script writer. Do not call the advisor. Think for yourself. Sourabh wants scripts that independent
critics score **above 7.5 / 10**, at least 3 and ideally 5, each a different idea. He asked for scripts, not
directions: every line, every silent beat, every on-screen text, with timing.

## The format (what exists)

- **Chhota Sourabh** = the lead at about 4 years old (gold right eye, messy hair, curl on top, mini navy/mustard tee)
  at home with **Mummy** (about 35, calls him "Beta"). Papa may appear only if the story needs him. Short relatable
  home moments from a middle-class Indian (Bengaluru) childhood. Kid voice: a cute 3 to 4 year old (ElevenLabs).
- Sourabh did not like the last animation test (a 15 s night scene "Raat ko Mummy ki checking": kid hides a phone
  under a blanket when Mummy checks on him, `projects/chhota-sourabh/showcase/BRIEF.md`). The look will change, so
  the scripts must not depend on any special animation trick. Do not reuse that premise.
- **His references** (read `docs/research/ref-short-animation-accounts-2026-11-19.md`): `itsalittlethings` (chibi girl
  + Maa/Papa/Dadu, funny-cute childhood POV, 10 to 37 s) and `dropout.life_` (one recurring young man, nostalgia,
  quiet weight, a song carries the feeling, 18 to 59 s). Both: one recurring avatar who IS the creator, one moment,
  few drawings, a text line sets it up. He wants "something around it", not a copy.
- You may let **adult Sourabh** (the lead today, about 25) appear in one or two scripts if it makes them stronger
  (e.g. a present-day moment that cuts to the kid, or the reverse). The kid stays the heart of the series.

## What our data says (read, do not skip)

- `docs/research/direction-2026-11-18/STRATEGY.md` sections 1 and 3, and `docs/research/series-formats-2026-11-18/CRITIC.md`
  "What the data says". In short: every hit was a mother or elder **at home** with a feeling and a cost (R6 28M,
  R4p1 5.9M, R8 3.1M). Pure gags under 30 s died (R9). A breakup died (R10). Follows come when the son drives the
  episode. Too much sad Mummy is wearing thin (R8 likes per 1k fell). Funny reels at about 60 s had our best skip and
  completion. So: funny-cute with a real feeling underneath beats a pure joke and beats pure sadness.
- `docs/analytics.md`: "What we learned so far" (the first 30 s rules especially).

## Rules (all hard)

- Load and follow `.claude/skills/reel-script/SKILL.md` (story, hook, language, emotion, length, do-not-repeat).
  Overrides for this series: **no AI feature needed** (optional since 2026-11-01); **no narrator and no CTA at the
  end** (2026-11-17: viewers leave when a narrator starts; end on the picture). The comment question goes in the
  caption instead: write one per script.
- 30 to 60 s each. Never stretch. Dialogue about 2 words per second.
- Hook: a face and a conflict at second 0, both people and their bond readable by 2 to 3 s, a question by 15 s, no
  gap without words longer than about 5 s in the first 30 s.
- Story, not one joke: a setup, escalation, a turn, an ending that is not the premise again. In 30 to 60 s that can
  be small, but there must be a turn.
- Mummy is never mocked and calls him "Beta"; the kid stays likeable (naughty is fine, mean is not). "Sourabh" heard
  at most once.
- Plain spoken Hindi, written fresh, romanized (Latin letters only, no Devanagari). "Tum" not "tu". Numbers spoken in
  English. Kid lines sound like a real 4 year old (short words, wrong logic, cute mispronunciations sparingly).
- On-screen text: at most one setup line in Latin Hinglish (like the references), no info stickers.
- No em-dashes or en-dashes anywhere. No real names, numbers, addresses, money or health data.
- Do-not-repeat: read every `projects/*/script-roman.txt` and the premises in `docs/ideas.md`; reuse no line, joke or premise.
- **Cheap to make** (this is a frequent series): one or two rooms of the home, two characters (three at most), 4 to 10
  held drawings, lip flap, slow camera moves. No walks across rooms, no hand-to-hand contact actions (handing over,
  feeding), no crowds, no new places beyond the home. Write each script so it can be drawn that way.

## Process

1. Brainstorm at least 10 premises from real Indian childhood moments (things a 4 year old really does, says or
   believes at home). Mix engines: kid logic comedy, role reversal (kid copying Mummy), a small secret, a warm
   nostalgia turn, a present-day echo. Pick the 5 strongest and say in one line each why the others lost.
2. Write the 5 full scripts. For each one, run the rubric yourself (`.claude/skills/reel-script/RUBRIC.md`, with
   the overrides above: criterion 5 "AI moment" is replaced by **"Series fit"**: does it build Chhota Sourabh as a
   character people want to see again?). Fix what you find before handing over. Independent critics score after you.

## Output (files only; Hindi never printed in the terminal)

Folder `projects/chhota-sourabh/scripts/v1/`:
- `INDEX.md`: the 10+ premises, the 5 picks, one line each on why, and your honest weakest point per script.
- `S1.md` to `S5.md`, each with:
  - Title, length, cast, place(s), hook device (named), engine, the one-line feeling.
  - On-screen setup text (if any) and the sound plan (room sound, music mood or none, key SFX).
  - The script as a timed table: time, who is in frame and the action (one drawing per row), the line (romanized)
    with its emotion tag, `# HOLD n` and `# SEE:` beats.
  - The caption comment question, and who a viewer would send it to (the send test).
  - Drawings needed (count and list).

When done, reply with one line: the folder path. Then stop.

## Addendum (Sourabh, 2026-11-26): also scripts around his viral reels

Write **2 more scripts, S6 and S7**, built around what made his viral reels work, in the Chhota Sourabh format (same
rules, same 30 to 60 s, same output layout). The hits, read their scripts first:
- R6 "Agli Diwali" 28M (Nani, sad, no AI): `projects/everyday-ai-diwali-safai-hi/`
- R4 part 1 Mummy's birthday 5.9M (sad, son forgets): `projects/everyday-ai-mummy-birthday-hi/`
- R8 "Totli zabaan" 3.1M: `projects/everyday-ai-totli-zabaan-hi/` (concepts/, publish.md, LEARNINGS.md)
- R3 fridge remake 616K, our most shared funny reel: `projects/everyday-ai-fridge-dinner-v2-hi/`
Find the engine (the feeling, the relationship, the cost) and give it to Chhota Sourabh: a childhood prequel, the same
bond seen when he was 4, or the same kind of moment from the kid's eyes. Reuse the feeling, never the lines, jokes or
plot. Nani may appear if a script needs her (she is an approved character). In INDEX.md say which hit each one
draws on and why that engine should travel to a 4 year old.

## Addendum 2 (Sourabh, 2026-11-26): comedy first

All seven scripts are **relatable family comedy**: the laugh is the engine, a viewer should think "ye toh mere ghar
mein hota hai". At least 4 real laughs per script, the biggest in the last third. A small warm note at the end is
welcome but never sadness. For S6 and S7 (the viral-reel ones): take the relationship and the situation from the hit,
play it as comedy, not as the sad version. If a script you already wrote is mainly sad or quiet, rewrite it as comedy.
