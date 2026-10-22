# Idea evidence log (reel-idea)

Raw evidence behind the rules in SKILL.md, newest reading appended at the end. Read on demand, not every time.
Tags: PROVEN = numbers or 2+ corrections; GUESS = one point; OBSOLETE/CONTRADICTED = overturned.

## E. Per-reel scorecard (anchor for everything below)

API reading 2026-10-12 (not in analytics.md yet). Rates are per view. Completion = avg watch / length.

| Reel | Posted | Idea (one line) | Whose idea | Length | Views (age) | Likes/view | Shares (per view) | Saves (per view) | Comments | Follows | Avg watch (completion) | Team read: why it worked or failed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 Fridge, old style | 2026-09-28 | Mummy's "aaj kya banau", fridge photo to ChatGPT, dinner | campaign brief / Sourabh's mother's daily problem | 42.7 s | 24,966 (13.8 d) | 2.4% | 146 (0.6%) | 70 (0.3%) | 4 | 2 (R1, 3 d) | 13.7 s (32%) | Single narrator, no lip flap, flat. Reviews 6, 6, 6.5, 7. Superseded style |
| 2 AC 16 | 2026-09-29 | Papa wants AC on 16, Mummy fights, Beta asks ChatGPT, fact, "bill tum bharoge" | **Sourabh's plot** | 68.4 s | 39,587 (12.8 d) | 2.8% | 446 (1.1%) | 121 (0.3%) | 5 | 1 (R1, 2 d) | 26.8 s (39%) | Weakest on shares at R1 (0.7%): family argument but less "exactly my house", no rule-maker-caught twist (learning 7, one point) |
| 3 "Kuch bhi ki saza" (fridge remake) | 2026-09-30 | Mummy bans "kuch bhi", Beta caught, ChatGPT saves him, then Mummy says "kuch bhi" and is caught by her own rule | **Sourabh asked for the remake** | 79.7 s | 304,031 (11.9 d) | 3.7% | 17,071 (**5.6%**) | 1,743 (0.6%) | 79 | 331 at 68 h (0.20% of views) | 43.1 s (54%) | Relatable home moment + twist on the person in charge (Sourabh's read); craft upgrade (lip flap, emotion per line, 2 chars). Comments: laughing emojis, "My mummy & me". Nobody answered the comment question, nobody asked about AI |
| 4.1 Part 1 version B (deleted) | 2026-10-03 3 pm | Son ignores Mummy all birthday, she asks Ask Maps, he scolds, she still leaves food, Neha's voice note, guilt, cliffhanger | **Sourabh's story (v8)**; birthday origin unrecorded | 2:07 (126.9 s) | unknown (deleted) | | | | | | **~12 s (9.5%)** (Sourabh, app) | Calendar + calm narrator opening; "we do not have a strong hook" (Sourabh 2026-10-02) |
| 4.1 Part 1 version C | 2026-10-03 6 pm | Same reel, his spoon-drop scold hook in front | hook = **Sourabh's idea** | 2:21 (140.8 s) | **3,107,187** (8.9 d) | 7.8% | 41,453 (1.3%) | 15,830 (0.5%) | 2,996 | 5,314 at 48 h (0.23% of views) | 57.4 s (41%) | Mother's emotion, no filler (Sourabh's tentative read); held frames; anger hook with silence. Comments: ~320 crying, hate the son, "main kabhi Saurabh nahi hota", son-favouritism thread (top 5.4k), zero AI mentions. Account 309 -> 5,188 in 2 days |
| 4.2 Part 2 | 2026-10-08 5:30 pm | One hour left: he finds the class 2 card she kept, uses ChatGPT live camera to make a new one, gives it, she forgives, his terrible song makes her laugh | spine built from part 1 comments; opening and crash hook, song, card rework = **Sourabh's** | 2:11 (131.2 s) | 192,896 (3.9 d) | **13.9%** | 1,543 (0.8%) | 1,451 (0.75%) | 114 | not in API; account 5,825 (~10-08) -> 7,140 (10-12) = +1,315 ceiling, all reels (derived) | **75.9 s (58%)** | Best like rate and watch time of any reel but about 1/16 of part 1's views. Comments (113): crying, "chlo kuch to achha kiya hasa k mummy ko" (65 likes), many answer "last gift kya diya" (saree, phone, bangles), ~10 ask for part 3, zero AI mentions |

Notes on the table:
- Avg watch rises monotonically across all posted reels (13.7 -> 26.8 -> 43.1 -> 57.4 -> 75.9 s) and so does length.
  Completion also mostly rises (32, 39, 54, 41, 58%). Longer story reels did not lose completion. **PROVEN (5 points)**.
- B vs C is the only hook A/B: 12 s vs 57.4 s avg watch. Confounded (C was also the version that got pushed; B also
  had the shorter Ask Maps scene). Still the strongest single piece of hook evidence. **GUESS, strong**.
- Reels 1 and 2 kept growing long after posting (903 -> 24,966; 1,924 -> 39,587): back-catalogue traffic from the
  viral reels. Do not read their late totals as their own merit.
- Follows per view: reel 3 ~0.20%, part 1 ~0.23%. Analytics learning 8 ("slightly more follows per viewer") is
  marginal; the real difference was reach (10x). Follow conversion has been roughly flat; reach is what moved.
- Script-stage critic scores do not predict results: reel 3 pre-publish 7.5, part 1 v8 script 8.6, "the viral part 1
  did not pass 8.5" on video review (Sourabh 2026-10-05); part 2 critic rounds 6.5 to 7.5 and it had the best rates.

---

## A. IDEA lessons

A1. **Every posted plot that worked came from Sourabh, not from Claude's lists.** PROVEN (4 of 4).
- Reel 2: "Sourabh's own plot" (commit 06bbfdf, 2026-09-29). Session six had picked "fake news busting" from the
  backlog; it was never made.
- Reel 3: remake of reel 1 at his request.
- Reel 4 part 1 v8: "Sourabh's new story" (script header 2026-10-02), after Claude's v5 got 2/10. Birthday origin
  is not recorded in ideas.md or git (closest backlog item: "Anniversary bhool gaye").
- Hook C (spoon), part 2 opening choice, no-cooking rule, saving-drawer materials, song ending, crash hook (story v7),
  "Mummy... abhi bhi udaas hain" beat: all his.
- Implication for the idea skill: generate options, but expect him to bring or reshape the plot; script-rules
  Process 2: "When he gives a plot, write HIS plot well, do not replace it."

A2. **Start from a real everyday problem in an Indian home where AI actually helps; never copy a pattern from
analytics.** PROVEN (explicit rejection). 2026-10-01: a whole reel-four list built on reel 3's "rule-maker gets
caught" was rejected. He preferred earlier lists (AC 16, ghar ka khana) because they began from a real home problem.
"Let each story find its own joke. Vary the comedy engines across the list." Three reels is too little data.

A3. **Emotion beat comedy on reach and follows (by an order of magnitude).** PROVEN (numbers), one sad reel though.
Part 1 (sad) 3.1M views, 5,314 follows in 48 h, likes 7.8%; reel 3 (funny) 304k, 331 follows. Funny got shared
(5.6% vs 1.3%), sad got liked, commented, followed and watched. The "followers first = funny + one fact" rule
(2026-09-29) is **CONTRADICTED on its "funny" half**; the goal (followers) stands.

A4. **Relatable home moment + twist on the person in charge (reel 3).** GUESS (one reel, Sourabh's read 2026-10-01).
Useful as a lens, forbidden as a template (A2).

A5. **The AI angle is invisible to viewers.** Close to PROVEN (3 for 3): zero AI comments on reel 3, on part 1's
1,096 read comments (Ask Maps), and on part 2's 113 (ChatGPT live camera). Part 1's 21 s Ask Maps scene read as
filler; cut to 14 s (2026-10-03). Responses so far: keep the AI use short (8 to 14 s), on the story, natural reason to
use it, never doing the emotional work ("an AI-written apology would be hated", writer brief 2026-10-05); show a real
feature, lines may be written for the story (Sourabh 2026-10-06). Channel purpose is still "AI for an easier life
through stories" (2026-10-04, bio missed AI). Open problem: no reel has yet made viewers notice the AI.

A6. **Comments as the next script's input.** GUESS (one sequel). Part 2's writer brief turned part 1 comments into
constraints (earn redemption with his own hands, no Blinkit, no gifts, handle son-favouritism with grace, AI must not
do the love). Part 2 got the best rates but low reach.

A7. **Sequels: a part 2 reaches far less than its part 1.** GUESS (one point): part 2 193k at 3.9 d vs part 1 2.3M at
2 d, despite better rates. Candidate readings: new viewers lack part 1 context; reach is not explained by per-view
rates alone. ~50 part 1 comments demanded part 2; ~10 part 2 comments ask for part 3. Weakens analytics learning 1
("shares decide reach") further: part 2 had higher like, save and watch rates than reel 3 and still got less reach.

A8. **Cast only who the story needs.** PROVEN (repeated). Mom + son is fine (reel 1, reel 3). 2026-09-30 "we don't
need three people every time". Neha (his real sister, name approved 2026-10-02) is a recurring option.

A9. **Comfortable middle-class family.** PROVEN (rule from correction 2026-10-01): no "Rs 47 in the wallet", no
"aakhri roti" sacrifice.

A10. **Rejected or parked idea lists and reasons.**
- Reel four list one (2026-10-01): all "rule-maker gets caught" variants. Reason: pattern copying.
- Reel four list two (2026-10-01, in docs/ideas.md, none made): anniversary bhool gaye, haldi ka daag, tulsi sookh
  rahi hai, bijli ka bill samjhao, chhutti ki application, homework mein Papa fail, Goa 20 hazaar.
- "Ghar ki bahas, AI ka faisla" belief fights (phone overnight charge, nahana after khana, garam khana in fridge):
  backlog, untested beyond AC.
- Fake news busting: chosen in session six, displaced by his AC plot, never made.
- Scam se bacho series: parked until a bigger audience (2026-09-29, followers first).
- Part 2 concept choices (2026-10-05): A "Class 2 ka vaada" (his plot made great; critic: redemption not earned, AI
  need false: photo restore with no reason); B "Iss baar sach mein" (cooks halwa; critic: never says happy birthday,
  four stacked endings; cooking repeats reels 1 and 3's AI lesson); C "Aaj toh..." (cooks halwa; opening a rerun of
  part 1). Sourabh's merge D: B's opening, NO cooking (she is awake; noise would wake her), handmade card from her
  saving drawer, song as the laugh. Then story v7 (2026-10-07) replaced B's opening too.
- Lesson: an AI use already shown (cooking/fridge) reads as repetition to returning viewers (critic-1, 2026-10-05).
- Reel six list (2026-10-20, Diwali/Karwa Chauth calendar; critic scores): A "Kaam aayega" Diwali safai, tin box photo
  of young Mummy with Nani restored by ChatGPT (7.5, PICKED by Sourabh); B Papa's first Karwa Chauth fast, moonrise
  lookup (6.5: most overdone setup, weak AI, 8-day deadline); D phone overnight charge (5.9: reel two's engine);
  E society rangoli (5.8: AI loses to tradition); F Diwali bijli bill (5.5: post-Diwali only, rule-maker pattern,
  AI usage estimate not real); C Dhanteras shopping (5.0: no turn). He gave no memory this time; picked A as pitched.
- Reel six reshape (2026-10-20): he approved v2 of "Kaam aayega" as "better" but asked for "something more emotional, I want
  to go viral" (only part 1 went viral). My read: v2 had no wound, only nostalgia. He floated a poor boy selling diyas on the
  road; I pushed back (most saturated Diwali genre, fails "exactly my house", tech-saviour AI risk) and offered "Mol-bhav"
  (our Mummy haggles with a proud diya boy). He picked "Mummy bhi kisi ki beti hai": safai + Nani (Mummy has not had a
  Diwali with her own mother since her wedding; Nani arrives at the door on Diwali morning).
- Reel six reshape 2 (2026-10-21): round-2 list (photos, Papa's kurta, aarti, Karwa Chauth, Mol-bhav) scored 5.3 to 7.6,
  v3 8.1; he asked for "above 9/10" (told: critic scores never predicted results; his own plots did). He disliked v3's hook
  and the remote/boxes ladder ("unnecessary, does not make sense"), kept the story. His new plot: grandchildren give
  grandparents less and less time; over the years Nani ages, then dies; Mummy too regrets not giving her mother time;
  link to safai; ChatGPT restores and the photo is framed.
  Then (same day): "we are not trying to put a blame on [the son], we are trying to put a blame on the family... everyone
  gets busy and forgets the old people"; "sad ending is very good... part one is about to reach 5 million"; "guilt, sad,
  all these things I want to show"; CTA to be thought later; asked for multiple ideas around it.

A11. **Brand frame for ideas.** Brand = cartoon avatar of Sourabh, role may change (2026-09-28); audience mostly
women ~24 to 40 (2026-10-02); Hindi, non-technical, his own community (2026-09-28). The son character carries his
name and was hated (part 1 comments ~110 angry): the story arc must let him earn it back. GUESS on long-term effect.

## Raw facts worth carrying (for the evidence log)

- Account: 79 (10-01) -> 309 (10-03) -> 5,188 (10-05) -> 5,825 (~10-08) -> 7,140 (10-12).
- Part 1 C at 48 h: 2,296,089 views, 181,590 likes, 30,553 shares, 11,414 saves, 2,244 comments, 5,314 follows.
- Reel 3 at 68 h: 164,475 views, 9,398 shares, 955 saves, 331 follows.
- Part 1 C API on ~10-08: 2,515,551 views, avg watch 56.2 s; on 10-12: 3,107,187, 57.4 s.
- Part 2 comments: 113 total via API; top "mumma to hai hi nahi" (101), "Chlo kuch to achha kiya hasa k mummy ko" (65),
  "Chocolate" (26), "Nextpart" (16); several "next part / 3rd part"; 0 mentions of ChatGPT or AI.
- Part 1 comment themes (1,096 read): ~240 "main kabhi Saurabh nahi", ~110 anger at him, ~320 sad/crying, top 5.4k
  "Phir bhi mummy ko beta hi pyara hota hai", ~55 hug/sorry, ~35 Blinkit/Zepto cake, ~50 part 2 asks, "Kis kis ko laga
  Blinkit ka ad hai", AI: almost nothing.
- Research anchors: Hoyos one-second hook and hook/foreshadow/body/payoff; Mosseri: seconds and % both count, sends
  weigh most for non-followers, no word-bait CTAs; Instagram recommends reels up to 3 min; kama muta (sudden
  closeness) drives being moved and care.

## Changelog

- 2026-10-12: skill created from the digest. Baseline (no skill): one agent picked "colour of the day", wrote one
  concept, read no memory files, did no performance research, one critic 6.5. With the skill: the agent judged
  Sourabh's clothes idea on all tests, flagged one-joke and no-AI, kept his plot and strengthened it. Its gaps were
  patched (memory details, date check, meme check, son likeable, deadline days, uses vs tools, his idea scored too).

- 2026-10-22, reel six: Sourabh rejected v4 "Nani ke diye" in build (no hook; S1 ran 16 s) and asked for something
  easy; I offered going back to "Kaam aayega"; he kept the theme and reshaped it himself: the hook became "Agli Diwali
  pakka" (Nani asks to visit, refused), years with a shrinking ask, the diya count as the clock, ending on her last
  diya going out. His words: "we have to find some villain here... the complete family is a villain".
