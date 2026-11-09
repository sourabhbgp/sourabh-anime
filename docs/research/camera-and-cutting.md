# Camera and cutting: how often to cut, when to hold, how to move (research 2026-11-03)

Why: reel eight Scenes 1 to 3 draft, 30 shots in 58 s (mean 1.9 s, every shot about the same length), a new
picture on every line, every shot slowly zooming, 0.3 s fades. Sourabh: "like a train: move, move, next, next",
no time on the mother's face. This adds to `filmmaking-shorts.md`, `emotional-shorts-pacing.md` (ad timings),
`sad-emotion-visuals.md` (sad-beat recipes), `direction-learning/notes-stills-vertical.md` (180 rule, eyelines,
9:16 staging) and `keyframes-method.md`; nothing there is repeated.

Tags: **[read]** page read; **[summary]** search summary only; **[obs]** our own measurement or inference.
Dashes inside quotes are replaced with commas.

## 1. Shot length: the numbers

- Hollywood average shot length (ASL) fell from about 10 s in the 1930s and 1940s to under 4 s after 2000, in
  every genre including drama and animation. Shorter shots go with more on-screen motion in action and comedy,
  but **not reliably in drama** (r = -.24) or animation (-.03). Moving-camera shots fell from 16% (1959) to 6%
  (1999). Cutting, DeLong, Brunick, Iricinschi, Candan 2011 [read] https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803/
- Anime: Kohara 2013, 22 films. Miyazaki avoids both very long and very short shots; Oshii runs long, Hosoda
  short; shot lengths are set in the director's storyboard. Spirited Away ASL about 5.1 s (inferred from a table
  row) [summary] https://journals.sagepub.com/doi/ref/10.1177/1746847713487472

**Our measurements** [obs]: YouTube uploads at 360p, ffmpeg scene detection (threshold 0.25, cuts under 0.3 s
merged). Slow dissolves and near-still wides merge into one "shot", so long values are upper bounds.

