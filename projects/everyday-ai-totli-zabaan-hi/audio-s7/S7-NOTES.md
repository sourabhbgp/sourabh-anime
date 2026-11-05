# Scenes 7 and 8 audio: notes

**Deliverable:** `audio-s7/scene78-mix.wav`, 39.5 s, 48 kHz 24-bit stereo. Film 136.90 to 176.40. Frame seconds and line times are in `scene78-timing.json`. To listen: `render/s7-audio/listen.html`.
**Pick:** his line is take **B3** ("holding back tears, softly, voice trembling"). Mummy is cut **M2**, from Scene 4 take M2: a breath in, a breathy first "bai", a breath, then a voiced "bai".
**Rebuild:** run `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s7/build_s78.py B3 2.2 0 M2` from the repo root. The alternates are built the same way with B1/B2/B4 M2 and B3 E3, and are written to `render/s7-audio/clips/`.

## Measured on the final file
- **Loudness:** -15.1 LUFS integrated, true peak -3.0 dBTP (still -3.0 after AAC 256k), LRA 8.1. All four alternates land at -15.0 ±0.1 LUFS with true peak at -2.8 or lower.
- **Whisper (large-v3-turbo, hi) on the mix:** "bAI bAI" at 22.96 to 25.20, then "baiThA hU.N mamI, kahIM nahIM jA rahA" at 29.26 to 32.02. The phone-speaker and mono checks give the same words.
- **No gap inside "Kahin nahi ja raha"** (31.15 to 31.97 s, voice stem, 20 ms RMS): lowest point -20.7 dB below the line peak, 0 ms below -30 dB.
- **Pause between sentences:** there is a 0.70 s pause between "Mummy." and "Kahin". It is the full stop already in the take, not a cut.
- **Mix levels:** voices sit about 18 LU above the music under them (beta -13.7 LUFS against music -31.9; Mummy -14.2 against -31.2). Through Scene 8 the music never drops below -40.6 dBFS (100 ms RMS), so it is never silent. It peaks on the hands and pull out (short-term max -11.6 LUFS). Correlation between left and right is 0.40.
- **Music:** Wounded only, in three pieces joined by slow crossfades, with no loop. It avoids the sections used in Scene 6 (25.6 to 34.4) and in Scenes 4 and 5. Section times are in the header of `build_s78.py`.
- **Foley:** plug click only, plus cloth on the bed. No dog, no bell, no switch, no footsteps.

## ElevenLabs credits
4 BETA requests (B1 to B4), **312 characters** (76 + 73 + 88 + 75), so about 312 credits against the 400 limit. Mummy cost 0, because she reuses existing Scene 4 material. No new takes were made when the job was finished.

## Only an ear can judge
- Whether B3 sounds ashamed and breaking rather than just soft, and whether B1/B2/B4 sound better.
- Whether M2's breathy "Bai.. bai.." pleads, or sounds too faint against E3.
- Whether the 0.70 s pause after "Mummy." feels natural.
- Whether the music under her and under him is low enough to stay out of the way and still felt, and whether the rise on the hands moves without becoming a cliché.
- Whether the crossfades are inaudible.
- Her breath after his line.

# Narrator ending (scene78n), 2026-11-06

**Deliverable:** `audio-s7/scene78n-mix.wav`, **52.8 s**, 48 kHz 24-bit stereo, film 136.90 to 189.70. It is bit-identical to `scene78-mix.wav` up to t 38.50, the start of the wide's fade (checked with `array_equal`; the new render differs from the approved one by at most -113 dBFS before the cut and by -126 dBFS at the join). Timing: `audio-s7/scene78n-timing.json`. To listen: `audio-s7/narrator-listen.html` (from the hands to the end, the pick and two alternates, and the raw takes).
**Rebuild:** run `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s7/build_s78n.py N2 -13.6` from the repo root. N1 and N3 build the same way to `render/s7-audio/n-clips/`.

## Narrator take
- **Line, word for word:** "Jab hum bol nahi paate the, tab bhi Maa samajh leti thi. Sourabh ki ye kahaani apno tak pahunchaiye. Aur follow kijiye." Key NARRATOR, own take, `STABILITY=0.5`, eleven_v4. I wrote it the way the Nani narrator was written: Devanagari, the English word "follow" kept in Latin, mood `sad`, and an inline `[sighs]`. The requests are in `media/voice/s9/req/`.
- **Takes:** N1 has `[sighs]` before the first word, like the Nani take before its sigh was cut. N2 and N3 have `[sighs]` between the first and second sentences. Because the Nani lesson was "no sigh at the start", the sigh goes in the middle.
- **Pick: N2.** Whisper (large-v3-turbo, hi) heard every word correctly in all three takes. N2 is the take with the sigh in the middle (a sigh, then a breath in, 43.85 to 45.47), with no sigh at the start and the tightest phrases.
  - Two near-silent beats inside phrases were shortened: one after "kahaani" (0.08 s cut) and one after "Aur" (0.12 s cut). Both cuts were made in silence more than 55 dB below the line, with a 5 ms crossfade. No words were touched and no pause was added.
  - Measured after the cuts (narrator stem, 20 ms RMS): the longest dip below -30 dB inside a phrase is 120 ms (the rise into the "f" of "follow"), and 100 ms in "Sourabh ki ye kahaani apno tak pahunchaiye". The first two phrases have nothing over 60 ms.
  - The take's own pauses were kept: 0.92 s at the comma after "paate the", and 2.3 s with the sigh between the sentences.
