---
name: reel-idea
description: Use when picking the next reel or campaign for @sourabh.anime, brainstorming reel ideas (festival, season, trend or backlog), judging an idea Sourabh brings, or deciding whether an idea can carry 45 s, 90 s or 2 min.
---

# Finding a reel idea

A reel idea is **a real moment from an Indian home + a story that moves + a real AI feature with a natural reason to
be there.** A premise is not an idea until it has all three. Raw evidence and history: `EVIDENCE.md` (read on demand).

## What we know (update after every analytics reading)

| Rule | Status | Evidence |
|---|---|---|
| Sourabh's own memories and plots beat agent lists. Generate options, then make HIS plot great | PROVEN | 4 of 4 hits were his (AC 16, reel 3 remake, part 1, part 2's hooks) |
| Start from a real everyday problem; never copy a pattern that worked in analytics | PROVEN | "rule-maker gets caught" list rejected 2026-10-01 |
| Emotion (Mummy's feelings) beat comedy on reach and follows by ~10x | PROVEN, one sad reel | part 1: 3.1M views, 5.3k follows; reel 3 funny: 304k, 331 |
| Funny gets shared more per view | PROVEN | reel 3 shares 5.6% vs part 1 1.3% |
| Viewers never notice the AI part | PROVEN (3 of 3) | zero AI comments on reel 3, part 1 (1,096), part 2 (113) |
| Longer is fine when the story is good; watch time rose with length | PROVEN (5 reels) | avg watch 14, 27, 43, 57, 76 s |
| A sequel reaches far less than its part 1 | GUESS | part 2 193k vs part 1 2.3M, better per-view rates |
| Comment question about the viewer's own life gets answers | GUESS (2 of 3) | "Aap Sourabh hote toh?", "last gift kya diya?" |
| Family drama (mother, grandmother hurt at home) is the engine; a boy's breakup/romance is a different audience | PROVEN on our page, one romance reel | reel ten Time Heals: shares 2.5/1k (hits 15 to 24), skip 46 % with two openings; all reels under 31 % skip open on a mother/grandmother at home |
| Audience: leans female (about 60%) but mostly 18 to 34 (daughters and sons more than mothers), Hindi, non-technical | GUESS (small API sample) | Sourabh assumed women 24 to 40 (2026-10-02); API Oct sample 2026-10-13, docs/analytics.md |

## Where ideas come from (in this order)

1. **Sourabh's life.** Ask him for a memory around the theme before brainstorming; his childhood and family moments
   are the strongest source we have. When he brings one, ask for its real details (what Mummy actually said, the
   object, how it felt): real details make the jokes.
2. **The last reels' comments.** What viewers argued about, asked for, or confessed (`scripts/ig_insights.py`, the
   insta-upload skill). They are telling us their own house.
3. **The calendar.** Always check today's date and what is coming (festivals like Navratri, Diwali, Holi; days like
   Gandhi Jayanti; seasons, exams, weddings, cricket). A current event is instantly relatable, so offer at least one
   idea tied to it (one angle, not a must). Look 1 to 3 weeks ahead: a reel takes days to make, and it must post
   while the event is still on. Confirm the exact dates with a web search. The event is only the setting; every creator uses it, so the originality must come
   from a human truth inside it.
4. **Everyday problems where AI really helps** (`docs/ideas.md` backlog). Check what the AI feature actually does today.

## The tests (every idea, ours or his, gets all of them, honestly)

1. **"Exactly my house."** Would a viewer tag someone ("ye meri mummy hai")? Name the person they would send it to.
2. **Story, not one joke.** Write the escalation (three steps, each bigger), the turn, and the ending in one line each.
   If you cannot, it is one joke: 45 to 60 s at most, or find the story.
3. **Feeling.** What does the viewer feel at the end? Warmth or a sting beats a pure gag for follows.
4. **AI with a reason.** A character in trouble uses a real feature because it solves THEIR problem. AI does the
   practical part, never the love or the apology. If AI does not fit naturally, skip it: a forced AI scene is worse
   than none (Sourabh, 2026-10-12). A short AI line that is itself a joke is the cheapest fit. Not a USE we already showed (what the AI did for the story; a tool
   like photo upload may repeat for a new use). Used so far: fridge photo to dinner, AC 16 vs 24 fact, Ask Maps route
   with a sweet shop, live camera help making a card.
5. **New.** No plot, joke or AI use from an earlier reel; not a copied analytics pattern. Search whether the joke is
   already a meme; if it is, our version needs an angle the meme does not have.
6. **Characters stay lovable.** Never mock Mummy. Beta is Sourabh's avatar and was hated after part 1: he may be
   teased, but he must stay likeable.
7. **Can we make it in time?** About 4 to 5 days for a light 90 s reel (script 1, audio 0.5, art 1 to 2, scenes and
   render 1 to 2; GUESS from part 2). New characters, ages or locations add art days.
8. **The send test.** Who would she send it to, and what would she write? "Nobody, she would save it" = a small reel
   (reel ten: saved, never sent). Romance or the lead's own heartbreak only as a separate short trial series.
9. **A question only the ending answers** ("will he remember?", "what is she trying to say?"), planted by 15 s. If the
   premise is answered in its title ("Time heals"), it has no question.
10. **The comment question writes itself** and asks about the viewer's own life.

## Process

1. Read `docs/analytics.md` (latest learnings), `docs/ideas.md`, and this skill's table.
2. If Sourabh has an idea, judge it with the tests FIRST and say plainly what is weak (one-joke risk, no AI, too
   costly). Agreeing by default is a failure. Then make it stronger; do not replace it with ours.
3. Otherwise generate 5 to 8 ideas from the sources above with **different engines** (argument, misunderstanding,
   nostalgia, role swap, warm reveal), not variants of one.
4. An independent critic agent scores them on the tests (blind to which one you like). Combine with your own read.
   His idea gets scored too, next to its strengthened version.
5. Show Sourabh the top 3 (for his idea: as brought, strengthened, one alternative): one line each, the honest
   weakness of each, and one recommendation.
6. The picked idea goes to the **reel-script** skill with: the human truth, escalation, turn, ending guess, AI
   feature, target length, deadline.

## Keeping this skill alive

- After every analytics reading: confirm, weaken or delete rows in the table; add the reading to `EVIDENCE.md`.
- After every idea Sourabh rejects or reshapes: one line in `EVIDENCE.md` with his reason.
- A rule nobody can point to evidence for after three reels is deleted. Keep this file under ~150 lines; if it grows,
  split it into focused skills and make this one a router.
