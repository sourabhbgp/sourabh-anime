# Chhota Sourabh showcase v1: notes

`out/showcase-v1.mp4`: 15.0 s, 1080x1920, 30 fps, -14.2 LUFS, true peak -1.5 dBFS. Six grabs in `out/frames/`.
Source: `video/` (HyperFrames; `compositions/scene.html` is the whole scene, one `render(t)` function; `prep_room.py`,
`prep_kid.py`, `prep_audio.py`, `fill_flap.py` rebuild every asset from `art/` and `voice/`).
Voice starts at 1.0 s. One fix round was done after the first full render (bigger speech mouths), then stopped.

## Drawings used vs what code made

**Drawings used: 5 of the 7** (`bedroom-night`, `kid-head-blank`, `kid-body-sit`, `kid-arm-plain`, `kid-arm-phone`).
`blanket-front.png` is not used. No new image was generated.

**Cut from those drawings in Python (no redrawing):** the bed and the footboard lifted out of the room (wall, skirting and
floor lines continued behind them), the door leaf lifted out so it can swing, the collar piece cut off the head, the hair
curl cut out as its own part, the sleeves cut off both arm drawings, a skin mask of the face, thin edge masks for rim light.

**Made by code, everything else:**
- **The whole face**: both eyes (gold on the picture-left, brown on the right, two white highlights each), eyelid line,
  brows, mouth, blush boost, sweat drops. From it: a blink, squeezed-shut `> <` eyes, soft sleeping arcs, one gold eye
  peeking half open, pupils darting door / glow / door, pupils shrinking in panic, big shimmering eyes for the plea,
  brows up / pinched / worried, a yawn, and 8 mouth shapes (closed smile, pressed M, A, E with teeth, O, U, a mid shape,
  a wavy nervous line) that blend into each other.
- **Lip sync, not only flap**: each word has its mouth shape (Haan = A, Mum-my = M A M E, toh = O ...) timed on the
  waveform; how far it opens comes from the loudness per frame (`scripts/lipflap.py`). His mouth can only move inside
  his own two lines and the yawn.
- **Rig**: head on the neck with its own tilt, the body follows a third of it 0.12 s later, breathing, a squash on each
  jolt, the hair curl springs on every jolt, tremble when scared, arm stretch on the yawn, the phone arm swinging up.
- **Blanket**: drawn in SVG (light blue, stars, trim, outline). It wobbles, has a small tent over the phone, glows from
  inside, and is pulled up into a mound that settles with a bounce; the stars ride on the cloth.
- **Light**: night grade on the kid (colour matrix), cool moon edge on his left, warm door edge on his right that grows
  as the door opens, phone light on his face and shirt from below with flicker, glow inside the blanket and on the bed,
  pillow and wall, door strip widening + wider light on the floor, moon halo, a moon shaft, twinkling wall stars.
- **Camera**: slow dolly in for 3 s, push to his face, pull back and down for the glow reveal, snap zoom on the panic
  (4 frames, small overshoot), fast pull back for the mound. Three depth planes: room 0.9, bed + kid + blanket 1.0,
  soft motes near the lens 1.3.
- **Other**: zzz letters, dust in the door light and the moon shaft, impact flash + speed lines on the snap zoom, the
  hook line "Raat ko Mummy ki checking" (words pop in, "Mummy" hops when she speaks), the curl popping out of the mound.

## The SVG face vs the drawn faces (honest)

**It holds up at phone size.** In the frames it reads as the same boy as CF-2: round eyes, right colours on the right
sides, the sparkle, the small mouth. The acting it gives (peek, dart, squeeze, panic, plea) is far beyond what the
8 drawn poses of sample v2 could do, and every change is a number, not a new drawing.

Where it is weaker than the drawn face:
- **Line quality.** Drawn lid lines swell and taper and the eye white is a hand shape; mine are even-width strokes on a
  clean ellipse. In the 2.7x close-up (11.2 to 13.5 s) it looks a little "vector / emoji". At the wider shots you cannot tell.
- **Brows mostly hide under the fringe.** This blank head has a lower fringe than CF-2, so brows only read in the
  close-up. A head drawn with a slightly higher fringe would fix it.
- **Nothing else on the face moves.** The yawn and the shout open the mouth but the chin and cheeks stay put. A drawn
  yawn would stretch the whole face.
- **Mouths are simple.** One lip line, a tongue, sometimes teeth. Fine for chibi, plainer than a drawn laugh.
- **The test is flattering.** The night grade hides small colour and line differences. I did not put it side by side
  with CF-2 in daylight colours at the same size; that is the harder test and should be done before the kit is built on it.

My read: good enough to be the method for eyes and mouths, with one drawn head per angle. Not proven for daylight.

