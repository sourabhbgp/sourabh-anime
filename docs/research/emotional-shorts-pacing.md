# Emotional shorts: pacing, structure, restraint

Research for reel four (Mummy ka birthday) after the fast, sticker-heavy cut was rated 2/10.
Date: 2026-10-02. Tags: a URL is a source; [obs] is our own measurement or inference.

## How the numbers were measured [obs]

Nine reference films downloaded at low resolution (360p or lower) into the session scratchpad, not
the repo. Cuts found with ffmpeg scene detection (threshold 0.18, cuts under 0.25 s merged), every
shot checked on a labelled contact sheet; loudness with ebur128 (short-term, every 5 s), silence
with silencedetect (-38 dB, 0.8 s). All figures are approximate: scene detection over-counts
handheld motion and misses slow dissolves.

| Film | Length | Shots | Median shot | Longest story hold |
|---|---|---|---|---|
| Thai Life "Unsung Hero" (2014) youtube.com/watch?v=uaWA2GbcnJU | 185 s | 75 | 2.2 s | 6.4 s |
| Google "Reunion" (2013) youtube.com/watch?v=gHGDN9-oFJE | 212 s | 90 | 1.8 s | 7.8 s (7.6 s on the memory) |
| Vicks "Generations of Care" youtube.com/watch?v=7zeeVEKaDLM | 217 s | 55 | 3.0 s | 14.4 s (memory), 10.8 s (reveal) |
| Vicks "One in a Million" youtube.com/watch?v=8VKlWQgSYyA | 211 s | 65 | 1.9 s | 25.6 s, 14.2 s (ending) |
| Tanishq wedding (2013) youtube.com/watch?v=P76E6b7SQs8 | 90 s | 44 | 1.7 s | 9.9 s (mirror), 7.4 s (last look) |
| Surf Excel Holi 2020 youtube.com/watch?v=ImojBhmmhSA | 95 s | 61 | 1.4 s | 4.4 s |
| Surf Excel Holi 2019 youtube.com/watch?v=Zq7mN8oi8ds | 60 s | 59 | 0.9 s | 1.9 s |
| Bao, third-party 180 s recut, not Pixar's cut youtube.com/watch?v=f5CcgFTO274 | 180 s | 64 | 2.2 s | 12.2 s |

## 1. What the emotional ads actually do

### Cut rate barely changes; what is on screen changes [obs]

| Film, segment | Median shot | Note |
|---|---|---|
| Unsung Hero: setup 0-106 s | 1.9 s | |
| Unsung Hero: reveal climax 106-140 s | 2.2 s | longest climax shots 3.6 to 3.8 s (the girl in uniform) |
| Reunion: memory 4-38 s | 2.2 s | holds 4.4 s and 7.6 s on grandfather remembering |
| Reunion: search/info 38-85 s | 1.8 s | screens, typing |
| Reunion: reunion 168-201 s | 1.5 s | opens on a 6.6 s approach, then 4.2 s and 4.0 s, then hug cuts at 1 to 1.5 s |
| Surf Excel 2020: light setup 3-62 s | 1.2 s | |
| Surf Excel 2020: emotional turn 62-86 s | 1.9 s | shots of 2.8, 3.8, 4.4 s: the turn roughly doubles shot length |
| Bao recut: light 0-75 s | 2.4 s | |
| Bao recut: chase/conflict 75-124 s | 1.3 s | the fastest part is the conflict, not the comedy |
| Bao recut: hurt 124-143 s | 3 fast cuts (0.6 to 1.1 s) then one 12.2 s hold | the sharp act, then a long still grief shot |
| Bao recut: tender 143-172 s | 5.6 s | reconciliation in 4 to 7 s shots |

Takeaways [obs]:
- Even the famous tear-jerkers change shot every ~2 s in their sad beats. They are not slow by cut
  count. What they drop is everything else: no graphics, no stickers, no comic sound; every cut is
  a face reacting or a hand or object detail.
- They add one to three long holds (5 to 14 s) placed exactly at the turn or the reveal: Vicks 14.4
  s and 10.8 s, Bao 12.2 s, Tanishq 9.9 s, Reunion 7.6 s and 6.6 s.
