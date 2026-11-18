# Thoda Waqt ("TIME HEALS"): opening hook options (director, 2026-11-18)

Plan only. Nothing drawn, rendered, posted or touched in Edits. Contact images: `hook-options/option-1.png` to
`option-5.png` (existing film frames, new time in white, source film time in grey).

**My pick: Option 1 (his plea first).** It is the only option that works on both numbers: a hurting face that speaks
on frame 0, her cruel answer by 8 s, and 6.5 s less before the Mother, for the price of cutting the head of the file.

## What the film really does now (checked on `anim/JOIN/thoda-waqt-FULL-30fps.mp4` and the voice stem)

The brief's map of the opening was slightly off. The real one:

| Film time | Picture | Sound |
|---|---|---|
| 0.00 to 2.00 | far wide street, two tiny figures (S1-00w) | GIRL "Mujhe ab tumhare saath nahi rehna" 0.35 to 2.10 |
| 2.00 to 3.80 | two-shot from behind her, he is full body and small (S1-01) | rain only |
| 3.80 to 6.35 | his face, medium close, her sleeve and umbrella edge (S1-02a) | GIRL "Bhool jao mujhe" 3.87 to 4.74 |
| 6.35 to 9.70 | his face, three-quarter, he speaks (S1-03c/d). It opens on a blink | HIM "Tumne kaha tha" 6.70 to 7.74, pause 0.8, "kabhi chhodkar nahi jaogi" 8.55 to 10.04 |
| 9.70 to 11.10 | his hand lifts toward her, she stays turned (S1-03ha) | rain |
| 11.10 to 12.90 | his hurt face under her umbrella edge (S1-04s) | GIRL "Kaha tha to?" 11.42 to 12.12 |
| 12.90 to 17.10 | extreme close-up of his eyes, the tear (S1-04e) | GIRL "Ab mann badal gaya" 13.22 to 14.18 |
| 17.10 to 40.30 | she leaves, puddle, his hand falls, he kneels, hands grip, bowed head | no lines; the first Edits song starts at 14.30 |

Three things make the first 3 s weak, not one:
1. No face. The first face of readable size arrives at 3.80 s. The skip is counted at 3 s.
2. The first line is mixed FAR on purpose (minus 7 dB, filtered, panned left) because she is tiny in the wide. So the
   hook line is also the quietest line in the scene.
3. No music and no sound event until 14.3 s: rain and one distant voice. It sounds like a rain reel too.

So every option below puts a face on frame 0, and every option that keeps line 1 re-places it CLOSE (her line 2
placement, over her shoulder, right side) from the dry take with `audio/S1/space_s1.py`.

## Option 1: his plea first (recommended)

Cut the first 6.55 s. The film starts in the middle of the breakup, on his line. Her lines 1 and 2 go.

| New time | Picture (film time) | Move | Sound |
|---|---|---|---|
| 0.00 to 3.15 | his three-quarter face, wet, he speaks (6.55 to 9.70) | the existing slow push | HIM "Tumne kaha tha" from 0.15, "kabhi chhodkar nahi jaogi" 2.00 to 3.49 |
| 3.15 to 4.55 | his hand lifts toward her; she stays turned (9.70 to 11.10) | existing | rain |
| 4.55 to 6.35 | his hurt face, her umbrella edge (11.10 to 12.90) | existing | GIRL "Kaha tha to?" 4.87 |
| 6.35 to 10.55 | his eyes, the tear (12.90 to 17.10) | existing | GIRL "Ab mann badal gaya" 6.67 to 7.63 |
| 10.55 on | she leaves, as now (17.10 on) | existing | as now |

- **Start at 6.55, not at the cut (6.35):** the shot opens on a blink, and frame 0 must not have closed eyes.
- **Why a stranger stops:** frame 0 is a soaked boy's face under a warm lamp, and he is the one talking (the mouth
  moves from 0.15 s; every other option opens on a face that only listens). "You said you would never leave" puts the
  question in the viewer's head at once: who, and why. The answer is the cruelest line of the film and it lands by
  7.6 s. This is the pattern the research found in the winners: open inside the conflict, a character speaks to a
  character in the first second, never the climax and never a set-up.
- **Cost:** a re-cut only, the cheapest of the five. Trim the head of the joined master and fade the rain in over 3
  frames. No drawing, no scene re-render: everything after 6.55 stays in sync as it is.
- **Variant 1b (I would try it):** move "Bhool jao mujhe" onto her exit, at new 10.9 to 11.8, as she turns away in
  the high wide (film 17.45). It becomes her last word and puts a line into the silent stretch where viewers leave
  now. Cost: the voice stem rebuilt from `audio/S1/stems-S1-cut3742/` and one far placement. Sourabh's ear decides:
  the take was acted as the second half of a close sentence and may not sit right as a parting line.
