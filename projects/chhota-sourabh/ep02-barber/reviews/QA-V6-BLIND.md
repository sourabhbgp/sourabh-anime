# QA v6 BLIND: ep 02 barber (`final/out/preview-sarjo-v6.mp4`, 18.8 s)

Method: every frame at 4 fps (75 frames), 10 fps face crops for 0 to 6 s, per-frame difference (cuts, holds),
audio loudness every 0.25 s and onsets. Part 1 written before opening any other file in this folder.

## Part 1: BLIND (written before reading anything else)

**1. What is it about?**
A small boy is getting a haircut from a stern, mustached old barber and the cut hair keeps landing on his face. He
spots a soft white brush on the counter and lights up, hoping the barber will dust his face, but the barber uses it to
dust his own hairy forearm, puts it back and carries on cutting, leaving the boy's face still covered.

**2. What does the boy feel, moment by moment?**
- 0.0 to 0.5: neutral, blank.
- 0.5 to 1.4: first dark streaks on the forehead; half-lidded eyes, then eyes rolled up. I read this as bored or
  "looking up at the scissors", not yet as bothered.
- 1.5 to 1.7: eyes squeezed shut, mouth wobbly. **This is where I first understand the hair bothers him (about 1.5 s).**
- 1.8 to 2.6: one eye shut, the other open, mouth in a slight smile. It reads as a cheeky wink or a smirk, not
  irritation. This breaks the feeling.
- 2.6 to 3.3: extreme close-up on the nose with hair strands. Took me a second to know what I was looking at; the
  strands on the nose read like a little spider or a scribble.
- 3.3 to 4.3: cross-eyed at the nose, then eyes up with puffed "o" lips (blowing at the hair). This is the best
  irritation beat: I get "it is on my nose and I cannot do anything".
- 4.3 to 4.5: squeeze again.
- 4.5 to 5.3: cut to the barber looming above, stern; the boy looks down, worried. Good: I understand why he does not
  complain.
- 5.3 to 6.9: tired, droopy-eyed, defeated face held still, in total silence. Reads as sad and resigned, no longer
  irritated.
- 6.9 to 10.0: the brush on the counter (insert), then the wide: boy's eyes on the brush.
- 10.0 to 11.6: closer, eyes wide on the brush: wanting, hope.
- 11.7 to 13.0: barber puts the scissors down and picks up the brush; boy smiles, mouth open: delight.
- 13.0 to 14.3: barber brushes his own arm, hair flying; boy shocked, mouth wide open.
- 14.3 to 16.8: brush set back; boy looks up at the barber, upset and pleading, then down at the brush, sad.
- 16.8 to 18.8: cutting resumes; boy glances sideways with a wet eye, defeated.

**3. Does the IRRITATION read?** Weak. It is there for about two seconds (1.5 s squeeze, 3.3 to 4.5 s cross-eyed and
blowing) and then turns into sadness by 5.3 s. Why it is weak:
- The face jumps between unrelated expressions by hard swaps (bored, eyes up, squeeze, wink-smile, cross-eyed, blow,
  sad). There is no build; each face is a new idea, and one of them (the wink with a smile) says the opposite.
- I never see hair FALL. It just appears on the skin between cuts. The cause of the irritation is not on screen.
- The hair on the face is drawn as thin dark scribbles. At phone size it reads like scratches, dirt or stubble, not
  loose itchy hair.
- His body does nothing. The head is clamped under the barber's hand, but there is no wriggle, no shoulder shrug, no
  nose twitch, no hand fighting under the cape, no head shake that the barber's hand stops. Irritation lives in the
  body; here it is only in the eyes.
- No escalation: the strongest irritation is in the first 4.5 s, and the hold at 5.3 to 6.9 s (and the silence from
  5.5 to 8.0 s) lets it drain into "sad".
- Sound: from what I can measure there are snip-like hits in 0 to 5.3 s, then dead silence 5.5 to 8.0 s, then music
  from 9.75 s. Nothing in the sound says "itch" or "huff".