- Scaling: the Vicks 14.4 s hold is about 7% of a 217 s film. 7% of a 70 s reel is about 5 s. So a
  5 to 8 s hold is the right size for us, not 12 to 14 s.
- The 60 s Surf Excel (2019) never slows (median 0.9 s): at 60 s a light heart-warmer stays fast;
  the 95 s version (2020) has a real emotional turn and roughly doubles shot length there.

### Silence and music [obs, with sources]

| Finding | Source |
|---|---|
| Unsung Hero removes the music "at 1:48 to have a dramatic effect" | https://oonadostres.wordpress.com/2017/08/11/analysis-on-the-technicalities-of-thai-life-insurances-ad-unsung-hero/ |
| Our loudness trace agrees: dip at 110 to 120 s (-27, -43, -28 LUFS vs -19 around it); true silence only 0.97 s at 110 s and 0.93 s at 120 s | [obs] |
| Reunion never goes silent mid-film; music dips at the memory (35 to 40 s) and swells loudest in the final 15 s (-5 to -7 LUFS at 200 to 210 s): quiet hurt, loud payoff | [obs] |
| Music varies in intensity scene by scene; soft piano building to strings; natural sound (water, footsteps) kept for realism | https://oonadostres.wordpress.com/2017/08/11/analysis-on-the-technicalities-of-thai-life-insurances-ad-unsung-hero/ , https://www.selfstorming.com/tools/libraries/campaigns/thai-life-insurance-unsung-hero |
| "Sudden silence before a reveal"; silence marks turning points and makes the next sound hit harder | https://www.voices.com/blog/sound-silence-in-ads/ |

So: music ducks, it rarely stops. Real silence runs about 1 s, at the single most important moment.

### Other craft notes

- Unsung Hero is almost wordless: heavy zooms and facial expressions carry it; the brand appears only
  in the last 9 s of 3 minutes. https://www.selfstorming.com/tools/libraries/campaigns/thai-life-insurance-unsung-hero , https://medium.com/@heba.saleh/the-unsung-hero-of-marketing-using-emotion-to-guarantee-virality-a4f0b1ae01e2
- Director Thanonchai Sornsriwichai: street-cast non-actors, "we have to present reality."
  https://rianswart.co.za/the-thai-art-of-emotive-storytelling/
- Reunion: the product is invisible inside a human story; "sentimental without being melodramatic";
  most viewed and shared Indian ad at release (50M+ views in under a week).
  https://en.wikipedia.org/wiki/Reunion_(advertisement) , https://www.adweek.com/agencyspy/ogilvy-raises-the-bar-with-new-google-search-reunion-spot/
- Bao: no dialogue so it is universal; acting, colour and light carry emotion; "Chinese parents
  don't say I love you, they say it with food." https://thechinaproject.com/2018/07/17/qa-with-domee-shi-pixar-director-of-bao/ , https://en.wikipedia.org/wiki/Bao_(film)
- Up "Married Life": dialogue was scripted, then cut. Docter: "the less we had the more emotional it
  felt." https://collider.com/up-pixar-opening-sequence-explained/
- Thai ads come in two kinds, over-the-top comedy and "sadvertising"; the comic ones open on an
  unrelated scenario and twist. https://www.thestar.com.my/lifestyle/people/2016/03/02/thai-advertisements-sell-by-making-you-cry , https://coconuts.co/bangkok/features/sadvertising-thailands-mad-men-tug-heartstrings-tearjerker-adverts/

## 2. Retention and sharing on Reels and Shorts

| Finding | Source |
|---|---|
| Instagram's top three ranking signals: watch time, likes per reach, sends per reach; sends weigh more for non-followers (Mosseri, Jan 2025) | https://www.highstyle.ai/insights/instagram-reels-algorithm-2026 , https://torro.io/blog/3-most-important-instagram-metrics-for-reach |
| Shorts: "viewed vs swiped away" first, then average percentage viewed and rewatches, then shares | https://vidiq.com/blog/post/youtube-shorts-algorithm/ , https://reelrise.app/guide/viewed-vs-swiped-away-the-only-youtube-shorts-metric-that-matters/ |
| Sad content is low arousal and less shared; awe, anger, anxiety (high arousal) and positive content are shared more | https://journals.sagepub.com/doi/abs/10.1509/jmr.10.0353 |
| Tension (distress, cortisol) during rising action, then empathy (oxytocin) at resolution; viewers who felt both acted generously | https://hr.berkeley.edu/sites/default/files/why_your_brain_loves_good_storytelling.pdf |
| One consistent emotion per video engages faster than many mixed emotions (2024 EEG study, secondary report) | https://www.teleprompter.com/blog/short-form-video-strategy |
| Small open loops every 10 to 15 s re-hook drifting viewers | https://www.teleprompter.com/blog/short-form-video-strategy |

