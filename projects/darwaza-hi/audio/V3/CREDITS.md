# Darwaza v3 (the whole reel): sound and music credits

Built by `mix_v3.py` on the reel clock. Everything from the Hook, Scene 1 and Scene 2 is reused from `../H/CREDITS.md`,
`../S1/CREDITS.md` and `../S2/CREDITS.md` (Freesound CC0, same files, same uses). Midvinter (Scott Buckley) is no longer used:
the bansuri replaces it everywhere, so the reel needs no CC BY music credit.

## Voices
ElevenLabs Text to Dialogue (eleven_v4, stability 0.0), our subscription. No ElevenLabs sound effects or music.
- Reused, approved: Hook take E (`../H/takes/line-e.wav`, re-timed for option A, the last "aayi!" cut to "aay..." by the box);
  Scene 1 take A (his sweater line trimmed at its two pauses inside the take); Scene 2 takes A, B, C as Scene 2 picked them.
- New (`takes/`): `s3b-a` (his voice note) and `s3b-b` (her "Kahin..."); `floor-a` (the courier; her try "S... Sau...");
  `end-a` (her three lines to the sweater, one take); `end-b` (only her small wordless laugh in the zoom out).
- COURIER is a new cast voice: Vikas (library), added to `brand/voice/cast.json` with the why (picked by measure from 5
  free previews, `courier-cast/`); in the mix he is 1.5 semitones lower, behind the door.

## Music (public domain and CC0: no credit required; may be named)
| File (`music/src/`) | Source | Licence | Used for |
|---|---|---|---|
| bansuri-bhairav-alap-E-full.mp3 | "Bansuri sample E bass" (raga Bhairav alap) by Prithoo, https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg (reel six's file, from the HF media dataset at commit 72628cc) | Public domain | M1 file 0 to 49.5 (tempo x0.954, its breath at 26.5 widened), M2 file 0 to 14.4, M3 file 50.25 on (the widest phrase), M4 file 89.4 on (the last note) |
| fs-148850_1558892.mp3 | https://freesound.org/s/148850/ iluppai ("Tanpura in E") (reel six's file) | CC0 | the soft tanpura under the naap and the zoom out, 38 cents up to concert E |

## New sounds (Freesound CC0, high-quality mp3 previews, generic User-Agent, 2026-11-22)
| File (`sfx/src/`) | Source | Author ("title") | Used for | AST |
|---|---|---|---|---|
| fs-413289_8096222.mp3 | https://freesound.org/s/413289/ | Timmeh515 ("Wall Hit 3") | her forehead on the plaster: one dull short knock, top off, tail cut at 0.3 s | Knock 0.25, Door 0.20 |
| fs-457741_4574070.mp3 | https://freesound.org/s/457741/ | Osiruswaltz ("Wall Bump 1") | only its low body (under 180 Hz) under the knock, so it is felt | Thump, thud |
| fs-434841_1738686.mp3 | https://freesound.org/s/434841/ | giddster ("Kitchen Wall Clock Ticking 2") | the clock from Scene 3a to the days, where it stops after its last tick (unlooped, 2 s on) | Tick-tock 0.58, Tick 0.57 |
| fs-378627_7020146.mp3 | https://freesound.org/s/378627/ | 13FPanska_Piskac_Jan ("comb.wav") | the comb through her hair in Scene 3b | Rub / Shuffle (short foley reads loosely; chosen by its title) |
| bell-709948-E.wav | the Hook's bell, Freesound 709948 (Squidems, "Doorbell", CC0) | ours | every bell: retuned -2.515 semitones with rubberband (timing kept), ding G#5 +15 c, dong E5 -15 c: the bansuri's Ga and Sa (the original B and F# clashed with the raga's F) | |

Rejected: 344402 and 413290 (read as a door slam), 733929 clock (speech in it), 406807 hair brush (reads as a zipper).

Synthesized here: her message chime in Scene 3b (G#5 then E6, marimba-like), the Scene 2 ringtone reused in the call
(A5 C6 E6 C6), the call-drop pips, the phone line hiss, the phone and phone-speaker bands.

Edits (all ours): trims, filters, fades, panning, slow random gain drift on beds, the hall reverb (RT60 0.7 s) on voices and
foley, far and lane reverbs, the stunned muffle (Hook, the floor) and the light muffle (SLOW 2, the call), the 2.5 dB
1 to 4 kHz dip in the music under voices, a bus limiter at -2.5 dBFS, -14 LUFS integrated.