- **Whisper on the final mix and on a phone-speaker version, from 38.5:** "जब हम बोल नहीं पाते थे, तब भी मा समझ लेती थी सौरब की ये कहानी अपनों तक पहुचाईए और फॉलो कीजिए", 38.5 to 50.08.
- **Stopped job:** `media/voice/s9/` did not exist and `audio-s7/` held no narrator files, so there was no "kariye" take to ignore. Only its briefs are left in `board/NARRATOR-*.md`.

## Timing (scene seconds; add 136.90 for film time)
- The wide is fully in at **36.43**, frame 1093 in the approved picture.
- At **38.50** the wide begins to dissolve to S9-window, finishing at 40.00. The camera is outside from 40.00, inside his first sentence (38.88 to 43.40).
- **Narrator: 38.88 to 50.11.** The sigh runs 43.85 to 45.47, and sentences 2 and 3 run 45.70 to 50.11.
- S9-window dissolves to S9-house from 43.65 to 45.15, during the sigh.
- **Fade to black: 51.60 to 52.80**, starting 1.49 s after "kijiye".
- **Not as planned:** the narrator starts **2.45 s** after the wide is fully in, not about 1 s. Up to 38.5 the locked audio still has Wounded at full strength under the wide (-11.8 LUFS momentary at 37.5). Voice 12 dB over that is impossible without changing the locked part. The approved music fade carries on after 38.5 as the duck, and he comes in at 38.88, once the music has fallen to about -27.

## Mix after 38.5
- **Voice:** dry and close: centred, mono, no room reverb, only the light line compression the other lines use and a 55 Hz high-pass. It sits at -13.6 LUFS over the line (-13.1 and -13.5 by sentence). The music under it is -27.9 LUFS, so the voice is **14.2 LU above it** (14.4 and 14.3 by sentence). The music's short-term maximum under him is -27.2. The sigh is -24.4 against music at -28.6.
- **Music:** Wounded carries on with no ending and no repeat.
  - The strings piece (track 140.8 at t 18.0) continues from track 161.3 at t 38.5 into 161.8 to 174.4. That part of the track is not used anywhere in the film.
  - The old ending's last chord (the track 192.4 piece) crossfades back into the strings from 38.5 to 40.0.
  - A gentle ritardando (rubberband R3 time map, rate 1.00 at 38.5 easing to 0.82 at the fade) puts the track's held C, the tonic at track 173.25 to 174.4, inside the fade, where it resolves.
  - A slow level ride holds the music about 14 dB under him, 1.5 dB lower again under his sigh, and up 4 dB in the 1.5 s after "kijiye". It never drops out before the fade: its lowest 100 ms RMS is -46 dBFS.
- **Room:** from 38.5 the fan thins (low-pass to 1.1 kHz, falling) and is gone by the house. The approved far birds end by 40.4. Outside air and far birds come up very low (room at -45.9 LUFS on the window and -45.0 on the house, against -41.5 in the room before). The source is CC0 freesound 690626 (North India countryside birds), the unused chirping parts 19.5 to 29.3 s and 10.6 to 16.0 s, band-limited to 180 Hz to 8 kHz.
  - AST from 38.5 on: no dog or bark (0.00), traffic, car or vehicle at most 0.06 on the room stem (where the fan fades), no laughter.
- **Loudness:** -15.0 LUFS integrated, true peak -2.7 dBTP (still -2.7 after AAC 256k), LRA 7.6. The last 0.1 s peaks at -87 dBFS. The N1 and N3 alternates also measure -15.0 LUFS, -3.0 dBTP.

## Credits
- ElevenLabs: 3 NARRATOR requests (N1 to N3), 121 characters each, **363 characters**, so about 363 credits against the 400 limit. There was no fourth take, because another 121 would go over.
- "Wounded" Kevin MacLeod (incompetech.com), CC BY 4.0. Birds and outside air: freesound 690626, CC0.

## Only an ear can judge
- Whether N2's sigh and breath in (1.6 s) reads as a small sigh or as too much, and whether N1 (sigh first) or N3 (a short single sigh, with 0.3 s pauses after "kahaani" and "Aur") is better.
- Whether the 2.45 s wait before he speaks feels right over the wide and the window.
- Whether the C-major chord at 38.2 handing back to the strings, and the slowing of the music toward the fade, sound natural.
- Whether the outside birds are low enough.

# Short narrator ending (scene78n, replaces the long one), 2026-11-06