What this means [obs]:
- Slow is not punished; dead air is. A slow beat holds when the viewer has an open question (does
  Mummy know? will he notice?), sees a face, and sees one small change (a blink, a tear forming,
  a hand stopping).
- The share does not come from the hurt. Sadness alone is a low-share emotion. The share comes from
  the high-arousal release after it: the reveal, relief, the laugh. So the last 10 to 12 s must be
  warm and lively, never end on sadness.
- "Tag your mom" sharing is our inference, no direct source found: the share trigger is the viewer
  recognising their own Mummy in a specific, true detail (the kept thing), not a general message.

## 3. Structure: comedy plus emotion in 60 to 90 s

| Principle | Source |
|---|---|
| "Make me care, please, emotionally, intellectually, aesthetically, just make me care." (dash replaced with commas) | https://singjupost.com/the-clues-to-a-great-story-by-andrew-stanton-at-ted-full-transcript/ |
| "Don't give them four, give them two plus two": the audience must put it together | same |
| "Drama is anticipation mingled with uncertainty." Know the ending first, like a joke | same |
| Distress first, then empathy: no tension, no warm payoff | https://hr.berkeley.edu/sites/default/files/why_your_brain_loves_good_storytelling.pdf |
| Comic relief lets the audience breathe after a dramatic moment and makes the next intense moment hit harder; a joke inside the heartbreak "can feel jarring or even disrespectful" | https://www.studiobinder.com/blog/what-is-comic-relief-definition/ , https://www.tckpublishing.com/comic-relief/ |
| Piyush Pandey: "A great ad should touch the heart before it hits the mind"; "talk to people, not down to them" | https://thelogicalindian.com/piyush-pandey-posthumous-padma-bhushan-award/ , https://smartmagicproductions.com/piyush-pandey-indian-advertising-legend/ |
| Prasoon Pandey, R. Balki | not covered |

Shape seen in the films [obs]:
- Bao recut: light comedy, a faster conflict, one sharp act, a long still hurt, slow tender
  reconciliation, a light family ending. That is exactly our story shape.
- Surf Excel 2020 (95 s, our length): light family comedy for about 60 s (two thirds), the turn at
  62 s, the payoff hug at 82 s, the brand line in the last 3 s. The emotional section is about 25 s.
- The payoff is an object or act, not a sentence: Bao (food), Unsung Hero (the girl in uniform),
  Reunion (the sweets box and the door), Tanishq (a look). Our card made from what Mummy kept
  fits this "two plus two" payoff: the viewer realises before anyone says it.

## 4. Dialogue in sad beats

- On-the-nose dialogue (saying exactly what one feels) makes scenes flat; show feeling through
  action and reaction and let the audience infer. https://nofilmschool.com/on-the-nose-dialogue
- People hide feeling behind small talk, humour or silence: the hurt line should be about something
  smaller (example: "khana garam kar doon?"), not "mujhe bura laga." https://www.inspiredcreativeco.com/blog/4-ways-to-identify-on-the-nose-writing
- Unsung Hero, Bao and Up's "Married Life" are wordless or nearly so in their emotional peaks.
  Sources in section 1.
- Murch's Rule of Six: emotion is 51% of a cut's worth; cut on the reaction, not the line.
  https://purrlearn.com/en/guide/film-aesthetics/rule-of-six
- The listener's face is the shot: Unsung Hero relies on facial expressions and zooms.
  https://www.selfstorming.com/tools/libraries/campaigns/thai-life-insurance-unsung-hero

## 5. What emotional pieces do not do

