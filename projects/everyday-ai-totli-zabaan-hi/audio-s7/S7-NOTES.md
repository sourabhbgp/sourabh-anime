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
