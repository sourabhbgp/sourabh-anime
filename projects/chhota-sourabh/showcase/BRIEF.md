# Builder brief: Chhota Sourabh SHOWCASE (push motion design to the limit, few drawings)

Do not call the advisor. Never print Hindi (Devanagari) to the terminal (Sourabh watches this pane; it garbles); use
`voice/script-roman.txt` for the lines. Work only in `projects/chhota-sourabh/showcase/`.

Sourabh: "show what you can do, how much we can achieve with motion design" with very few drawings. Cuteness is the
point (his audience is mostly women): the 3-4 year old must look and act adorable. Read first:
`../sample/NOTES.md` (what v1 and v2 learned: HyperFrames setup, lip flap from loudness via `scripts/lipflap.py`,
loudness fix, registration), `../sample/video/` (reuse anything), `~/.agents/skills/hyperframes/` skills.

## The new method to prove: a code-drawn face on a drawn head
- `art/kid-head-blank.png`: his head with a BLANK face (only nose + blush). **Draw his eyes, eyebrows and mouth in
  SVG** on top, matching the style exactly (thick dark-brown outline, flat colours; big round eyes with two white
  sparkle highlights; HIS RIGHT eye = on the LEFT of the picture = GOLD #EAA81A, the other BROWN #663928; soft brows;
  small mouth). Look at `../cute-face/frames/CF-2.png` and `../sample/art2/*.png` for the target face. Then code gives:
  blinks, squeezed-shut fake-sleep eyes, ONE eye peeking open, pupils looking around (to the door, at the phone),
  brows up/down, 5-6 mouth shapes for speech (driven by the voice), panic face, sheepish face. If the SVG face does not
  look as good as the drawn faces at phone size, say so honestly in the notes: that is the key finding.
- Rig: `kid-body-sit.png` (torso, no head/arms), `kid-arm-phone.png`, `kid-arm-plain.png` (rotate at the shoulder),
  head on the neck with head-leads / body-follows overlap, the hair curl can bounce if you cut it out (optional).
  The head png has a small collar piece at the bottom: crop or hide it under the body.
- Room: `art/bedroom-night.png` (night, bed in the lower middle, door on the right with a warm light strip).
  Blanket: `art/blanket-front.png` came out wrong (a whole bed, day colours). **Draw the blanket in SVG** over the bed
  in the room (light blue, small yellow stars, thick outline, night-tinted), so it can wobble, rise and become a lump.

## The moment (voice `voice/take-a.mp3`, 12.3 s; words in `take-a.words.json`; check times on the waveform)
1. MUMMY, off screen, from behind the door: "Sourabh! So gaye kya?" (make her sound behind the door: a little room
   and muffle; the door light strip widens a bit as if she opened it more).
2. KID, fake sleepy, yawns: "Haan Mummy... main toh kab ka so gaya." Eyes squeezed shut, fake "zzz" bubbles, then one
   eye peeks at the door, pupil darts.
3. MUMMY: "Achha? Toh phone ki light kyun jal rahi hai?" The camera reveals the phone glow: he had it under the
   blanket (blue-white light on his face from below, glow on the blanket; light is the big showcase here).
4. KID, panicked, fast: "Woh... phone bhi so raha hai!" Panic face, snap zoom, he yanks the blanket over his head
   (lump wobbles, the phone glow still shining through the blanket), a tiny beat, out.
Before line 1, about 1 s of the quiet night room establishing (moonlight, stars twinkling, slow dolly in).

## Show the range of motion design (use what serves the joke; do not clutter)
Lighting changes (door strip, phone glow with flicker, a night grade), slow dolly and a snap zoom, depth (parallax
between room, bed, kid, blanket), screen shake or an impact frame on the punchline, cute secondary motion (breathing,
curl bounce, blanket wobble), particles (zzz, dust in the light beam, sparkle), kinetic text only for a hook line at the
top if you think it helps (Latin Hinglish, max one line). No speech bubbles: the voice carries the lines.

## Sound
Night room tone (soft, varied, never a looped hum), voice clear and first, Mummy treated as behind the door, small SFX
in gaps only (no SFX on a word, no footsteps). A soft playful bed is optional and must duck under every line.
About -14 LUFS, true peak under -1 dB.

## Deliver
`out/showcase-v1.mp4` (1080x1920, 30 fps), 6 frame grabs in `out/frames/`, and `NOTES.md`: drawings used vs what code
made, how the SVG face compared to drawn faces (honest), what looked fake, time per step. Check frame by frame first
(mouths only on his own voice, eyes correct colours on the correct side, no part separation at the neck or shoulders,
nothing frozen). Fix once if needed, then stop.
