# Skill proposal: smooth shot changes (2026-11-16)

From `docs/research/smooth-shot-changes-2026-11-16.md`. Nothing is edited yet; these are the exact lines to add.
Numbers marked GUESS come from one benchmark (the 50K film he called smooth) and Thoda Waqt Scene 1: keep the tag
until a posted reel proves them.

## 1. `reel-direction/SKILL.md`: new section after "Holds and moves"

```markdown
## Joins: plan the scene smooth before a frame is drawn (research `smooth-shot-changes-2026-11-16.md`)

A join is smooth when something carries on across it: the subject's place and size, a movement, the weather, the
sound. A longer dissolve carries nothing; it shows two pictures at once for longer.

- **Count the changes first.** Joins plus pose swaps: at most one per 2.5 s on average in an emotional scene. If the
  count is over, merge or drop beats; softness will not fix it. PROVEN (Thoda Waqt S1: 24 changes in 35 s "pains
  the eye"; the 50K film, 11 in 45 s, "perfect")
- **Every shot is fully in for at least 1 s,** and no shot under 2 s carries a pose swap. Mid-blend time (joins and
  swaps together) stays under 20% of the scene. GUESS (50K film 7%; S1 at 49% was one endless morph)
- **Pick the join by what it means,** and write it in the plan next to every cut:
  - same moment, new angle: soft cut, 6 to 8 frames;
  - time, state, or "his eyes, then what he sees": dissolve 0.5 to 1 s, only with 1.5 s clean on both sides;
  - an impact (fall, splash, door): hard or 4 to 6 frames, fully in on the sound;
  - dip to black: scene end or time jump only.
- **Same person on both sides:** either a clear change (size 1.5 times or more, or 30 degrees) with a soft cut, or
  an exact match (place within 10% of frame width, size within 15%) so it reads as one camera coming closer. A long
  dissolve between a small him and a big him shows two of him. GUESS on the numbers; the rule is from reel eight QA
- **Eye trace:** the new subject starts where the eye was (jump at most 25% of frame width), and a sound or a look
  points to it. Board it: mark the subject's spot on both panels of every cut.
- **Something moves right after every join** (blink, drip, hair, hem, a hand finishing its move): movement after
  the cut hides the cut, movement before it does not (Smith 2017). Best: the action starts in one shot and ends
  in the next (cut on action, about 3 frames of overlap).
- **One weather layer** (rain, dust, snow) runs on one clock over the whole scene, above the joins. GUESS
- **Sound bridges every join:** the bed never breaks; the new picture's own sound starts 2 to 4 frames early.
- **Camera:** the same speed and direction on both sides of a join, no stop and start; ease only at the scene's
  start and end. Push 2 to 3.5% a second; under 1.5% reads static; one deliberate move up to 6%.
```

## 2. `reel-direction/SKILL.md`: replace one bullet in "Holds and moves"

Replace the bullet that starts "**Pose changes within a shot crossfade 8 to 12 frames under a continuing slow
camera move**" (through "...both major).") with:

```markdown
- **Pose changes within a shot crossfade 6 to 10 frames under the continuing camera move,** never within 0.5 s of
  a join; a longer crossfade is a longer ghost (Sourabh 2026-11-06; S1 at 14 to 18 frames). Crossfade only on the
  same plate or registered features; two drawings of a face never dissolve into each other unless eyes sit on eyes
  at the same size. Real in-betweens replace the crossfade in the motion step. Joins between shots: see "Joins".
```

## 3. `reel-direction/SKILL.md`: add to "Storyboard check"

```markdown
8. **Join audit:** changes per second, each shot's clean time, a join type written for every cut, the subject's
   spot marked on both sides, and the movement or sound that carries each join. A scene that fails the count goes
   back to the plan, not to the builder.
```

## 4. `reel/SKILL.md`: add to "Settings that matter"

```markdown
- **Joins in a render built from stills:** mix dissolves in plain sRGB (a "linear light" mix added a brightness
  bump of 7 to 20% at every join in Thoda Waqt S1; check: mid-blend mean brightness within 2 levels of the average
  of its ends). Judge smoothness only with the weather layer and the after-join movements in: a bare slideshow
  over-punishes every join. Render one copy at 30 fps and compare on a phone before the final (24 fps is uneven on
  60 Hz screens; the 50K film was 30). The build script prints, per scene: changes per second, mid-blend share,
  the shortest clean stretch.
```

## 5. `reel-qa/SKILL.md`: one line under the transitions check (optional)

```markdown
- **Join numbers:** fail if any shot is never fully in for 1 s, if mid-blend time is over 20% of an emotional
  scene, or if the middle frame of any dissolve shows the same person twice at two sizes.
```

## Not proposed

- No change to `rough-board`: the join type belongs in the director's plan, which the board already follows.
- "All shots push the same way" is not made a rule: the film he found smooth mixed speeds and had a pull-out.
- A brightness-step limit across joins is left out until tested: he liked the first half of v2, which has steps
  of 24 to 33%.
