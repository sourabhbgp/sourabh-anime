# Reel 8, music F1 F2 F3 (Scenes 4 and 5, film 49.90 to 112.90)

**Measured only. Nobody has heard these.** Picture = `render/s1-s5-E5.mp4` (video stream copied). Audio = `audio-s4-s5/mix-film-F1-final.wav` (F2, F3), AAC 256k.
Only the music changed. Voices, SFX, room and club are the same as E5 (cues v7). Scenes 1 and 2 are bit exact against the final C17 mix (`S1S2_bit_exact: true`, max diff -240 dB, in all three).

**How it is built** (`audio-s4-s5/build_cues_s4s5_f.py` → `cues-S4S5v8/v9/v10.json`, new `score_f` branch in `mix_s4s5.py`, then `final_film.py S4S5v8 F1` and so on).
In This Moment carries on from C17 sample for sample at 49.90 (music null -109 dB, join step 0.0033 against a normal 0.0067), then a 3 s equal-power crossfade 51.0 to 54.0 into the new track.
Every track is set to one loudness, then ridden 75 % of the way toward one drawn level curve (3 s window, gain held 0.6 s and smoothed 1.2 s, so no pumping). Up to 12 dB of lift. Fade 109.9 to 112.9, -30 dB at the last frame.
v6 and v7 are unchanged: the v7 cues rerun through the edited script give a mix identical to `mix-S4S5v7.wav` (difference -240 dB).

## Tracks and file positions

| Ver | Track | Licence | Film → file |
|---|---|---|---|
| F1 | "Echoes", Scott Buckley (solo cello, strings) `music/tracks/main-echoes.m4a` | CC BY 4.0 | 51.0 = 3:06.0 (a phrase starts at 3:08, film 52), runs to 3:55 at film 100. 3 s crossfade 100.0 to 103.0 (under the club) into the track's own ending at 5:37, dying away to 5:49.9 at 112.9 |
| F2 | "Wounded", Kevin MacLeod (piano, soft strings) `music/tracks/main-wounded.m4a` | CC BY 4.0 | 51.0 = 0:54 (phrase starts at 0:55), runs to 1:43 at film 100. 3 s crossfade 100.0 to 103.0 into its ending at 3:01, to 3:13.9 at 112.9 |
| F3 | "The Death of Aase" (Grieg, Peer Gynt), Musopen Symphony Orchestra `music/v3/tracks/wc-grieg-aases-death-musopen.ogg` | CC0 | One block, no second crossfade: 51.0 = 1:11, to 2:12.9 at 112.9. The swell sits on the smile (1:54 to 1:59). Its last loud chords fall from film 110. Its own short rests between phrases land at about 59, 70 and 92 |

## Drawn level (dB against A = speech reference, -13.4 LUFS before the final +3.6) and measured music level, same windows

E5 had the music at A-25 to A-37 in these windows.

| Window | Film | Drawn | F1 | F2 | F3 |
|---|---|---|---|---|---|
| Glass empty | 52.0 to 58.5 | -12 to -11 | -12.3 | -13.2 | -14.0 |
| Dead button | 59.8 to 63.1 | -14 | -16.5 | -15.2 | -15.6 |
| Plug, gap | 65.0 to 68.0 | -11 | -10.6 | -12.6 | -13.4 |
| "Be.. be.." | 73.6 to 75.5 | -12.5 | -15.5 | -13.3 | -12.8 |
| Nobody comes | 76.0 to 79.0 | -11 | -10.3 | -11.6 | -11.9 |
| Swallow | 79.8 to 81.3 | -13 | -12.9 | -12.7 | -13.7 |
| Cry | 83.9 to 87.0 | -13 | -12.8 | -12.5 | -13.5 |
| "Be...ta." | 87.7 to 92.1 | -16 (F3 -17.5) | -18.2 | -15.8 | -17.7 |
| Stop | 92.1 to 94.0 | rising to -8 | -12.9 | -12.6 | -10.9 |
| Smile | 94.0 to 95.7 | -7 | -9.7 | **-7.5** | **-6.3** |
| Dim room | 96.0 to 99.0 | -7 | **-8.6** | -8.9 | -9.8 |
| Club (his phone) | 99.6 to 103.2 | -21 | -21.2 | -20.4 | -21.3 |
| Door hold | 103.9 to 105.8 | -12 | -12.0 | -12.2 | -13.0 |
| After the fall | 107.0 to 110.0 | -10 | -12.0 | -12.6 | -10.6 |
| End (fading) | 110.0 to 111.5 | -9, fading | -15.9 | -17.6 | -11.8 |

Speech peaks sit at about A-1 to A-3, so in the gaps the music is about 7 to 12 dB under speech, and 5 to 8 dB under on the smile and dim room.
Under the fall the music is A-14, the thud still reads: phone thud -22.9 / -23.8 / -23.3 LUFS against the hard click -29.6 / -27.9 / -28.2.
Club over everything else on the phone: 3.6 / 5.1 / 5.7 dB (E5: 10.6, no music then). The club still leads, but less than in E5.

## Voice over music

| | F1 | F2 | F3 |
|---|---|---|---|
| Call, LUFS / speech band 300 Hz to 4 kHz median RMS | 12.5 / 13.0 | 10.3 / 12.2 | 9.8 / 9.5 |
| Cry, LUFS / band RMS / phone (voice over all) | 10.5 / 10.0 / 14.0 | 10.2 / 11.9 / 19.2 | 11.1 / 8.7 / 14.7 |
| Word, LUFS / band RMS / phone (voice over all) | 11.8 / 8.4 / 9.3 | 9.4 / 9.2 / 12.0 | 11.2 / 7.9 / 9.0 |

Full-range RMS (0.4 s windows, voice active) reads 3 to 4 dB lower than these (cry 5.7 to 6.7, word 7.1 to 9.9), because the cello and piano basses add energy below 300 Hz where no word lives.

## Loudness (final MP4, after AAC)

| | F1 | F2 | F3 | E5 |
|---|---|---|---|---|
| Whole, LUFS | -17.7 | -17.7 | -17.6 | -16.6 |
| Scene 4 (49.9 to 99.0) | -19.4 | -19.4 | -19.4 | -18.9 |
| Scene 5 (99.0 to 112.9) | -23.2 | -23.6 | -22.4 | -27.5 |
| True peak, dBTP | -2.4 | -2.4 | -2.3 | |
| Max short-term (wav) | -11.6 | -11.6 | -11.6 | -11.6 |

Whole and Scene 4 read slightly lower than E5 even though the music is louder: the louder bed brings quiet stretches over the gate, so they now count in the average (LRA 21 → 12). Speech is at exactly the E5 level.

## Caption credit

- F1: Music: "In This Moment" and "Echoes" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au
- F2: Music: "In This Moment" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au / "Wounded" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0)
- F3: Music: "In This Moment" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au / Grieg, "The Death of Aase", Musopen Symphony Orchestra (CC0, credit optional)

## For his ear (all of the above is measures)

Whether each track's line comes through on the phone. Whether the club still reads as party sound. The 3 s crossfade out of In This Moment at 51 to 54 (a key change across it). F3's own rests between phrases at 59, 70 and 92. F1 and F2 use 112 kbps AAC copies; get the full MP3 from the composer's site if one is picked.
Left over: a v7 re-run check (`audio-s4-s5/*S4S5v7chk*`, `stems-S4S5v7chk/`, 157 MB) could not be deleted here (the harness blocked rm). Safe to remove.
