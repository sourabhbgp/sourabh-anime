# Part 1 post-mortem (rated 2/10, 2026-10-01) and the new direction

Written 2026-10-02 from the session eleven files and three research docs:
`docs/research/sad-emotion-visuals.md`, `sad-emotion-sound.md`, `emotional-shorts-pacing.md`.

## What went wrong

1. **One comedy style for the whole reel.** `video/DESIGN.md` says "something new every 1 to 2 s, nothing
   still over 1.5 s". We applied that to the hurt too, so the sad beats ran at joke speed.
2. **Comic sounds inside the sad lines.** Beat 03 (her hurt "kaisi lag rahi hoon"): saree swish plus a
   sparkle. Beat 04: a game "hit". Beat 05 (she goes to bed): a cartoon drip on her tear, then a phone buzz
   1.5 s later. The research calls this out directly: putting a sound on every action reads as a cartoon.
3. **Comic music under her hurt.** "Bumbly March" played under the hook while she was being ignored, and
   the music switched six times in 70 s. Every switch and every ding resets the mood.
4. **No held moment.** The only quiet stretch, the bedroom beat, lasted 2.77 s. Emotional films hold 1 to 3
   shots for 6 to 14 s at the turn. The audio itself gave us no room: the pauses were 0.4 to 0.8 s.
5. **Stickers and bouncy pop-ins everywhere.** There were stickers in the hurt and a red countdown ticking
   through her bedroom. Every reference film has no overlays during the sad part.
6. **Framing.** Faces filled 70 to 80 percent of the frame. Sad shots need her small in an empty room.
7. **Too many things per minute.** 19 beats, a countdown, the soan papdi joke and three ChatGPT steps left
   no time to feel anything.

## What the research says to do

**Tone switch, all channels on one cut:** the comic music stops dead, then 1 to 2 s of room sound only
(fan, clock), the colour turns cooler and darker, cutting slows, stickers disappear.

**Sad section (picture):**
- Shots 2 to 4 s, one slow move per shot (push 1.00 to 1.04 over 4 s, smooth ease), hard cuts or soft
  dissolves.
- One or two **long holds of 5 to 8 s**: at the hurt, and at the reveal.
- Small things carry the feeling: her hands, the untouched mithai, an earring set down, the old photo, her
  back to the camera. Hide the face (bowed head, eyes in shadow) more than show tears. Small in frame.
- One tiny movement inside a hold (a blink, one tear, the pallu moving) keeps "everything moves" true.
- **Banned in sad beats:** pops, bounce easing, sparkles, stickers, shakes, whip pans, comic SFX,
  a countdown on screen.

**Sad section (sound):**
- One sad cue, uninterrupted (solo piano), entering *after* the hurt line lands, fading in over about 2 s.
- Only real quiet sounds: bangles, saree rustle, earring on the table, light switch, fan, clock. The tear
  gets no sound.
- Fewer words. Nobody says how they feel; the narrator never explains it.
- Mummy gets one theme that returns warm at the payoff (leitmotif).

**Whole reel shape:** light comedy, then the hurt (slow, quiet), then the card made from her things
(building), then the reveal hold (music at its fullest), then a laugh to release it. Sadness alone does not
get shared; the release does.

**Music shortlist (all free, all solo piano so the sound world stays the same):** light "Hand Trolley",
sad "Heartbreaking", warm "Danse Morialta" or "Reunited" (Kevin MacLeod, CC BY 4.0). Details in
`sad-emotion-sound.md`.

## What changes in our tools

- `scripts/build_mix.py` loops one music track; it needs cues for each scene (track, start, fades, level).
- `video/DESIGN.md` and the reel skill need a "sad mode" next to the comedy motion rules.
- The audio has to be re-recorded with real pauses in the sad lines: the picture cannot hold if the voice
  does not breathe.
- We now go **scene by scene**: Sourabh approves each scene before the next is built.