- **Edits:** every song clip moves 6.55 s earlier and nothing else changes (P1 14.30 > 7.75, K hit 30.00 > 23.45,
  Kadhal 48.40 > 41.85). Scene 2 starts at 33.75 (was 40.30). Film 2:24.1.
- **Risks:**
  - It changes the approved script: two of her five lines are dropped (1b keeps one). She never says she is leaving;
    the viewer gets it from his line. I think that is clear, and she reads colder.
  - His line is soft and slow, with a 0.8 s pause after three words. If quiet first seconds lose people, this loses to
    Option 2. Do not shorten the pause: it is the approved take and the lip sync is built on it.
  - Not bolted on, and it spoils nothing: it is the same scene, started later.

## Option 2: his face on frame 0, script order kept

The same five lines in the same order. Only the first three pictures change places: face, then the two-shot, then
his line. The far wide goes.

| New time | Picture (film time) | Move | Sound |
|---|---|---|---|
| 0.00 to 2.45 | his face, medium close, her sleeve and umbrella edge (3.80 to 6.35, S1-02a) | existing push | GIRL "Mujhe ab tumhare saath nahi rehna" 0.10 to 1.85, placed CLOSE |
| 2.45 to 4.25 | two-shot from behind her: she is dry under the umbrella, he is soaked (2.00 to 3.80) | existing push | GIRL "Bhool jao mujhe" 2.80 to 3.67 |
| 4.25 to 7.60 | his three-quarter face, he speaks (6.35 to 9.70) | existing | HIM "Tumne kaha tha" 4.60 |
| 7.60 on | as now (9.70 on) | existing | as now |

