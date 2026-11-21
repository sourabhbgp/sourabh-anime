# Builder brief v2: Chhota Sourabh sample WITH VOICE and the new cute design

Do not call the advisor. Read `BRIEF.md` and `NOTES.md` (your v1 work, `video/`) first, then change v1 into v2 in the
same `video/` project. Never print Hindi (Devanagari) text to the terminal: Sourabh watches this pane and it garbles.
Use `voice/script-roman-v2.txt` to know the lines; read Devanagari files only inside scripts.

Sourabh's direction: **cuteness is everything** (face + voice). His audience is mostly women; Chhota Sourabh (3-4) must
look and move adorable: soft bouncy motion, never stiff or mean. Voice replaces text: **no speech bubbles**.

## New inputs
- Kid, new cute design: `art2/` (1024x1536 RGBA, all the same scale; register them by feet and head, measure bboxes):
  `kid-scold-open`, `kid-scold-closed`, `kid-scold-blink`, `kid-scold-down`, `kid-scold-down-closed`, `kid-caught`,
  `kid-grin`, `kid-grin-talk`. Do the same art prep as v1 if needed (no motion marks).
- Voice: `voice/take2-b.mp3` (16.2 s, ElevenLabs: the kid = Bholu voice, Mummy = Mummy voice) and
  `voice/take2-b.words.json` (Whisper segments with word timestamps). Lines in order (roman):
  1 KID stern: "Kitni baar bola hai, Bhalu? Ek baar mein sunte kyun nahi!"
  2 KID stern: "Bilkul apne Papa pe gaye ho!"
  3 MUMMY amused, laughs softly: "Arre! Yeh toh mera dialogue hai."
  4 KID sheepish, giggles: "Hehe... main toh Bhalu ko padha raha tha, Mummy."
  5 MUMMY warm: "Bilkul mujh pe gaya hai."
  Check the exact line start/end times from the words file and the waveform yourself.
- Mummy: `art/mummy-peek.png` (hand over mouth: use for line 3, no mouth flap, laugh shakes),
  `art/mummy-smile.png` + `art/mummy-smile-talk.png` (mouth closed / open: flap for line 5).
- Room and teddy: `art/bg-living.png`, `art/teddy.png` (as v1).

## The beat (follow the voice, about 17 s)
- Hook title at the top from frame 0 for the whole film (Latin Hinglish, same pill as v1): **"Jab Mummy ki daant yaad ho jaaye"**.
  No second title (Mummy now says the last line). No other on-screen words.
- Lines 1-2: kid scolds the teddy. **Mouth flap driven by the voice loudness** (open when loud, closed in gaps; see
  `scripts/lipflap.py` for our way), alternating finger-up and finger-down poses on the stressed words, cute bounces,
  one blink. Teddy guilty wobbles.
- Mummy slides into the doorway just before line 3 (during the gap after line 2). On her line 3 the camera moves
  closer towards her (her face must read at phone size: Sourabh noted she was too small in v1), kid swaps to caught
  with the jump, sweat drop. Keep the teddy fall only if it stays clean (not half behind his legs); otherwise a small
  topple off-frame or no fall.
- Line 4: camera back to the kid, kid-grin / kid-grin-talk flap on his voice, shy sway, a giggle bounce on "Hehe".
- Line 5: camera eases to frame both, Mummy flaps on her line (smile / smile-talk), hearts or sparkles near the kid at
  the end, short hold, out.
- Mouths open only while that character's voice is heard; the other character's mouth stays closed.

## Sound
Voice on top and clear. Keep the v1 music bed and SFX but duck the music well under every line (voice first). No SFX
on top of a word. Final about -14 LUFS, true peak under -1 dB.

## Deliver
`out/sample-v2.mp4` + 6 frame grabs in `out/frames-v2/` + a short "v2" section appended to `NOTES.md` (what changed,
what still looks fake). Check frame by frame before you stop (mouth only on its own voice, no position jumps, Mummy
only inside the doorway, text readable, nothing frozen). Fix once if needed, then stop.
