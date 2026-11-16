# Smooth shot changes in scenes built from stills (research 2026-11-16)

Why: Thoda Waqt Scene 1 felt like "too much changing, it pains the eye, it vibrates" in every version, also after
23 shots became 15 and every join became a dissolve. Brief: `projects/thoda-waqt-hi/RESEARCH-BRIEF-SMOOTH-CUTS.md`.
Adds to `camera-and-cutting.md` (shot length, holds) and `direction-learning/notes-geography-transitions.md` (eye
trace, entrances); nothing there is repeated.

Tags: **[read]** page or paper read; **[summary]** search summary only; **[obs]** our own measurement;
**[memory]** standard knowledge, no page read. Numbers marked GUESS have no source and need a reel to prove them.

**The short answer.** A join feels smooth when something carries on across it: the subject's place and size, a
movement, the rain, the sound, the brightness. A longer dissolve carries nothing across; it only shows two
pictures at once for longer. In the current build half of the scene is two pictures at once.

## Part 1. Principles

1. **The eye reads the number of picture changes, not how soft each one is.** Dmytryk: "Never make a cut without
   a positive reason" [read, in `camera-and-cutting.md`]. Our scene: 14 joins + 10 pose swaps = 24 changes in
   34.7 s, one every 1.4 s. The film Sourabh called "perfect, smooth" (50K intro): 11 changes in 45 s, one every
   4 s, no pose swaps [obs].
2. **A dissolve is a double exposure; film uses it rarely and for time or place.** "Generally... to indicate that
   time has passed or location has changed"; typical 1 to 2 s; "kept to a minimum"; "short dissolves (6 to 12
   frames) may be used to soften obvious hard cuts" [read, Wikipedia Dissolve]. Smith calls fades and dissolves
   "pure convention" for time passing, unlike the cut rules, which fit how we see [read, Smith 2012].
3. **Long dissolves on a dense cut list make one endless morph.** Smooth build: 49% of the scene is mid-blend
   (0.45 s build: 36%; 50K film: 7%); 14 of 25 clean stretches are under 0.5 s; from 16.7 to 24.6 s no picture is
   clean for more than 0.5 s [obs].
4. **A cut is hidden by attention, not by softness.** The viewer watches a small part of the frame; a cut is
   missed when it comes with an attention shift: a sound, a turn in the talk, the start of a movement, a look
   [read, Smith 2012]. People hunting for cuts still miss a quarter of same-scene cuts, a third of cuts on
   action [read, Smith and Henderson 2008 abstract; Smith 2012].
5. **Movement AFTER the cut hides it; movement before matters less.** Taking away the movement after the cut made
   cuts easier to spot (missed 14% intact, 8% without it); taking away the movement before changed nothing [read,
   Smith and Martin-Portugues Santacreu 2017]. Stills have no movement after the join, so every join is naked:
   this is why hard cuts on stills hurt more than in film, and why a blink, drip or hair move just after the join
   helps more than a longer dissolve.
6. **Sound running across the join is half of the trick.** In the same study the effect vanished without audio:
   "edit blindness mostly disappearing without audio"; the soundtrack is a "continuous perceptual scaffold"
   [read]. Continuing dialogue and room sound "reinforce the temporal continuity" [read, Smith 2012].
7. **Put the new subject where the eye already is.** In Blade Runner her face lands "in the same screen location"
   as his before the cut, "a smooth transference of attention"; if not, viewers go into "active reconstruction",
   searching the frame [read, Smith 2012]. Murch ranks eye trace fourth after emotion, story, rhythm, and says give
   up 3D space first, then the 2D plane, then eye trace [read, No Film School]. Each refixing costs a saccade plus
   a 200 to 500 ms fixation [read, Smith 2012 citing Rayner].
8. **Same subject twice: change size or angle clearly, or match it exactly.** Two shots of one subject need 30
   degrees or a clear size change, else it is a jump cut; a straight cut in along the same line (axial cut) is
   legal [read, Wikipedia 30-degree rule; Smith 2012]. For a dissolve it is stricter: unless face size and place
   match, the viewer sees two of him (our frames at 3.5, 12.9, 23.4 s) [obs]; house rule from reel eight QA: two
   drawings of a face never dissolve into each other.
9. **Quiet anime scenes are joined by held, reused layouts and small gestures, not by camera work.** Yamada, Liz
   and the Blue Bird: "no big camera movements, except the two final travellings"; meaning sits in "quivers of
   hands, legs", hair, feet; the rhythm comes from footsteps and music [read, Animetudes]. Hosoda keeps the
   same-angle framing (do-poji) and lets sound change over a familiar picture [read, Sakuga Blog]. Rare moves
   carry weight; pillow shots give the breath [read earlier, ANN, Cinapse]. A pan eases into its stop and fast
   pans "look janky when they stop" [read earlier, Dong Chang].