**4. Do I get the joke?** Yes: the barber dusts his own hairy arm with the brush the boy wanted for his face. The laugh
is at about 13.0 to 14.3 s (arm brushing plus the boy's shocked face). It is a smile more than a laugh, because I was
not suffering with the boy enough beforehand; the bigger his irritation, the bigger this betrayal would land. The
ending (14.3 to 18.8 s) is long and sad for a gag.

**5. Watch, laugh, send?** I would watch to the end (it is short and the brush gives me a question). I would smile at
the arm, not laugh out loud. I might send it to someone who hates haircuts, but probably not. **Score: 6/10.**

## Part 2: compare with the intent

Read after Part 1: `STORY.md`, `FEELING.md`, `final/timing.json`, `reference/contact-2fps.jpg`, plus a frame and a
loudness readout of `reference/ref-reel.mp4`.

### Things the plan has that I, as a viewer, did not see
`timing.json` lists 13 reactions in the opening. Checked frame by frame, most are there but too small to see:
- **Hair landing (0.43, 1.37, 2.83, 4.3 s):** no fall is drawn. A clump just appears on the skin at the cut. You get
  the effect without the cause, so the reaction looks random.
- **Head jerk plus palm press (1.40 to 1.53 s):** one or two frames of change. Reads as a pop, not as "he flinched and
  the barber pushed his head back". The one beat that shows he is trapped is gone.
- **Hand under the cape (1.97 to 2.07 s):** drawn as a faint see-through hand on the cape. It reads as a cape print,
  not a hand pushing up. I wrote "no hand fighting under the cape" in Part 1 because I never saw it.
- **Tuft hops off the nose and lands back (3.97 to 4.3 s), and again at the end (17.7 to 18.1 s):** the tuft is a
  dark star about 20 px wide and moves a few pixels. Invisible on a phone. This is the gag of the opening (blow, it
  hops, it lands back) and nobody will see it.
- **Give-up (5.33 to 6.87 s):** works as a picture, but the measured audio from **5.5 to 8.0 s is digital zero**
  (`silence` in timing.json ends at 6.37, yet nothing comes back until 8.0). There are also zero-level gaps at 0.75 s
  and 4.5 s. No room tone under anything, so the opening plays like sound effects on a slideshow. The reference's
  track never goes below about -26 dB.
- **The wink with a half smile (1.8 to 2.6 s)** and **"pickup, he smiles" (shot A, 10.07 to 11.67 s)** both break
  FEELING.md's rule 1 ("he never smiles"). The first one is where the irritation dies for a stranger.

### What the reference does that we do not
1. **The irritation is the situation, not the acting.** From frame 1 his whole face (forehead, nose, cheeks) is coated
   in hundreds of tiny short hairs. You feel the itch before anything happens. He barely moves: misery is held, not
   performed. Ours starts clean and adds a few thick black scribbles that read as scratches, dirt or stubble.
2. **One face, held.** He has one low, miserable face that changes only where it looks. We swap through seven
   unrelated faces in 5 s; no single feeling builds.
3. **It gets to the brush in 2 s.** The irritation is set up by the hairy face alone and the story moves on. We spend
   6.9 s on it, the irritation peaks at 4.5 s and then drains into sad before the brush appears.
4. **Continuous sound.** A track runs under the whole reel. Ours has holes.

The creator's "something is missing" is mostly this: **there is no visible cause behind each reaction, and the
reactions get no bigger.** Irritation reads when we see the hair fall, see it land, see him take it, and then see it
get worse. Ours shows a set of faces with hair already on them.

### Fixes, ranked (all doable with our drawn method)
1. **Redraw the hair on his face so it reads as hair (biggest win).** A dense coat of many fine, short, slightly
   curved strands in two tones (black plus a few grey-brown ones), spread over the forehead, nose bridge, cheeks and
   upper lip, getting denser with each snip. Like the reference's frame 1, not a few thick clumps. Phone check at 25%
   size: it must read as "itchy hair" with no explanation. Add one loose strand lying across an eyelash or a nostril
   (the itchiest places), visible at a glance.
2. **Show every fall, then the reaction: cause, beat, effect.** A falling-hair layer for each snip: a small clump
   drifting from the scissors down past his eyes over 8 to 12 frames, then a tick when it lands, then the reaction 4
   to 6 frames later. Make the nose tuft **three times bigger** and give the blow-off an arc high enough to clear the
   eyes (about 15 frames up and down), so "it hops off and lands right back" is the opening's laugh. Same, bigger, for
   the last tuft at 17.7 s (that is the button).
3. **One escalating face, not a menu; cut the wink.** Lock the head and change only the features (our in-place
   method), in a clear 4-step build: (a) nose twitch, (b) bigger twitch plus one eye squints, (c) full scrunch, (d)
   cross-eyed blow, tuft lands back, a furious puffed-cheek scrunch, the biggest face of the reel. Delete the
   wink-smile frames (1.8 to 2.6 s). Replace the extreme nose close-up (2.67 to 3.3 s, reads like a spider) with a
   push-in on the face that keeps both eyes and the nose in frame, so the cross-eyed look and the tuft are in one
   picture.
4. **Put the irritation in the body, and let the barber stop it.** Stretch the head jerk to 6 to 8 frames (head tips
   away, shoulders up), then the barber's palm pushes it back to centre over 6 frames with a small camera bump and the
   soft thump. That is the "trapped" joke and it explains why he cannot complain. Either draw the cape squirm properly
   (a solid bulge with a shadow that pushes up and stops at the collar, cape folds moving) or cut it; the see-through
   hand does not read.
5. **Sound: no holes, and itchy foley.** A continuous shop bed from 0 to 18.8 s (ceiling fan, street through the open
   shutter, faint radio), never digital zero. The 5.5 to 8.0 s "silence" becomes quiet room tone, not dead air. Make
   the snip louder and closer, right at his ear; give each landing a dry, crackly brush of sound, not a tick; add a
   wet sniff on the twitch and a short nasal huff on the furious scrunch. Then shorten the give-up hold to about 0.8 s
   and cut to the brush on the eye slide, so the peak of the irritation hands over straight to the hope.

Outside the irritation brief: shot A's smile at the pickup should become wide, waiting eyes with a closed mouth, as
FEELING.md H5 says. It makes the betrayal land harder.

**Score stays 6/10** (blind). With fixes 1 to 3 I would expect the opening to read in the first second and the arm
gag to get a real laugh. That is a 7.5 to 8 if the hair reads at phone size.