## What looks fake (honest)

- **Line weight mismatch.** The kid's outlines are about 4 px in room pixels, the room's are about 10. He looks pasted
  from a finer drawing. Needs room art drawn at the kid's scale, or a bigger kid.
- **The arms.** Both come out from under the blanket, so there is no shoulder or elbow on screen. The yawn stretch is
  a small forearm and hand beside the pillow (reads as a little wave); the sleeve does not follow it.
- **The mound** is a smooth dome with no folds and it is large (covers the headboard). For two frames of the pull
  (about 13.57 to 13.63 s) his hair still shows beside it.
- **Light from below is a soft wash**, not shaped light: no shadow from the nose or cheeks, eye whites just get paler.
- **Door**: it "opens" by squeezing the leaf 11 % towards its hinge. Fine at this size, not a real swing.
- **Depth**: only room vs bed group vs motes. Bed, kid and blanket move as one (they touch, so real parallax is tiny).
- **Room softness**: the 941 px room is enlarged about 2.3x to 3x in the close shots. Outlines stay clean, it is soft.
- **Mummy is only a voice and a door light.** Nothing shows her at the door (no shadow in the light).
- **The body** only breathes and leans. He never shifts his weight.
- Blanket stars stretch as the cloth rises. The impact flash is one nearly white frame: check it on a phone.

## Changes from the brief (my calls)

- Length 15.0 s: 1 s room, 12.5 s voice, 1.5 s ending.
- Start: he is looking down at his lap with a faint phone glow, jolts on "Sourabh!", shoves it under, then shuts his
  eyes. The glow goes off and comes back on in the gap before "Toh phone ki light...", then the camera pulls back to it.
- Line 4: on "phone" he pulls the lit phone out and holds it to his chest while saying it sleeps too (this is where
  `kid-arm-phone` is used), then yanks the blanket over both. A "z" rises from the mound at the end.
- No screen shake (his earlier rule): the punch is a snap zoom + flash + speed lines.
- One hook line at the top, on screen the whole time. No music (the quiet sells Mummy behind the door).
- Whisper's time for "phone" in line 4 was about 0.35 s early; all lines were re-timed on the waveform.

## Sound

- Voice leveled per line: kid -15 LUFS, Mummy -19 then -18. Mummy: top end cut (shelf -11 dB above 2.1 kHz, low-pass
  4.3 kHz), a small room echo, panned a little right; line 3 is clearer (shelf -7 dB) because the door is wider open.
- Night tone is synthesized in `prep_audio.py`: soft air + two far crickets with random pauses and slow level drift,
  about 29 dB under the voices. No fan, no loop.
- SFX only in gaps: door creak 0.48, cloth rustle 1.80, tiny pop 5.50, soft click on the peek 7.76, whoosh + soft hit
  on the snap zoom 11.10, pop when the phone comes out 11.80, whoosh + cloth + soft thump on the yank 13.56 to 13.93,
  pop for the curl 14.38.
- Sources: door creak (our synth, `projects/everyday-ai-mummy-birthday-hi/media/sfx/`), cloth (Kenney RPG audio, CC0, same
  folder), the rest from the HyperFrames media-use library (Pixabay licence). Nothing downloaded, no ElevenLabs.
- **Measured, not listened to.** How muffled Mummy sounds and whether she stays clear on a phone needs his ears.

## Checks run

- `hyperframes check`: 0 errors. Warnings left: hook line outside the YouTube Shorts safe zone (Instagram passes),
  file length, first frame has no hook text yet (words pop in over 0.4 s).
- All 450 frames on contact sheets (every 2nd frame), plus full-size checks and face strips of both his lines.
  Mouth moves only on his voice; gold eye on the picture-left and brown on the right in every open-eye frame; no gap at
  the neck at any tilt; shoulders are under the blanket; ffmpeg freezedetect found no frozen stretch (0.2 s).
- Render used the system Google Chrome in headless mode (the cached headless shell from the morning was gone).

## Time (about 30 min wall clock, 14:34 to 15:04)

| Step | Time |
|---|---|
| Read brief, v1/v2 notes, HyperFrames rules, look at all art | 6 min |
| Room layers (bed, footboard, door cut out; one redo for the skirting) | 4 min |
| Kid parts, masks, face measurements against CF-2 | 5 min |
| Voice timing on the waveform, sound mix, flap states | 5 min |
| Scene file (camera, light, rig, SVG face, blanket) | 5 min |
| Snapshots, fixes (light too strong, mound shape, panic mouth, arm angles) | 3 min |
| Render (50 s, then 25 s), frame-by-frame check, one fix (mouth size), grabs | 3 min |