The owner said the long ending was too long. `audio-s7/scene78n-mix.wav` and `scene78n-timing.json` have been overwritten.
- **Deliverable:** **47.000 s**, 48 kHz 24-bit stereo, film 136.90 to 183.90.
  - It is bit-identical to `scene78-mix.wav` up to t 38.50 (`array_equal` is true; the render differs by -116 dBFS before the cut and by -128 dBFS at the join).
  - To listen: `audio-s7/narrator-listen.html`, which has the pick, two alternates and the raw takes.
- **Rebuild:** run `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s7/build_s78n_short.py N-short-3 -14.4` from the repo root. This is a new script, copied from `build_s78n.py`, which is unchanged. Running N-short-1 or N-short-2 the same way builds into `render/s7-audio/n-clips/`.

## Narrator take
- **Line, word for word:** "Jab hum bol nahi paate the, Maa tab bhi samajh leti thi. Apno ko bhejiye, aur Sourabh ko follow kijiye."
  - The settings match N2: key NARRATOR, `STABILITY=0.5`, eleven_v4, mood `sad`, written in Devanagari with "follow" in Latin.
  - There is no `[sighs]` tag. The pace word has no effect in `eleven_dialogue.py`, so "quicker" comes from the edit.
  - The request is `media/voice/s9/N-short-req.txt`, and the takes are `media/voice/s9/N-short-1/2/3.mp3`.
  - I dropped the final danda to keep the line at 100 characters.
- **Pick: N-short-3.** Its raw take is the shortest of the three (8.12 s spoken, against 8.62 and 8.70) and the deepest (median f0 107 Hz, against 111 and 108). The edited take is `N-short-3-edit.wav`.
- **Edit:** three silences inside phrases were shortened. All cuts are below -54 dB under the take's peak at both ends and inside, with 5 ms crossfades. No words were touched.
  - Take seconds 2.06 to 2.54 (the comma after "the"), 4.63 to 4.85 (between the sentences) and 6.11 to 6.34 (the comma after "bhejiye").
  - After the cuts the take still ran 7.23 s, so it was sped up **8 %** (rubberband R3 tempo, pitch unchanged).
  - The pauses are now 0.31 s (comma), **0.39 s between the sentences** (silence, no breath) and 0.24 s (comma).
  - The gaps after "ko" and "aur" were left alone, because they are not silent (consonants at about -30 dB).
- **Whisper on the final mix and on a band-limited phone version, from 38.5:** "जब हम बोल नहीं पाते थे, मा तब भी समझ लेती थी. अपनों को भेजिए और सौरब को फॉलो कीजिए." Every word was heard.

## Timing (scene seconds; add 136.90 for film time)
- Wide fully in at 36.43. Wide dissolves to the window **38.5 to 39.5**.
- Window dissolves to the house **41.5 to 42.5**. That is the end of his first sentence, so the dissolve is not in the pause.
- Fade to black **45.8 to 47.0**. Total **47.0**.
- **Narrator 38.90 to 45.60, 6.70 s spoken.** Sentence 1 runs 38.91 to 42.34 and sentence 2 runs 42.73 to 45.60. His last sound is 0.20 s before the fade starts.

## Mix after 38.5
- **Voice:** dry and close, as before. It sits at -14.4 LUFS over the line, and the music under it is -28.3, so the voice is **13.9 LU above it** (14.6 LU in sentence 1, 13.9 LU in sentence 2). The music's short-term maximum under him is -28.1.
- **Music (Wounded):**
  - At 38.5 the strings jump ahead to 12 beats later in the track (161.32 to 166.61). The jump happens beat to beat on the same C/G pedal, with a 0.8 s blend, under the old last chord and the duck. Without the jump, a 7.3 s tail would have needed the music to play twice as fast.
  - The music then slows gently (rate 1.00 to 0.825, the same as the approved long version), so that the held C (track 173.25) arrives at the fade. The fade carries it out to 47.0, so the music does not stop abruptly.
  - Its lowest level is -48 dBFS (100 ms RMS), a short dip that is in the track itself at t 42.0.
- **Room:** the fan thins and is gone by 43.3. The old far birds are out by 40.4. Outside air and birds (freesound 690626, CC0) are full by 40.8 and very low: -44.3 LUFS on the window and -44.8 on the house, against -41.5 in the room before.
- **Loudness:** **-15.0 LUFS** integrated, **true peak -3.0 dBTP** (the same after AAC 256k), LRA 7.8. The alternates measure the same.

## Credits
- ElevenLabs: 3 NARRATOR requests (N-short-1 to N-short-3), 100 characters each including the `[sad]` and `[pause]` tags, **300 characters**, so about 300 credits against the 300 limit.

## Only an ear can judge
- Whether 0.39 s between the sentences is enough, and whether the 8 % speed up and the 0.31 s comma pause sound natural or rushed.
- Whether the fade starting 0.2 s after "kijiye" feels too early. The picture plan sets it.
- Whether the strings jump at 38.5 can be heard under the chord.