10. **Still-image films do not feel like slideshows when sound is continuous and moves have meaning.** La Jetee:
    stills joined by straight cuts, fades and dissolves in varied rhythm, the sound the only continuous thing
    [summary, Wikipedia, Criterion, Winona]. Ken Burns: movement without meaning "doesn't have a place"; his
    editor: "If it's a powerful image, I wouldn't mess around with it" [read earlier, Poynter]. Motion comics fail
    by pushing art "never designed to move"; restraint works [summary, ComicsAlliance, USC Timeframing]. Visual
    novels change pictures with a 0.5 s dissolve by default [read, Ren'Py docs].
11. **Linear-light mixing is physically right but adds a brightness bump in a dark scene.** Blending in sRGB
    gives darker, sometimes more saturated mixes; linear blending is what real light does [read, Novak]. Premiere's
    Film Dissolve mixes at gamma 1.0, and some editors find it abrupt [summary, Creative Cow]. Our build ("light
    space gamma 1.6"): the middle of every dissolve is 4 to 13 levels brighter than the average of its two ends
    (7 to 20%); the sRGB build stays within 1 level [obs]. Fourteen bumps in 35 s is a pulse.
12. **Judder is not our problem; the 24 fps cadence may be.** The zoom is steady frame to frame (3.32%/s, spread
    0.08) [obs]. Judder comes from large steps per frame; rule of thumb, pan no faster than one frame width in 7 s
    at 24 fps with motion blur; high contrast makes it worse [read, RED]. Our moves are about 1.4 px per frame.
    But 24 fps on a 60 Hz phone shows frames for 2 and 3 refreshes in turn (uneven), 30 fps divides evenly
    [summary, RTINGS]. The 50K film he found smooth was rendered at 30 fps; this slideshow is 24 [obs].
13. **A cut on action tolerates about 3 frames of overlap.** Viewers saw a 3 frame (about 125 ms) repeat of the
    action across a cut as continuous [read, Shimamura 2014 as cited in Smith 2017]. So a pose change can start
    in one shot and finish in the next (cut on action) instead of each shot having its own swap.
14. **The cut is a blink.** Murch: cut where the thought ends, where the character would blink [summary]; ours
    (reel eight, proven): a blink just before a change hides the switch.

## Part 2. Checklist for any emotional scene built from stills

Source of each number: BENCH = the 50K film he called smooth; SRC = a source above; GUESS = ours, unproven.

| Check | Number |
|---|---|
| Picture changes (joins + pose swaps) | at most 1 per 2.5 s on average (BENCH 1 per 4 s; S1 now 1 per 1.4 s) |
| Share of the scene spent mid-blend | at most 20% (BENCH 7%; the first half he liked, at 0.45 s, about 25%; now 49%) GUESS |
| Clean picture between any two blends | at least 1.0 s; at least 60% of every shot fully in. GUESS |
| Shot length | at least 2 s; under 2 s only for an action beat, and then no pose swap in it (BENCH min 1.3 s) |
| Join, same moment, new angle | soft cut 6 to 8 frames (0.25 to 0.35 s) (BENCH 0.3 s; SRC 6 to 12 frames) |
| Join that means time, state or "what he sees" | dissolve 0.5 to 1.0 s, only with 1.5 s clean on both sides (SRC 1 to 2 s in film) |
| Join on an impact (fall, splash, door) | hard or 4 to 6 frames, fully in on the sound (S1 splash: 0.25 s) |
| Dip to black | only at a scene end or a time jump, never between two angles of one moment (SRC) |
| Pose swap inside a shot | 6 to 10 frames, never within 0.5 s of a join; longer ghosts (his note 2026-11-06). Real in-betweens replace it later |
| Same subject across a dissolve | place within 10% of frame width AND size within 15%, else soft cut. GUESS |
| Subject jump across a soft cut | at most 25% of frame width, and cued by a sound or a look (SRC Smith; number GUESS) |
| Two shots of one face | size change of 1.5 times or more, or 30 degrees; else treat as one shot with a registered swap (SRC) |
| Mixing | plain sRGB. Check: mid-blend mean brightness within 2 levels of the average of its ends [obs] |
| Brightness step across a join | aim under 15% of mean luma; grade the plate, do not redraw. GUESS, low priority: he liked the first half of v2, which has steps of 24 to 33% |
| Push speed | 2 to 3.5% per second; under 1.5% reads static; one deliberate move up to 6% (BENCH 1.3 to 6%) |
| Sideways drift, no motion blur | at most 3% of frame width per second (house number; RED ceiling with blur is 14%) |
| Camera through a join | same speed and direction on both sides, no stop and start (moving to moving). Ease only at scene start and end |
| Movement after the join | something moves within 6 frames of the new shot being fully in: blink, drip, hair, hem (SRC Smith 2017) |
| One weather layer | rain or dust runs on one clock over the whole scene, on top of the joins. GUESS from 4 to 6 |
| Sound | the bed never breaks at a join; the sound that belongs to the new picture starts 2 to 4 frames before it is fully in (SRC; frames GUESS) |
| Frame rate | test 30 fps against 24 on a phone before the final render (BENCH was 30) |

Order of work: count the changes first, then place and size across each join, then sound cues, then lengths.

## Part 3. Scene 1 version A, join by join

Measured on `S1-slideshow-vA.mp4` built 17:33 (the smoothing build: joins 0.8 to 1.0 s, "light space gamma 1.6",
steady pushes, eye-trace crops) and on `S1-slideshow-vA-prev.mp4` (joins 0.45 s, sRGB). Frames stay, as he asked.

**Tested against the sources, the six fixes in `ANIM-BRIEF-S1-SMOOTH.md`:**

| Fix | Verdict |
|---|---|
| 1. Longer dissolves 0.8 to 1.0 s everywhere | **Against.** 49% of the scene is now double exposure; shots 6, 8, 9, 10, 11, 12 are never clean for 0.5 s. Sources: principle 2, 3. He liked the first half at 0.45 s |
| 2. Camera keeps moving through the join | **Supported** (moving to moving; measured steady). Keep |
| 3. All shots push in | **Neutral.** The 50K film mixed speeds and one pull-out and he found it smooth. Keep, but it is not the cure |
| 4. Eye-trace match | **Supported, but only half done.** Place is matched, size is not: a 0.9 s dissolve between a small him and a big him still shows two of him |
| 5. Linear-light mixing | **Against in this dark scene.** It adds a brightness bump at every join (principle 11). Go back to sRGB |
| 6. Pose swaps 14 to 18 frames | **Against.** A longer crossfade of two poses is a longer ghost (his own note 2026-11-06). 6 to 10 frames |

**All joins:** sRGB mixing; pose swaps 8 frames; nothing changes within 0.5 s of a join; add the rain layer and
one small movement after each join BEFORE judging smoothness again (a slideshow has no movement after the cut, so
it over-punishes every join); render one copy at 30 fps for a phone comparison. With the lengths below the
blended share falls from 49% to about 23%.

| Join | From, to | Measured now | Change |
|---|---|---|---|
| 2.0 | 1 wide, 2 two-shot | 0.9 s; brightness +18%; eye jump 19% | 0.3 s. Her line runs across it: good |
| 3.52 | 2 two-shot, 3 his face | 0.9 s; small him and big face together | 0.3 s centred 3.80, face fully in at 3.95 on "Bhool jao" (cut on her line, as the 0.45 s build did) |
| 6.35 | 3 face front, 4 face three-quarter | 0.9 s; two drawings of one face, about the same size | The risky one. 8 frames, eyes registered on eyes (place and size). Motion step: a blink at about 6.2, join on the blink |
| 9.7 | 4 face, 5 hand | 0.8 s; brightness +33%; jump 32%; shot 5 clean 0.6 s of 1.4 s | 0.3 s both sides of shot 5 (clean 1.1 s). His last words carry it. Optional: grade S1-03ha about 15% darker |
| 11.1 | 5 hand, 6 face (same setup as shot 3) | 0.8 s; brightness -24% | 0.3 s. Returning to a known setup is right (do-poji) |
| 12.9 | 6 face, 7 eyes | 0.8 s; brightness +28%; giant eyes over his chest | Straight cut-in on one line: 6 frames, eyes on eyes, shot 6's last 0.5 s pushing toward his eyes. Fully in before "Ab" 13.22 |
| 17.1 | 7 eyes, 8 top view, her exit | 0.8 s; brightness -23% | The one join with a dissolve meaning (his eyes, then what he loses): 0.45 s. Drop shot 8's swap at 17.55 (the umbrella slide is a later layer anyway) |
| 18.6 | 8 top view, 9 puddle | 0.8 s; shot 8 clean 0.1 s | 0.3 s, fully in 2 frames before the step sound 19.27 as now |
| 20.15 | 9 puddle, 10 hand and far lane | 0.8 s; brightness -20%; shot 9 clean 0.1 s | 0.3 s |
| 22.01 | 10 hand, 11 him medium | 0.78 s; jump 31%; shot 10 clean 0.5 s | 0.3 s. Start shot 11's swap at 22.6, not at 22.4 where the join ends |
| 23.4 | 11 medium, 12 full figure | 0.8 s; two of him, big and small; shot 11 never clean | Same line, pull-out: 6 frames with the head matched, OR make his head drop the cut on action: it starts in shot 11 (06b) and shot 12 opens already bowed |
| 24.445 | 12 knees give, 13 top view | 0.25 s, in on the splash | Keep. This is what the sources ask for |
| 29.0 | 13 top view, 14 hands | 1.0 s; 3.9 s and 1.6 s clean around it | Keep |
| 32.4 | 14 hands, 15 bowed head | 0.9 s, starts 0.18 s after the grip swap; push 1.12 to 1.35 in 2.2 s (8.4% a second, peak over 10) | 0.5 s (32.15 to 32.65) so the grip settles 0.4 s first. Push 1.18 to 1.35 (about 6.5%), still the fastest move in the scene |

**Said plainly:** shots 8 to 12 are five shots and five pose changes in 7.3 s. Shorter joins and no swaps near
joins will calm it, but if it still feels busy the next lever is dropping shot 9 or shot 11, not more softness.
That is his call; the frames themselves are fine.

## Sources

- Smith, "The Attentional Theory of Cinematic Continuity", Projections 2012 [read, full text]
  https://ualresearchonline.arts.ac.uk/id/eprint/21187/2/6679.pdf
- Smith and Martin-Portugues Santacreu, "Match-Action", Media Psychology 2017 [read, accepted manuscript]
  https://ualresearchonline.arts.ac.uk/id/eprint/21152/
- Smith and Henderson, "Edit Blindness", J. Eye Movement Research 2008 [read, abstract]
  https://bop.unibe.ch/JEMR/article/view/2264
- Murch's Rule of Six [read] https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch
- Dissolve, 30-degree rule [read] https://en.wikipedia.org/wiki/Dissolve_(filmmaking) , https://en.wikipedia.org/wiki/30-degree_rule
- Novak, "What every coder should know about gamma" [read] https://blog.johnnovak.net/2016/09/21/what-every-coder-should-know-about-gamma/
- RED, panning speed [read] https://www.reddigitalcinema.com/red-101/camera-panning-speed
- Ren'Py transitions [read] https://www.renpy.org/doc/html/transitions.html
- Animetudes, "Liz and the Blue Bird: Beyond Realism" [read] https://animetudes.com/2020/02/20/liz-and-the-blue-bird-beyond-realism/
- Sakuga Blog, Hosoda [read] https://blog.sakugabooru.com/2019/03/16/digimon-adventure-20/
- Summary only: RTINGS motion cadence (https://www.rtings.com/tv/learn/research/motion-cadence); Adobe's Kopriva on
  Film Dissolve (Creative Cow); La Jetee (Wikipedia, Criterion, Winona); motion comics (ComicsAlliance, USC
  Timeframing); Cutting, Brunick, DeLong, "The Changing Poetics of the Dissolve" (PDF would not load); Instagram
  accepts 23 to 60 fps (third-party spec sheets, not Meta).
- Ours, read earlier: `camera-and-cutting.md`, `notes-geography-transitions.md`, `aiden-guo-ai-anime-2026-11-16.md`,
  `inbetween-thirds-2026-11-16.md`, the course text in `~/Desktop/ai-filmmaker/research/` (sections 2.1 to 2.4).
- Our measurements [obs]: ffmpeg frames at 270x480 for brightness and frame difference; blend share and clean
  stretches from `timing-shots-vA.json`; zoom rate by patch phase correlation at full size (shot 13, 25 to 28 s);
  mid-dissolve frames and the fifteen plates looked at; 50K film settings from `lab/poster-50k/film/build.py`.

## Gaps

- **Anime join terms:** no readable source for O.L., kuro and shiro frames or kake-ai (glossary pages blocked or
  off topic). What is written here on anime rests on Yamada, Hosoda and the earlier ANN and pan notes, not on a
  production manual. No shot-level study of Shinkai or Kon was found; the Kon video essay was not re-read.
- **No study compares dissolves with cuts on still images.** The 20% blend limit, the 1.0 s clean time and the
  jump and size limits are our numbers from one benchmark film and this scene.
- **Push speed limits on stills:** no source; numbers are from our own renders he liked or rejected.
- **24 against 30 fps on Instagram:** the cadence fact is sourced, how Instagram re-times uploads is not. Test it.
- Murch's blink passage and Dmytryk's "cut in movement" are from summaries and earlier notes, not the books.