- **Why a stranger stops:** his face on frame 0, and a blunt, complete line from 0.1 s ("I do not want to be with
  you any more"). The story is clear in 2 s, and the two-shot at 2.45 shows who is who before his line. Close, wide,
  close also gives a cut every 2 s, the rhythm the winners have.
- **Cost:** a re-cut, no drawing. Re-render Scene 1 shots 1 to 3 in the new order (shot list
  `anim/S1/timing-shots-vA-knee.json`; the rain layer must stay on one clock, so re-render, do not splice the MP4).
  Audio from the stems: lines 1 and 2 re-placed, line 1 remixed close, 2.10 s of rain taken out (the effects stem is
  silent for the first 12 s, so nothing else moves). Then the join again.
- **Edits:** every song clip moves 2.10 s earlier (P1 > 12.20, K hit > 27.90, Kadhal > 46.30). Scene 2 at 38.20.
- **Risks:**
  - His face in S1-02a is calm (he has not taken it in yet). It is a good picture but a mild one for frame 0; his
    hurt faces come later. Plates S1-02b (angry) and S1-02c (lips apart) exist but were dropped from the film; I would
    not bring them back without his eye on them.
  - The far wide he asked for ("a wide from a little far") is lost. It is used only once in the final film, so nothing
    later depends on it, but he liked it.
  - It does little for the second problem: the silent stretch only moves from 14 to 12 s.

## Option 3: his eyes on frame 0

The extreme close-up of his eyes opens the film for 2.3 s under her first line, then the two-shot explains it.

| New time | Picture (film time) | Move | Sound |
|---|---|---|---|
| 0.00 to 2.30 | his eyes, rain drops in his hair, NO tear yet (plate S1-04ea, as at film 12.90) | a push you can see, about 3.5 % a second; brows pinch on the last word | GIRL line 1 from 0.10, placed CLOSE |
| 2.30 to 4.10 | two-shot from behind her (2.00 to 3.80) | existing | GIRL "Bhool jao mujhe" 2.65 |
| 4.10 to 5.50 | his face, medium close, a silent beat (4.95 to 6.35) | existing | rain |
| 5.50 on | as now (6.35 on); the eyes come back at 12.05 and now they fill | existing | as now |

- **Why a stranger stops:** it is the most striking single picture in the film (two big eyes, one amber and one
  brown, water running off his hair), and the best still for the feed preview. The cold line plays over it.
- **Cost:** a re-cut plus one short new render of the eyes plate (2.3 s, without the tear). No drawing.
- **Edits:** every song clip moves 0.85 s earlier. Scene 2 at 39.45.
- **Risks:**
  - It spends the peak close-up early. We learned on this scene that the key line gets the plainest close-up, used
    ONCE. Here it is used twice; the second time (the tear) will hit less. I can defend it as a pair (dry, then
    filling), but it is weaker than the scene he approved.
  - Eyes with no face before them: for 2.3 s a stranger does not know who this is or where. The two-shot must follow
    at once, as planned.
  - Almost no time saved before the Mother.

## Option 4: she pulls her sleeve free (two new edits)

A physical beat in the first second, the thing that has worked for us before (the spoon drop). Same face shot as
Option 2, but his hand is holding her denim sleeve on frame 0. At 0.4 s she pulls it free, his fingers stay open in
the air, and her line 1 plays over it. Then exactly Option 2 from 2.45 s.

- **Why a stranger stops:** a face, a touch and a break of that touch inside half a second, with a cloth sound. The
  breakup is seen before it is heard. It also starts a small hand story: he holds (0 s), he reaches (7.9 s), the
  hand falls (18 s).
- **Cost:** two edited plates of the approved S1-02a (hand on sleeve; sleeve gone, hand open), by the hand-action
  method (edits in place on one locked plate), maybe one in-between, one cloth sound from our free library, his
  approval of the frames, then everything Option 2 costs.
- **Edits:** as Option 2 (2.10 s earlier).
- **Risks:**
  - It changes the body language he approved: his hands were open and empty, with ONE lifted hand. A grab at 0 s makes
    the reach at 7.9 s the second ask, not the only one.
  - The sleeve sits in the bottom right corner of that frame, under Instagram's like and share buttons. To be seen,
    the hand must be drawn higher and more to the left: that is close to a new staging, not a small edit.
  - Hands are our slowest drawings. This is hours of art for a reel that is already posted.
  - Continuity: in the two-shot at 2.5 s they stand a step apart with his hands down. It works only if she steps back
    as she pulls free; that must be written into the edit brief.

## Option 5: the smallest change, drop only the far wide

Start on the two-shot, as the approved script first asked ("her dialogue starts over the first image, no separate
establishing shot").

| New time | Picture (film time) | Move | Sound |
|---|---|---|---|
| 0.00 to 2.30 | two-shot from behind her, held 0.5 s longer than now (2.00 to 3.80) | a stronger push toward him, 1.06 to about 1.30 | GIRL line 1 from 0.10 |
| 2.30 to 4.85 | his face, medium close (3.80 to 6.35) | existing | GIRL "Bhool jao mujhe" 2.37 |
| 4.85 on | as now (6.35 on) | existing | as now |

- **Why a stranger stops:** two people in the rain, one dry under an umbrella with her back to us, one soaked and
  facing us. The conflict reads as a picture, and it no longer looks like a wallpaper.
- **Cost:** a re-cut; one shot re-rendered a little longer. Nothing reordered.
- **Edits:** every song clip moves 1.50 s earlier. Scene 2 at 38.80.
- **Risks:** his face is still small on frame 0 (his head is about a tenth of the frame width; her back is the
  biggest thing on screen). A readable face comes at 2.30 s, inside the 3 s window but late. The safest change and
  the smallest gain.

## Ranking

1. **Option 1, his plea first.** Fixes both numbers and costs a head trim. Needs his yes on dropping two lines.
2. **Option 2, face first, script order.** The safe one if he wants every line kept; fixes the first 3 s only.
3. **Option 3, eyes first.** The strongest still, but it spends the scene's best close-up at the start.
4. **Option 4, sleeve pull.** The highest ceiling, but hours of hand art and a changed staging on a posted reel.
5. **Option 5, drop the wide only.** Better than now, but the face is still small when the skip is counted.

## Things he should know before choosing

- **Instagram cannot swap the video of the posted reel.** A new opening only helps a new post. The clean test is a
  trial reel (shown to non-followers only, which is exactly where the 45 % skip comes from): Options 1 and 2 as two
  trial reels would tell us more than my ranking. His own rule still stands: re-cut at 48 h only if the skip is over
  35 % and daily views are near zero.
- **The hook is half the problem.** The average viewer leaves at about 0:16, in the 26 s with no line (14.2 to
  40.3). Option 1 moves the Mother to 0:34; that is still a long silence. If he re-cuts anyway, the second saving is
  in the bowed-head hold (32.4 to 40.3, 7.9 s) and the kneel wide (4.5 s): about 5 to 6 s can go without losing a
  frame he liked. It means re-timing the Edits song hits on the kneel, so it is a separate decision, not part of
  these options.
- **Looked at and dropped:** opening on the fall to his knees or on the kitchen laugh (a flash-forward: a pasted-on
  hook, spoils the ending, and none of the 21 winners in our research does it); any words on screen (no label earns
  its place here); a new voice line (not needed, the scene already has the right first line).
