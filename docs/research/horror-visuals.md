# Horror visuals for the Nani ghost hook (research, 2026-10-26)

For reel seven's hook (`projects/everyday-ai-nani-ghost-hi/hook-test/`). Sourced claims link to their source. Anything
marked **(guess)** is my reasoning or practitioner habit, not something a source states. Read section 7 (gaps) before
quoting any of this as fact.

## Do this for our hook (checklist)

1. **Darker room, one light.** Each A panel has ONE motivated source: cold moonlight from a window on one side, plus a
   faint warm diya glow far down the black hallway behind her (rim light on her shape, the Diwali tie). About 70% of
   the frame is near-black negative space: "just enough light to see our characters, but not ... the whole room"
   ([Flanagan analysis](https://www.horrorhomeroom.com/mike-flanagans-devotion-to-negative-space/)).
2. **Dark but not crushed (guess, numbers).** Shadows sit around RGB 10 to 18, never pure 0 except the planned black
   frame; her face, hands and saree stay readable (around 50 to 90). Check at 50% phone brightness before QA.
3. **Grain over everything, last.** Fine animated grain (about 2 to 4% amplitude, new seed every frame) on the full
   1080x1920 frame, then export at a high bitrate. Grain dithers dark gradients so Instagram's encode does not band
   them ([dithering and banding](https://www.forasoft.com/learn/video-quality/articles-vqm/banding-gradient-steps));
   amounts are a guess, test one upload as a trial reel.
4. **Grade cold and drained:** blue-grey shadows, a slight sickly green in skin shadows, saturation down about 40%
   (guess). The only saturated colour left is her red bangles and maroon border (the Bulbbul idea: red is the story
   colour, everything else muted ([Scroll, Bulbbul DoP](https://scroll.in/reel/965560/shooting-bulbbul-siddharth-diwan-on-creating-the-films-curated-and-calculated-look))).
5. **A1 to A3: camera locked, pixel-identical room.** Only she changes between cuts. The "moved when you weren't
   looking" jump cut works because nothing else moves ([Weeping Angels editing note, fan analysis](https://www.lawyersgunsmoneyblog.com/?p=19133)).
6. **Each jump must be a clear size step (guess):** about 35% of frame height in the door, 55% halfway, 75% at the foot
   of the bed leaning in. A3 above half frame needs Sourabh's framing exception (only B3/B4 have it now).
7. **Face visible THROUGH the hair, never fully covered:** pallu slipped off the head onto the shoulders, long loose
   grey hair falls forward in thin separate strands; one eye fully clear in a gap, nose and mouth seen through
   strands. Strands thick enough to survive a phone screen (guess).
8. **Eyes: wide, unblinking, small irises with white all around, looking DOWN at the viewer.** Wide eye whites trigger
   the brain's fear response even below awareness ([Whalen 2004, NBC summary](https://www.nbcnews.com/id/wbna6719954));
   "lifeless eyes" were the most unsettling feature in a 3,000-person study ([Lay, The Conversation](https://theconversation.com/why-the-fear-of-zombies-look-at-the-eyes-19673)).
   Natural eyes, tiny catchlight, no glow.
9. **B panels lit from BELOW by the phone screen** (she is climbing out of it): cold white-blue under-light, shadows
   falling upward. Under-light puts shadows "where they rarely occur in nature" ([PremiumBeat](https://www.premiumbeat.com/blog/working-with-uplighting-film-video)).
10. **B4 = the Smile recipe, minus the smile:** total stillness, head tilted, chin a little down, eyes wide ([Naomi Scott
    on the Smile stare](https://cinemablend.com/movies/smile-2-naomi-scott-tips-creepy-grin)). Mouth slightly open, no
    teeth, no smile. She is sad and wrong, not angry.
11. **Stillness, then a jump.** Between hard cuts she does not drift; only the slow whole-layer push. Unpredictable,
    ambiguous behaviour is what reads as creepy ([McAndrew and Koehnke 2016](https://www.gwern.net/doc/psychology/collecting/2016-mcandrew.pdf)).
12. **Silence before the hit.** Drop the room tone to near nothing about 0.5 to 0.8 s before the face rush (guess on the
    length). Silence makes the viewer fill the void with worse things (Rich Martin, Absolute Post, via [LBB](https://lbbonline.com/news/horror-sound-designs-secrets-how-audio-experts-craft-bone-chilling-scares)).
13. **The final face holds about half a second, then cut out hard.** Lights Out's last image is on screen about 0.5 s
    before the film ends, which is why it chills ([No Film School](https://nofilmschool.com/no-budget-horror-hollywood-director)).
14. **Do not stack a loud sting on every beat.** One real scare (the face rush). Sandberg skipped a loud sting on his
    final reveal because the audience was already tense ([Consequence](https://consequence.net/2016/07/film-review-lights-out)).
15. **Keep her a grieving Nani, not a churel:** no reversed feet, claws, black tongue, glowing eyes, blood, rot or
    tears. Grey-ash skin, hollow eyes, sad mouth, her own saree and bangles.

## Prompt blocks (8 panels)

House rules from `.claude/skills/reel-art/SKILL.md` apply: 4 panels per image, uploads only of mistake-free files,
pose in words, hands counted at full size. Grid A and grid B are independent, so submit them at the same time in two
tabs.

**The bedroom upload is too bright and its door is CLOSED** (warm light under it, window on the right, lamp
visible). Grid A asks ChatGPT to open the door and darken the room; the A4 plate must come from the same grid so the
room matches. Darken further in code if needed.

**Change from the current ART-MAP:** B3 there says "hair covering the whole face". Sourabh's feedback rejects that:
the face must be visible through the strands. The B3 and B4 blocks below fix it.

**Avoid these words in prompts (guess, from how image models behave):** corpse, dead body, blood, demon, possessed,
zombie, terrifying, horror movie monster, creepy smile. They invite refusals, gore or Halloween-comic results. Describe
light, pose, eyes and hair instead and call it "a quiet, eerie, sad ghost story still".

### Shared style line (paste into both grids)

```
Style: the same semi-realistic Indian cartoon style and the same character design as the uploaded character sheet
(same face shape, nose stud, faded bindi, red glass bangles, off-white cotton saree with a thin maroon border). Make it
a still from a quiet, eerie, sad Indian ghost story at night, not cute, not comic: low-key cinematic lighting, deep
black shadows that fill most of the frame, one light source only, cold blue-grey colour, desaturated, a slight sickly
green in the skin shadows, soft fine film grain. Her skin is pale ash-grey, the lips pale grey, the hollows under her
eyes dark grey-violet. Her eyes are natural human eyes with a tiny catchlight: NOT glowing. No blood, no wounds, no
tears, no claws, no backward feet, no teeth showing, no smile. Asymmetric, imperfect, real-feeling.
No text, no captions, no watermark.
```

### Grid A (uploads: `media/art/hook/uploads/bedroom-dark-empty.png`, `brand/characters/nani/nani-sheet.png`)

```
Make ONE image: a 2x2 grid of four equal 9:16 vertical panels, thin white gutters. All four panels keep the EXACT
camera, framing and furniture of the uploaded empty bedroom (the view from beside the bed, the bed in the foreground,
the wardrobe and the door at the back, the window on the right). Do not redraw or move the room; it must be identical
in all four panels, only the old woman changes. Two changes to the room, the same in all four panels: the bedroom door
at the back stands WIDE OPEN onto a pitch-black hallway, and the room is much darker than the upload, barely visible.
Light in every panel: thin cold moonlight from the window on the right falls across the floor; the bedside lamp is
off; far down the black hallway one small clay diya gives a very faint warm glow that only rims her outline. Most of
the room is near black.
The old woman is NANI from the uploaded character sheet, about 78. Her pallu has slipped off her head onto her
shoulders, and her long loose grey hair hangs forward over her face in thin separate strands.

[paste the shared style line]

Panel 1 (top left), A1: Nani stands perfectly still in the open doorway, framed by the door, feet together on the
threshold, both arms hanging straight at her sides, head bowed a little. Her hair hangs over her face; through the
strands one pale eye is just visible, looking at the viewer. She is backlit: mostly a dark shape with a faint warm rim
on her hair and shoulders and the off-white saree catching a little moonlight. She is about one third of the panel
height.

Panel 2 (top right), A2: Same camera. Nani now stands halfway between the door and the foot of the bed, on the
moonlit strip of floor. Her head is tilted hard toward her right shoulder. Her left arm hangs limp; her right hand is
half raised at waist height, old fingers loosely curled, red glass bangles at the wrist. Hair strands across her face;
one wide eye visible between strands, staring at the viewer. About half the panel height.

Panel 3 (bottom left), A3: Same camera. Nani stands at the foot of the bed, close, leaning her upper body forward
toward the viewer from the waist, arms hanging straight down at her sides. Her loose grey hair hangs straight down in
front of her face like a thin curtain, and her face is clearly visible through it: both eyes wide and unblinking,
small dark irises with white showing all around them, looking down at the viewer; mouth slightly open, sad. The cold
moonlight catches one side of her face; the rest is shadow. About half the panel height [or three quarters ONLY if Sourabh extends the framing exception to A3; decide first].

Panel 4 (bottom right), A4: Same camera, same room, same light. NOBODY in the room. The doorway is empty and the
hallway is black, with only the faint diya glow far away. Nothing else changed.
```

### Grid B (upload: `brand/characters/nani/nani-sheet.png` only)

```
Make ONE image: a 2x2 grid of four equal 9:16 vertical panels, thin white gutters. Every panel has a FLAT PURE BLACK
background (#000000), no floor, no room, no ledge drawn, no glow around her: she will be cut out. She is NANI from the
uploaded character sheet, about 78, climbing up out of a glowing phone screen toward the viewer. The ONLY light is cold
white-blue light coming from directly BELOW her (the phone screen), so the undersides of her hands, chin, nose and
brow are lit and the shadows fall upward; the top of her head fades into black. Her pallu has slipped off her head onto
her shoulders; her long loose grey hair falls forward in thin separate strands. Red glass bangles on both wrists.

[paste the shared style line]

Panel 1 (top left), B1: One thin, bony old RIGHT arm bursts up from the bottom edge toward the viewer, reaching forward
and up, elbow slightly bent, fingers spread and a little curled, palm toward the viewer, thumb on the picture-right side, five fingers, red glass
bangles at the wrist, the edge of an off-white sleeve at the very bottom. Under-lit from below. Arm only, no head.

Panel 2 (top right), B2: Both of her hands grip an invisible straight horizontal edge at
about two thirds of the panel height: fingers curled DOWN over the edge, knuckles up, thumbs underneath, bangles on
both wrists, the two hands about shoulder width apart. Just below the edge, between the hands, the top of her head
appears: grey hair parted in the middle, nothing of the face yet. Under-lit from below.

Panel 3 (bottom left), B3: Her head and shoulders have risen up above the same edge, head upright, both hands still
gripping the edge at the bottom as in panel 2. Her long grey hair hangs over her face in thin separate strands, but the
face is clearly VISIBLE through them: one eye fully clear in a gap between strands, wide, staring straight at the
viewer; the other eye half hidden behind strands; nose and slightly open mouth seen through thin hair. Under-lit from
below, shadows going up her face. Head and shoulders fill about two thirds of the panel.

Panel 4 (bottom right), B4: Same as panel 3, but her head is tilted about 45 degrees toward her right shoulder, chin a
little down, and she is completely still. The hair falls sideways with the tilt, opening over her face: both eyes
visible (the upper one clear, the lower one through a few strands), very wide and unblinking, small dark irises with
white showing all around them, the irises rolled DOWN to look at the viewer below her. Dark grey-violet hollows under
the eyes, pale ash-grey skin, mouth slightly open with no teeth showing, sad and empty, not angry, not smiling.
Under-lit from below. Her face fills about two thirds of the panel.
```

**After it lands, check at full size:** five fingers per hand, bangles on both wrists, the right arm in B1, one eye
clear in B3, eyes not glowing, no teeth, and in grid A the room identical across all four panels (diff them).

**If the model softens it (guess, common failure):** it re-lights the face brightly, makes it symmetric, opens the hair
fully or closes it fully, or turns her cute and big-eyed. Answer in the same chat with one batched correction: "darker,
keep only the light from below, hair strands across the face but the eye visible in a gap, smaller irises with more
white, no smile, keep the same character design". Do not upload the softened panel back.

## Findings

### 1. What makes a ghost face frightening

- **Eyes carry it.** Fearful (larger) eye whites drive the amygdala even when masked from awareness ([Whalen et al.
  2004, Science, NBC summary](https://www.nbcnews.com/id/wbna6719954); [Kim, Whalen et al. 2016 follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC5141961)).
  More visible sclera holds attention on fearful faces longer ([PLOS ONE 2023, 249 adults](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10191328/)).
  In uncanny-face research, people focus on the eyes more than any other feature ([The Psychologist](https://bps.org.uk/psychologist/eroding-uncanny-valley)),
  and convincingly human faces with lifeless eyes, or eyes whose emotion does not match the face, were the most
  unsettling ([Lay, The Conversation](https://theconversation.com/why-the-fear-of-zombies-look-at-the-eyes-19673)).
  For us: wide eyes, small irises, white all round, flat stare, sad mouth (a mismatch between dead eyes and a sad
  mouth is on-brief and still unsettling).
- **Hair over the face (onryo / yurei).** The long black hair and white clothes of Sadako and Kayako is a convention
  older than Ringu's novel ([nippon.com](https://www.nippon.com/en/japan-topics/g02632/)); hair is a recurring source of
  dread in J-horror ([Scherer, NOAG](https://www.oag.uni-hamburg.de/noag/noag-187-188-2011-2012/scherer.pdf)). Kayako is
  "long dark hair covering her pale face, unsettling wide eyes" ([fandom summary, weak source](https://ultimatepopculture.fandom.com/wiki/Kayako_Saeki)).
  Why the half-hidden version beats the fully hidden one (guess, consistent with the creepiness research): a fully
  covered face is a symbol (a wig), the viewer reads it as a costume; a face you can partly see is a person, and the
  ambiguity of what the hidden half is doing is the threat ([McAndrew and Koehnke: creepiness = ambiguity of threat](https://www.gwern.net/doc/psychology/collecting/2016-mcandrew.pdf)).
- **Stillness and wrong posture.** Naomi Scott on the Smile stare: "It's the stillness ... head tilted down a little
  bit, eyes wide" ([CinemaBlend](https://cinemablend.com/movies/smile-2-naomi-scott-tips-creepy-grin)). A fixed
  expression reads as wrong because real faces keep moving ([George Cox](https://georgecox.substack.com/p/smile-2022)).
  Our still images are an asset here: a drawn face that never blinks under a slow push is exactly "too still".
- **Wrong movement.** Ringu filmed the actress walking backwards in a jerky way and reversed it for Sadako's gait out
  of the TV ([Wikipedia, Ring](https://en.wikipedia.org/wiki/Ring_(film))). We cannot animate her, but the same
  "impossible" feel comes from her being in a new place each cut with no in-between (guess).
- **Skin and light.** Under-light inverts the face: brow dark, nostrils and chin bright ([Melies](https://melies.co/cinematic-techniques/lighting/under-light);
  [No Film School](https://nofilmschool.com/2016/10/8-spooky-lighting-techniques-you-can-use-your-horror-film)).
- **Scary vs silly vs gory on a phone (guess).** Silly: glowing eyes, big red mouths, shrieking open jaws, Halloween
  green faces, too much detail at small size. Gory: wounds, blood, rot. Scary: small facts that are wrong (one eye in a
  gap, head angle, the empty doorway). On a 6-inch screen a small face loses detail, so the visible eye must be large
  in the panel and the strands bold.

### 2. Light and darkness

- **Negative space.** Flanagan's empty, partly lit frames make viewers scan the dark; the Bent-Neck Lady appears in a
  space already established as empty ([Horror Homeroom](https://www.horrorhomeroom.com/mike-flanagans-devotion-to-negative-space/)).
  Our A4 (empty room) and the black hallway are this device.
- **Too dark on streaming is real.** Immaculate's director said the film looked too dark on streamers and compression
  hits dark scenes hardest ([Film Stories](https://filmstories.co.uk/news/immaculate-director-unhappy-with-films-look-on-streaming-services/);
  [A.V. Club](https://avclub.com/immaculate-director-movie-too-dark-streaming-on-demand-1851503962)). Game of Thrones'
  "The Long Night" is the famous case ([Interesting Engineering](https://interestingengineering.com/why-latest-game-of-thrones-ep-the-long-night-looked-so-dark)).
- **Banding and grain.** 8-bit video has 256 levels, encoders round away faint dark gradients; grain acts as a natural
  dither, but dither added before a lossy encode can be quantised back out, so it must be visible enough to survive
  ([Fora Soft](https://www.forasoft.com/learn/video-quality/articles-vqm/banding-gradient-steps);
  [Fora Soft, dithering](https://www.forasoft.com/learn/video-encoding/glossary/terms/dithering)). Exporting
  "healthier" gives the platform more to work with on gradient-heavy reels ([Visnalize](https://visnalize.com/blog/instagram-media-specs-compression-guide)).
  Our radial #0b0e14 to #141924 background gradient is exactly the kind of surface that bands: grain on it is
  required, not decoration.
- **Darkness that holds detail.** A Tumbbad review notes the shadows are deep but "hold information without feeling
  crushed", one scene reportedly lit by an oil lamp ([Alternate Ending, critic's claim](https://www.alternateending.com/2024/04/tumbbad-2018.html)).
- **Colour as story.** Bulbbul's DoP lit the forest red for her transformation, green-blue for her past, and lit her in
  half light after Satyajit Ray's Devi poster ([Scroll](https://scroll.in/reel/965560/shooting-bulbbul-siddharth-diwan-on-creating-the-films-curated-and-calculated-look)).
  For us: cold blue-grey for the ghost world, one warm diya point for the Diwali she missed (guess at meaning, but
  motivated).

### 3. Jump scares and dread in short video

- **Short-form proof:** Lights Out (2013) hooks in about 12 s over 3 shots, uses 13 shots in about 2.5 min, saves sound
  for key moments, and ends on a half-second image ([No Film School](https://nofilmschool.com/no-budget-horror-hollywood-director));
  the core is one universal fear, the dark ([Consequence](https://consequence.net/2016/07/film-review-lights-out)).
  Mama (2008, 3 min) worked on one image, a blurry figure at the end of a dim hallway; reviewers said repeating it in
  the feature wore it out ([ScreenCrush](https://screencrush.com/mama-short-film/)). Lesson: one strong image, used once.
- **Restraint.** Sandberg wants suspense over "jump-scares that come out of nowhere" ([NME](https://www.nme.com/?p=1809774)).
  Our hook has three hard cuts with thuds before the real scare: keep those thuds low so the face rush is the only
  loud hit.
- **Startle theory.** Baird's study of 100 American horror films defines the startle as a threat set up (often
  offscreen), then a sudden visual paired with a sound burst; offscreen suggestion raises imaginative investment
  ([Baird dissertation](https://www.ideals.illinois.edu/items/20304); [Offscreen, The Thing case study](https://offscreen.com/view/engineering-shock-part-1)).
  For us: the empty room (A4) is the offscreen threat; the hand coming out of the card is the payoff.
- **"She moved when you weren't looking."** A jump cut instead of a reverse shot mimics the Weeping Angels' movement
  ([analysis](https://www.lawyersgunsmoneyblog.com/?p=19133)); The Ring uses jump cuts to put Sadako suddenly in front of
  her victim ([CUNY OpenLab](https://openlab.citytech.cuny.edu/chengarth1112s2016/2016/04/)).
- **Timing in frames (guess, at 30 fps):** hold each A panel 12 to 18 frames (long enough to find her, short enough to
  feel the jump); glitch 10 to 14 frames; face rush 5 to 6 frames; the final face before black about 15 frames (the
  sourced half second). A false scare works best when the viewer relaxes for 1 to 2 s first; in a 5 to 9 s hook there
  is no room, so the empty room A4 doubles as the false relief.
- **Cheap vs effective (synthesis):** cheap = a loud sound over nothing, or the same trick repeated; effective = the
  scare pays off something the viewer was already watching (her getting closer), then ends fast.
- **Vertical horror creators:** Sandberg has made standalone micro-horror films for TikTok ([Morbidly Beautiful](https://morbidlybeautiful.com/jump-scares-and-short-clips-tiktok-horror/));
  the Molins festival's 20 Second Terror Mills moved to 9:16 for TikTok and Reels with a J-horror category ([Molins](https://www.molinsfilmfestival.com/eng/2025/07/10/el-concurs-de-20-segons-del-festival-celebra-10-anys-i-fa-un-salt-endavant-el-format-canvia-pero-lessencia-continua/));
  Riley Bona's TikTok horror shorts ([Time, 2020](https://time.com/5825674/horror-tiktok-videos/)). I found no reliable
  data on Indian Reels horror creators.
- **Pop-out trend:** the normal version (subject steps out of a phone, scaled up, casting a shadow on the hand) is
  documented ([Picsart](https://picsart.com/blog/pop-out-of-phone-trend-tutorial/)). I found no horror version: ours is
  original, which is good for the hook but means no proof it works.

### 4. Indian horror visual language

- **Ramsay template:** fog, decaying havelis, candles, graves, cheap shock jump-outs and ketchup blood
  ([Certified Forgotten](https://certifiedforgotten.com/bandh-darwaza); [Acta Orientalia Vilnensia](https://journals.vu.lt/acta-orientalia-vilnensia/article/view/3933)).
  Indian viewers know this look and half-laugh at it; avoid the theatrical bits (guess).
- **Tumbbad:** rain, almost no daylight, lamp light, darkness that still shows detail ([Scroll](https://amp.scroll.in/reel/898196/scroll_in);
  [Color Culture](https://colorculture.org/tumbbad-cinematography-analysis/)).
- **Bulbbul:** the chudail reworked as a sympathetic figure; a red blood moon as story colour; stable central framing
  for the powerful present, edge-of-frame for the unstable past ([Scroll](https://scroll.in/reel/965560/shooting-bulbbul-siddharth-diwan-on-creating-the-films-curated-and-calculated-look);
  [Revenant Journal](https://www.revenantjournal.com/contents/from-chudail-to-devi-analysing-death-evil-and-monstrous-femininity-in-bulbbul/)).
  Proof that an Indian audience accepts a ghost who is scary AND sad.
- **Stree:** a folk ritual phrase ("O Stree kal aana" written on doors) became the thing people remember
  ([Wikipedia](https://en.wikipedia.org/wiki/Stree_(2018_film))). Our "Beta... aa jao" can work the same way: an
  ordinary family phrase made wrong (guess).
- **Churel markers to EXCLUDE:** reversed feet, long claw fingers, wild hair with a bulging belly, black tongue; the
  churel is a vengeful revenant who preys on men ([Wikipedia, Churel](https://en.wikipedia.org/wiki/Churel);
  [Urban Legends](https://www.urbanlegendsmysteryandmyth.com/2025/09/the-churel-south-asias-legendary-ghost.html)).
  Using them turns Nani into a demon.
- **The respectful frame:** in Hindu practice the dead are ancestors honoured with food in Pitru Paksha; the rites are
  said to satisfy "unfulfilled desires" that hinder the onward journey, and neglected rites leave a restless preta
  ([Wikipedia, Pitru Paksha](https://en.wikipedia.org/wiki/Pitru_Paksha); [eSamskriti](https://esamskriti.com/e/Culture/Indian-Culture/Shraddha-Tarpan,-A-Debt-Every-Hindu-Must-Repay--1.aspx)).
  Nani is that: a soul held back by one wish (to be called for Diwali). Eerie, sad, never evil. Loose open hair and a
  pale saree are the everyday Hindi-film ghost signals (guess; Meheli Sen's [Haunting Bollywood](https://utpress.utexas.edu/9781477311578/haunting-bollywood/)
  covers the Hindi gothic but I did not verify this motif in it).
- **Reads disrespectful (guess):** gore, a grin, rotting skin, a demon voice, glowing eyes, mocking her age, or showing
  her as punishing the family. Her own bangles and saree kept exact keep her Nani.

### 5. Sound, only as it shapes picture timing

- **Silence before the hit** lets the viewer's fear fill the void; a hit can follow, but restrained (Rich Martin via
  [LBB](https://lbbonline.com/news/horror-sound-designs-secrets-how-audio-experts-craft-bone-chilling-scares)).
- **Reversed whispers** under brief image flashes (Longlegs' sound designer reversed his own whispered lines) ([Bloody
  Disgusting](https://bloody-disgusting.com/interviews/3822063/longlegs-sound-designer-eugenio-battaglia-talks-hidden-messages-disturbing-soundscapes-interview/)):
  fits our rewind.
- **Infrasound is not a fear button.** Tandy linked a 19 Hz fan tone to "ghost" feelings ([Wikipedia](https://en.wikipedia.org/wiki/Vic_Tandy)),
  but the Goldsmiths Haunt project found no measurable effect ([PsyPost](https://www.psypost.org/new-research-indicates-sounds-you-cant-hear-can-spike-your-cortisol-levels-offering-a-biological-reason-for-sudden-creepy-feelings/)),
  and phone speakers cannot play it anyway. Use a low rumble as felt texture on headphones only.
- **Picture consequences (guess):** the whisper "Beta... aa jao" lands on B4's still face (the stillest image gets the
  closest sound); the stinger cut-off coincides with a hard cut, never mid-shot; the face rush and the slam share the
  same frame.

### 6. Prompting image models for horror

- **Name the light and the wrong detail, not "scary":** describe deep shadow, one wrong detail and the empty space
  ([Morphic guide, vendor page](https://morphic.com/resources/nsfw-ai/horror-images)); one practical light source;
  "no gore, atmospheric tension", fog, desaturated cold tones; "no text, no watermark" ([Carat GPT Image prompt gallery](https://carat.im/en/prompt-gallery/horror-atmosphere)).
  Vendor sources, so treat as practice, not proof.
- **Policy:** OpenAI's stated rule bars extreme gore except in suitable artistic or news contexts; GPT-4o image gen was
  reported as more permissive than DALL-E 3 ([Leon Furze](https://leonfurze.com/2025/03/28/openai-has-improved-its-image-gen-but-do-we-need-more-offensive-ai/)).
  We need no gore, so the risk is softening, not refusal. Never name or resemble a real person.
- **Known failures (guess, from practice):** faces re-lit to be readable; symmetry; big cute anime eyes; hair either
  fully over the face or fully off; glowing eyes added for "ghost"; age drift (she gets younger); the grid's room
  changing between panels. The prompts above name each of these.
- **Getting "face through hair" (guess):** say "thin separate strands", "like a thin curtain", "one eye fully clear in
  a gap", and say where each eye is. "Hair over her face" alone gives a full mop.
- **Keeping the character:** upload the sheet and repeat her fixed details (nose stud, faded bindi, bangles, maroon
  border) in the prompt; let the lighting and grade do the horror, not changes to her design.

### 7. Gaps (stated, not papered over)

- No frame-by-frame timing source for jump scares; all frame counts above are guesses except the half-second end hold.
- No reliable source on Indian Reels horror creators or on a horror "pop out of phone" version.
- No first-party Instagram doc on dark-video encoding; the grain advice comes from general encoding sources.
- Prompting advice comes from vendor pages and practice; test it on grid B first.
