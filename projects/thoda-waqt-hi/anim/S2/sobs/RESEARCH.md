# How the body moves in held-in crying (for S2-16c), 2026-11-17

Short. Sourced where a source exists; the rest is marked MINE (my reading, or measured on our own audio).

## What a "catch" is

- **A sob is an inspiratory spasm.** "A rapid series of convulsive inspiratory efforts, causing but little air to enter
  the chest", then one long breath out (classic physiology manual [1]). A 2011 ENT review describes the same reflex: a
  spasm of the diaphragm on the breath IN with the glottis closing at the same moment, which makes the sound [2].
- **So the body jerks UP and IN, fast, and stops short.** The diaphragm pulls, the throat shuts, almost no air moves:
  the ribcage and the shoulders lift in a snatch and are held there for a moment. MINE (follows from [1] [2]).
- **Crying shifts breathing to the upper chest** (shallow chest breathing under stress, not belly breathing) [3]. That
  is why crying shows in the shoulders and upper back and not in the belly.
- **Holding it in adds bracing:** raised, tight shoulders and a clenched jaw are the usual pattern when a feeling is
  held down [4] (low-quality sources, but they agree). The spasm then shows as a tremor on a tight body, not a swing.
- **After the catches the breath stutters, then settles:** a "hitching", doubled or shuddering breath in (like a
  physiological sigh: two stacked inhales, then a long out) while the diaphragm finds its rhythm again; it tapers off
  on its own [3].
- No study gives sob timing in milliseconds for adults (searched; only infant cry work exists [5]). Psychology Today
  quotes a 2014 paper: research on the neural basis of sobbing is "completely non-existent" [6]. So timing below comes
  from our own audio.

## Acting and animation

- Sadness compresses: chest caves, shoulders round, head drops; "the most heartbreaking performances are usually the
  stillest ones" [7]. A held-in cry is small.
- Animation Mentor: a character trying to hide or suppress the feeling is the stronger choice; shoulders carry effort
  and tension; the chain of motion runs head, neck, shoulders, body [8].
- Breathing is built from the core out and the parts are offset: the shoulders react a little AFTER the chest; the
  cycle is uneven (in and out are different lengths); shoulders move more than the neck and head [9].
- Anime shows trembling with shake lines on the shoulders (a comedy/chill shorthand [10]): not for this scene. Here
  the tremble is real small movement of the drawing.

## Our audio (measured on `audio/S2/S2-FINAL-norain.wav`, 40 ms RMS)

| Beat | Sound starts | Loudest | Ends | Length |
|---|---|---|---|---|
| catch 1 | 25.12 | 25.18 to 25.28 | 25.46 | 0.34 s |
| catch 2 | 25.96 | 26.02 to 26.10 | 26.36 | 0.40 s |
| her breath | 26.66 | 26.70 to 26.78 | 27.30 | 0.64 s |

(`timing.json` says catch_2 = 25.913; the sound itself starts at 25.96. The picture follows the sound.)

## Motion spec (screen px on the 1080-wide frame; the shot shows the plate at 1.20 to 1.33 x)

Scale: his shoulders are about 600 px wide on screen (about 45 cm), so 1 cm is about 13 px. A real held-in catch is
just under 1 cm (about 10 to 12 px); drawn a little bigger so it reads on a phone. Numbers are the travel of his
shoulder line (measured on her hand that lies on it). As built: `spec.py`, `REPORT.md`.

| Part | Catch 1 (25.12) | Catch 2 (25.96) | Slow breathing after |
|---|---|---|---|
| Shoulders + upper back + her hand on his far shoulder | 12 px asked, 10.6 built | 16 px | 3.7 px, then 3 px |
| Chest, collar, t-shirt creases | pull with the shoulders | the same | swell with the breath |
| His head, her hand on it, her forearm | 0: pinned on her shoulder under her hand (the plate) | 0 | 0 |
| Her face, saree, hair, room | 0 (the plate) | 0 | 0 |

The head was first planned to ride at 40%. Dropped after run 1: the model lifts the head with the body and in one
clip turned his face out. A pinned head with the shoulders hitching up toward it is also what the pose gives: she
holds his head, the spasm goes into the shoulders.

Timing of one catch (24 fps):

1. **Snatch up:** 2 frames (0.08 s), starting ON the sound. No anticipation dip: it is a reflex.
2. **Held, trembling:** 0.25 s (to the end of the sound): every third frame dips 2 to 3 px (8 shakes a second), the
   frames between walk through look-alike peak drawings, so it shivers and never freezes.
3. **Sink:** 0.45 s on twos, slowing into rest: about 5 times slower than the snatch. Catch 2 is the bigger one (the
   one he could not hold).
4. **Then breathing** (27.0 to the end 30.76), on threes: her breath 26.66 belongs to her and is not drawn (no saree
   motion). His first breath in is a shaky doubled one (two steps up with a stall, 27.0 to 27.9), a long out (to
   29.4), then one smaller breath that the scene ends on.

What it must never be: big heaving, a bounce on the way down, shoulders swinging side to side, the head lifting off
her shoulder, any motion of her face.

## Sources

1. Modified Movements Of The Respiratory Muscles (physiology manual): https://chestofbooks.com/health/physiology/Manual/Modified-Movements-Of-The-Respiratory-Muscles.html
2. International Archives of Otorhinolaryngology, Jan 2011, review of sobbing (hiccup-type reflex): https://doaj.org/article/40c88f6bae864b5f90f5d71135657fe0
3. ScienceABC, effect of crying on the body: https://www.scienceabc.com/eyeopeners/effect-of-crying-on-the-body
4. Livestrong, what happens when you hold back tears: https://livestrong.com/article/13727168-what-happens-if-you-dont-cry ; ReachLink, suppressed emotions: https://www.reachlink.com/mx/consejos-mx/estres-mx/what-happens-to-your-body-when-you-suppress-emotions/
5. Infant cry respiration (analogy only): https://pure.psu.edu/en/publications/acoustic-correlates-of-inspiratory-phonation-during-infant-cry/
6. Psychology Today, Crying it out: https://www.psychologytoday.com/us/blog/the-fainting-couch/202306/crying-it-out-the-complexities-of-mood-regulation
7. MoCap Online, emotion in game animation: https://mocaponline.com/blogs/mocap-news/emotion-animation-games-guide
8. Animation Mentor, animating sadness (Tim Ingersoll): https://animationmentor.com/blog/the-6-basic-emotions-animating-sadness-with-tim-ingersoll
9. AnimSchool, animated breathing: https://blog.animschool.edu/tag/animated-breathing/ ; Blender Artists, character breathing: https://blenderartists.org/t/character-breathing/1208159
10. Japanese with Anime, shaking lines: https://www.japanesewithanime.com/2020/03/shaking-lines.html
