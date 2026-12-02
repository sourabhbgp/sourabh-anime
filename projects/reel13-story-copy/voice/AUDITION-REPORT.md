# Voice audition report: reel 13 Scene 1 (SON, BULLY)

Page: `projects/reel13-story-copy/voice/audition.html` (takes in `voice/audition/son/`, `voice/audition/bully/`).

## Credits
- Before: 30,189 left (0 of 30,189 used this cycle). After: 29,525 left. Used: 664 (2.2%).
- 35 one-line requests: 12 candidate voices on their lines (Adik on both roles), plus MUMMY, BETA, BOY and CHHOTA as references on the same lines.

## Method
Eleven v4, Text to Dialogue, stability 0.0, one request per line (`scripts/eleven_dialogue.py` with a one-voice cast
file). The library was searched (Hindi + kid, child, boy, teen, cartoon, plus all young Hindi male voices) and the
library previews of 18 voices were measured for free first. Then each take got a pitch (median F0, p10 to p90 spread),
F1 to F3 (LPC) and Whisper. Whisper heard every line in every take.
Reference video kids: son 213 to 234 Hz (flat), bully 216 to 262 Hz.

## Shortlist
| Role | Voice | Pitch on these lines | Note |
|---|---|---|---|
| SON | **Adik M** (`Y921BUrS17GL37pctIb8`) **PICK** | 235 plain, 360 hurt | matches the reference son on the plain line; formants above an adult woman's but below BOY/CHHOTA: an older child |
| SON | Bhola (`d7G4zsIoYxHBAwkKbqs5`) | 281 to 301 | soft, innocent; formants as high as BOY/CHHOTA, may read 8 |
| SON | Riya (`4RloeZf2FRvGiu4uoKOf`) | 267 to 372 | adult-made kid voice, highest, may read young or girlish |
| BULLY | **Bittu** (`4iqKdEXMW8NRF8USiS3Q`) **PICK** | 239 to 256 | heavy, gruff big kid, on the reference bully's pitch, lower formants than Adik on the same lines |
| BULLY | Gappu ka Bhai (`tBPQ3sUKpdLEVpyeCHyk`) | 154 to 173 | the lazy, unbothered delivery exactly, but the pitch of a broken voice: may read 15 to 16 |
| BULLY | Chintu (`aPE0uHZbwrQVPMm3ihPH`) | 170 to 211 | on BETA's pitch (186 Hz on the same lines), risks sounding like the adult lead |

Out: Aryaveer, Gappu, Golubhai (adult male pitch), Pintu (adult formants), Vardan (near BETA), Mithi (a girl).

## Picks and why
- **SON = Adik M:** the only candidate whose plain-line pitch lands on a 10 to 12 boy (235 Hz) with a child's
  vocal tract that is still bigger than the 4 to 7 year old voices, so he should not read as 7 (Sourabh's worry).
  Weak point: a comedy voice; his hurt line jumped to 360 Hz, so the real take needs a flat, quiet read (try mood
  `plain` on both lines).
- **BULLY = Bittu:** a heavy, gruff kid on the reference bully's pitch; a bigger body than Adik by formants, 4.6 st
  above BETA. Weak point: he sits near Adik's pitch, so the pair differs by weight and delivery, not by pitch.
  If Sourabh hears them as too alike, the fallback is SON = Bhola (2 to 3 st higher, softer) with BULLY = Bittu.
- Nothing was judged by ear (I cannot listen); the laugh after the bully's second line is in every take but its
  quality is unchecked. cast.json not touched: Sourabh picks by ear.

## Class laughter and murmur (not ElevenLabs)
freesound.org (CC0 / CC BY: "classroom laughter", "kids laughing group", "school children chatter"), Pixabay sound
effects, or the local laugh builder from reel seven (`projects/everyday-ai-nani-ghost-hi/hook-test/make_laughs.py`).

## Possible next check
An open age/gender speech model (audeering wav2vec2 age-gender on Hugging Face, about 1 GB download) could rate each
voice's apparent age objectively. Not downloaded: a big download is Sourabh's call.