| Film, section | Shots | Median | Longest |
|---|---|---|---|
| Up "Married Life" (9yjAFMNkCDo), wedding to nursery | 24 | 3.0 s | 7.2 s |
| same, the loss (doctor, Ellie alone in the garden) | 6 | 2.2 s | 12.0 s (doctor's office, wide through a dark doorway, a fade), 8.7 s (Ellie alone) |
| same, saving jar and tie montage (time passing) | 27 | 1.4 s | 0.3 to 1.0 s tie shots |
| same, ageing to death | 14 | 4.3 s | about 19 s (hill to hospital, joined by dissolves), 9.7 s |
| Grave of the Fireflies, Setsuko's death (R7TqfAHuukI) | 21 | 3.7 s | opens on a 19 s wide; ends on about 50 s of near-still wides of the same room |
| Your Name, kataware-doki (frIul5u5dXc) | 65 | 3.0 s | 18.5, 16.2, 13.5, 13.3 s |

What this says [obs]: emotional scenes are not slow on average (medians 2 to 4 s). They have **variance**: quick
shots, then one or two holds three to six times longer, placed at the loss. Up's grief beats are **wides**, not
close-ups (doctor seen through a doorway, Ellie small in the garden); Fireflies keeps returning to one wide master
of the room. Our draft had the opposite shape: no variance, no hold, a close new picture on every line.

## 2. When to cut, when to hold

- Murch's Rule of Six: emotion 51%, story 23%, rhythm 10%, eye-trace 7%, 2D plane 5%, 3D space 4%; "don't ever
  give up emotion before story" [read] https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch
- Murch: the cut is a blink that separates one thought from the next; on The Conversation he kept cutting where
  Hackman blinked [summary] https://candlerblog.com/2012/02/07/murch-on-blinking . A cut means a new thought; a
  new line is not automatically a new thought [obs].
- Dmytryk: "Never make a cut without a positive reason"; some scenes need no cuts at all; "when undecided, cut long
  rather than short"; "cut in movement"; cut for emotional values over matches [read]
  https://www.provideocoalition.com/seven_rules_for_film_and_video_editors/ ; "edit on reaction rather than words"
  [summary] https://www.mariamghani.com/docs/dmytryk_eisenstein.pdf
- Editors Hamilton and Smith: being on the listener is "emotionally more interesting" than the speaker; important
  information stays on camera [summary, secondary recap] https://videohighlight.com/v/Ehvh5adVqMo
- StudioBinder: open on the master for geography; save close-ups for "the most emotional moments"; a pause left
  between lines "can change the feel of a conversation"; back-and-forth between talkers turns repetitive, break it
  with inserts [read] https://www.studiobinder.com/blog/how-to-edit-a-dialogue-scene/

## 3. Emotion and "ma"

- Miyazaki to Ebert: "We have a word for that in Japanese. It's called ma. Emptiness. It's there intentionally"; the
  time between his claps is ma. "If you just have non-stop action with no breathing space at all, it's just
  busyness" [read, quoted] https://nofilmschool.com/2013/09/master-of-ma-director-hayao-miyazaki-set-to-retire
- Anime holds still shots partly for cost, and borrows Ozu's pillow shots, "a rhythmic pause, as if the life of a
  scene is taking a breath". Because moves are rare they "can't help but make an impression" [read]
  https://www.animenewsnetwork.com/answerman/2018-01-31/.127150
- Hosoda: deliberate static frames, two fixed frames as the halves of a conversation; the camera moves for joy,
  entrances and exits [read] https://cinapse.co/2022/01/the-boundless-frame-of-mamoru-hosoda/
- Dezaki's "postcard memories": the motion freezes into a painted still at the emotional climax [summary]
  https://en.wikipedia.org/wiki/Osamu_Dezaki
- Ad data (holds of 5 to 14 s at the turn, scaled to 5 to 8 s for a reel): `emotional-shorts-pacing.md`.
- Gap: no Korean or Indian drama shot data found.

## 4. Moving the camera

- Ken Burns: "any movement, however dazzling or frenetic, if it doesn't have meaning, it doesn't have a place";
  movement can come from "anxiety that if I don't move ... I'll lose my audience"; "all real meaning in this world
  accrues in duration"; "there are times when you absolutely have to stop and look and drink it in". Editor Douglas:
  "If it's a powerful image, I wouldn't mess around with it." Menell: movement is a "crutch" if overused [read]
  https://www.poynter.org/news/meaning-motion-ken-burns-and-his-effect
- Deakins: "If the camera moves it's got to be for a reason"; tension builds "just by holding a shot" [read]
  https://hazlitt.net/node/10611811
- A slow push-in reads as motivated at a realisation, when the story shifts; during neutral dialogue it feels
  arbitrary; stillness is also a choice [summary] https://howtofilmschool.com/dictionary/motivated-camera-movement/
- A dissolve conventionally means time has passed; most films keep dissolves "to a minimum"; 6 to 12 frame
  dissolves can soften a hard or jump cut [read] https://en.wikipedia.org/wiki/Dissolve_(filmmaking)

## 5. Coverage

Master first, then singles and inserts; tighter as the scene heats up; the close-up saved for the peak (StudioBinder
above). Fixed setups reused for the whole talk, 180 rule and eyelines are already in `reel-direction/SKILL.md` and
`notes-stills-vertical.md`. Added here: Fireflies and Up keep coming back to one wide of the room [obs], and a
fresh angle for every line reads as "next, next" [obs, Sourabh 2026-11-03].

## 6. Short-form vertical

- No rigorous study links cut frequency to retention; claims like "cut every 0.5 to 1 s" are unsourced vendor
  copy [summary, search 2026-11-03].
- TikTok's ad guide: over 63% of the highest-CTR ads put the key message in the first 3 s; no sample or method
  published, and these are ads, not stories [summary] https://ads.tiktok.com/business/library/Auction_Ads_Creative_Tips.pdf
- Mosseri (recap, not official): drop-off at the start means a weak hook; drop-off in the middle means storytelling
  and editing [summary] https://www.antoinebuteau.com/lessons-from-adam-mosseri.md
- Our own data on 21 viral emotional Indian Shorts (`emotional-shorts-openings.md` item 8): the animated ones hold a
  shot 1.5 to 3 s and add a new beat inside it; live-action ones cut every 0.5 to 1.5 s in the opening only [obs].
  So: fast hook, then the story's pace.

## Rules for our reels

1. **Recommended change, for Sourabh's call.** `reel-direction/SKILL.md` (2026-11-03) says "every shot has a slow
   eased push or pull". The evidence says that is the train: Burns, Douglas and Deakins (move only for meaning),
   ANN (rare moves carry weight). Split the two problems: instant pose swaps hurt (fix: crossfade the pose 8 to 12
   frames, keep that rule) versus every shot moving (fix: most shots camera-still). "Everything moves" is kept as
   picture alive, camera still: blink, breath, hair, lamp, fan. [read: Poynter, Hazlitt, ANN]
2. **Cut only on a new thought,** not on every line: a look, a reaction, a turn, new information. Several lines
   from one person in one feeling stay in one shot with lip flap. [read: Murch, Dmytryk]
3. **Shot lengths by beat:** hook 1 to 1.5 s; setup and plain dialogue 2 to 3 s; emotional dialogue 3 to 5 s;
   each emotional scene has one or two holds of 6 to 10 s on her face or on a small wide; time-passing montage
   1 to 1.5 s. [obs: Up, Fireflies, Your Name medians and holds; `emotional-shorts-pacing.md`]
4. **Vary the length on purpose:** quick shots before the hurt, then the hold. Never four shots in a row within
   0.5 s of each other's length. [obs: the three films; the draft]
5. **His careless line plays over her face.** Show him for the first words, then cut to her while he is still
   talking (L-cut) and stay on her after he stops. The reaction is the shot. [read: Dmytryk, StudioBinder;
   summary: Hamilton/Smith]
6. **Three or four setups per scene, reused:** one wide master, one single each, one insert. Return to the master
   at least once; save one angle not yet seen for the turn. [read: StudioBinder; obs: Fireflies, Up]
7. **The emotional peak is held at a medium or wide, not a face-filling close-up;** the close-up is spent once, at
   the peak, if at all. [obs: Up doctor and garden, Fireflies room; read: StudioBinder "sparingly"]
8. **At most one or two camera moves per scene, each with a motive:** a slow push-in only at a realisation (her
   understanding, his noticing); a tilt or pan to reveal someone. Push 2 to 4% over the hold, eased; no move
   shorter than 3 s. Every other shot is camera-still. [read: How to Film School summary, Poynter; numbers
   from `sad-emotion-visuals.md`, obs]
9. **One ma per emotional scene:** 2 to 3 s with no line after the hurt, on her face or an empty corner of the
   room, room sound only. [read: Miyazaki, ANN pillow shots]
10. **Hard cut inside continuous time;** a dissolve (12 to 18 frames) only when time passes, or a short 6 to 12
    frame soften on a pose change. No 0.3 s fades between consecutive moments. [read: Wikipedia dissolve]
11. **Hook fast, then the story's pace:** the first 3 s carry the conflict; after that, no rule says cut faster,
    and the middle is won by story, not cut rate. [summary: TikTok guide, Mosseri recap; obs:
    `emotional-shorts-openings.md`]
12. **Check before building:** list each scene's shots with seconds and mark which move; if more than a third of
    shots move, or no shot is over 5 s in an emotional scene, re-plan. [obs]
