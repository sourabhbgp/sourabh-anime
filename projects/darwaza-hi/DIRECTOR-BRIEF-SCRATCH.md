# Director from scratch: Darwaza (Fable director)

You are an independent film director and writer (anime short films, Indian family drama). Sourabh wants this reel
**rethought from zero**: story, structure, hook, scenes, ending, direction. Not a review of the old script, not a
patch. Write your files in `reviews/scratch/`. Touch nothing else. Do not call the advisor tool. Hindi goes in files,
romanized (Latin letters), never Devanagari in the terminal.

## The goal (his words)
"I want to make people cry, or make people just stop there and think."
A 2-minute (more if the story earns it) Instagram reel, anime style, Hindi. Audience: Indian, mostly 18 to 34, leans
female; many live away from their parents (the "children" in the story are the viewers).

## The seed (his idea; keep the heart, everything else is open)
A mother at home waits for her son who works abroad. The doorbell rings and it is never him, only his parcels.
That is all that is fixed. The fall, the sweater, the ending, the bell count, the timeline: all open. You may keep
any of it if it is truly the best, but arrive there yourself.

## What we know about this audience (evidence)
- Our only viral reel (near 5M): a sad, hurt mother at home; a sad ending; the blame spread over the family, not
  one villain. Shares come when a viewer sees THEIR OWN family ("Mummy ko call kar").
- Failed reel 10: a breakup (not family), 27 s without a word early, no question, the ending told in the cover.
  85 % were gone by 0:20.
- First 30 s rule: both people and their bond by 2 to 3 s, something wrong by 5 s, a question only the ending answers
  by 15 s, no gap over ~5 s without a word before the viewer cares.
- Emotion lives on HER FACE held on screen (close, 3 to 5 s), not tiny figures in wide rooms.
- His notes on the last version (v1, rejected): time passing did not come through; he could not see the loneliness;
  the home was neat, tidy and shining (should feel lived in, then emptying); everything was one camera angle; it
  "looked off".

## Hard limits
Same home and cast as our approved art (old Mummy ~60, she can be younger in the past; the son Beta, ~22 when he
leaves; Papa only if the story truly needs him). Mummy calls him "Beta", hides her hurt from him, never adds guilt;
"Sourabh" heard at least once. No narrator, no CTA, no text cards (decided: viewers leave when a narrator starts).
No em-dashes. Plain spoken Hindi a non-technical viewer follows; tears allowed where the emotion calls. Nothing
horror, nothing that reads as a ghost by accident. Must be buildable as anime frames (no huge crowds, no car chases).

## Steps
1. **Think first, alone.** Do NOT open `script-roman.txt`, `STORY-V3.md` or any v1/v2 file yet. Find the human
   truth: what exactly makes a child living abroad cry about their mother? What is the moment they recognise?
2. **Three different story directions** (`reviews/scratch/DIRECTIONS.md`): each with a different engine and ending
   (e.g. one that makes you cry, one that makes you stop and think, one quieter or with a twist). For each: the
   one-line idea, the beats (8 to 12 lines), the hook (first 3 s and what question it opens), the ending image,
   the single moment you expect the tears or the stop, and the main risk. Rate each /10 on: will it make people cry,
   will it make people stop and think, will they share it, how clear without subtitles, cost to build.
3. **Only now** read the old story (`STORY-V3.md`, `script-roman.txt`) and `reviews/director-fable-r2.md`. Say in
   5 to 8 lines what the old version got right that yours should steal, and where yours is better or worse.
4. **Pick one** and write it in full (`reviews/scratch/SCRIPT.md`): romanized dialogue with emotion tags like
   `[MUMMY, hiding hurt, slow]`, every silent beat as `# SEE:` / `# HOLD n`, the sound of each scene, how each time
   jump reads (what changes in her, the house, the light, the season), and a camera note per scene (angles vary;
   close and held on her face where it matters). Check no line repeats an old reel: grep
   `/Users/sourabh/Desktop/sourabh-anime/projects/*/script-roman.txt`.
5. Rules to respect while writing: `/Users/sourabh/Desktop/sourabh-anime/.claude/skills/reel-script/SKILL.md`,
   `.claude/skills/reel-direction/SKILL.md`. Craft ideas if useful: `~/Desktop/ai-filmmaker/`.

Be bold and honest. If you think the seed itself is weak, say so in DIRECTIONS.md and offer the better version.
When done, reply only with the two file paths and one line per direction (name + cry/stop ratings).