| They avoid | Evidence |
|---|---|
| Graphics, stickers, pop text during the hurt | none of the eight films has an overlay in its sad beat; text appears only as subtitles or the end card [obs] |
| Jokes inside the hurt | "jarring or even disrespectful" https://www.tckpublishing.com/comic-relief/ ; the laugh comes after the release (Bao recut ends on the family meal) [obs] |
| Comic sound effects | Unsung Hero keeps only natural sounds under music https://oonadostres.wordpress.com/2017/08/11/analysis-on-the-technicalities-of-thai-life-insurances-ad-unsung-hero/ |
| A narrator naming the feeling | narrators give context only (Unsung Hero), Bao and Up have none; Docter cut dialogue to make it more emotional https://collider.com/up-pixar-opening-sequence-explained/ |
| Mixing many emotions at once | one emotion per section https://www.teleprompter.com/blog/short-form-video-strategy |
| Constant motion graphics competing with faces | "one sound didn't overpower another", restraint over overload https://oonadostres.wordpress.com/2017/08/11/analysis-on-the-technicalities-of-thai-life-insurances-ad-unsung-hero/ |

## Rules for our emotional reels

1. Keep the cut rate, change the content. Panels still change every 2 to 3 s in the hurt (the real
   films stay near 2 s). What goes: every sticker, pop, comic SFX and graphic, from the moment the
   forgetting lands until the reveal. Our old style failed on the overlay layer and the lack of any
   hold, not on cut rate. [obs]
2. Exactly two held panels: one at the hurt (5 to 8 s, Mummy alone, slow push in, one small change:
   blink, hand stops, eyes lower) and one at the card reveal (4 to 6 s on Mummy's face). Everything
   else stays at 1 to 3 s. [obs, scaled from Vicks, Bao, Reunion]
3. "Everything moves" still holds inside a hold: slow push or drift, a blink, a breath, dust or steam,
   a light change. A held panel is never a frozen frame.
4. Sound: quiet hurt, loud payoff. Duck the music under the hurt, one true silence of about 1 s at
   the single most important moment, then build through the card making and peak at the reveal.
   No comic SFX from forgetting to reveal; natural room sound only (clock, utensils, fan).
5. Mummy never says she is hurt. Her line is about something smaller, or nothing. The son's
   realisation is shown (a look at the calendar, the kept box), not explained.
6. Narrator stays out of the middle. No narrator line names a feeling. Narrator returns only for the
   closing ask after the laugh.
7. The payoff is an object the viewer recognises before anyone speaks (two plus two): the card built
   from things she kept. Plant the kept things early, in the comedy, so the reveal pays them off.
8. End high, not sad. The share is the release: the reveal, then a real laugh within 3 to 5 s, then
   the narrator ask. Never end on the tear.
9. Keep one open question alive through every slow stretch (will he remember, what is in the box).

### Pacing map for a 60 to 80 s comedy-emotion reel (example at 72 s)

| Seconds | Beat | Panel length | Layer and sound |
|---|---|---|---|
| 0 to 3 | Hook: the comic situation | about 1 s | stickers and pops allowed, upbeat music |
| 3 to 25 | Comedy, plant the kept things | 1.2 to 1.8 s (Surf Excel 2020 light median 1.2 s) | house style: stickers, SFX, fast lip-flap |
| 25 to 30 | The forgetting lands | 2 to 3 s | overlays stop here; music falls away |
| 30 to 45 | The hurt | 2 to 3 s reaction and detail panels, plus one 5 to 8 s hold | no overlays, music ducked, one ~1 s true silence, room sound |
| 45 to 60 | He realises and makes the card | 2 to 3 s detail cuts (hands, the box, the kept items) | music building, no stickers |
| 60 to 66 | Reveal: Mummy sees the card | one 4 to 6 s hold on her face | music at its peak |
| 66 to 72 | The laugh, then narrator ask | 1 to 1.5 s | stickers and comic SFX return, upbeat |

Proportions [obs]: comedy about 40%, hurt plus making about 40%, reveal plus laugh about 20%. Surf
Excel 2020 runs its light part for two thirds; with a stronger hurt we give it a little more room,
but never let the slow middle exceed about 30 s without a new face, detail or question.
