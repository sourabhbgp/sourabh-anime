# Voices

Every character speaks in their own fixed voice; the cast is `cast.json` (ElevenLabs, Eleven v3,
Text to Dialogue, stability 0.0 "creative" for expression). ElevenLabs is used for voices ONLY.
Same voice for the same character in every reel.

| Role | Voice | Pitch | Why |
|---|---|---|---|
| Narrator | Yatin, Rich, Deep and Suspenseful (library) | ~97 Hz | Sourabh wanted a very deep storyteller; he also says every closing ask |
| Papa (~55) | "Papa - Sourabh brand", our own Voice Design voice (in My Voices) | ~139 Hz | Sourabh picked it: sounds older and expressive; library voices sounded young or flat |
| Mummy (~50) | Kahani, Deep, Calm and Serious (library) | ~215 Hz | mother's voice; mildly irritated, never shrill |
| Beta (~30) | Chinku, Hopeful, Calm and Steady (library) | ~170 Hz | reel one's voice; **locked** for the son |
| Other mom (~35), key `OTHERMOM` | Pari M, Relatable Hindi Friend (library) | ~279 Hz | reel five's mother at the second mirror: on the same test line she sits 3.4 semitones above Mummy (~229 Hz), so her echo of Mummy's line reads as another, younger woman; casual everyday delivery. Five warmer candidates sat within 1.5 st of Mummy |
| Little boy (~7), key `BOY` | Mini, Lively Cute Little female (library) | ~257 Hz speaking, ~400 whining | v6.3: the first pick (Amit) measured as an adult voice (formants below an adult woman's). Mini's formants on the same line are ~15% above an adult woman's (a child's small vocal tract); at 7, boys and girls sound nearly the same. Voice Design refused a child prompt (safety block). Fallback: an adult female line shifted up with rubberband (pitch and formants), recipe in `cast.json` |
| Mama (~50), key `MAMA` | "Mama - Sourabh brand", our own Voice Design voice (reel six) | ~204 Hz preview (raised voice); ~247 vs Papa ~203 on the same shouted line | Nani's son, heard only on the phone; formants and pitch clearly apart from Papa's |
| Phone operator, key `OPERATOR` | Gaia, Customer Service Agent (library) | ~229 Hz | reel seven's recorded "switched off" message: neutral Indian English female, the flattest of three on the same line; own take at stability 0.5, language en, phone band in the mix |

Speaker keys have no underscores: `eleven_dialogue.py` and `split_take.py` read `[A-Z]+` only.

Pitch targets and sources: `docs/research/character-voices.md` (narrator < Papa < Beta < Mummy so
the family is easy to tell apart). Library voices work by id without a My Voices slot; a designed
voice takes a slot. Future: Sourabh's own cloned voice may replace Beta's (his call).

## Papa's voice recipe (to recreate it if the My Voices slot is ever lost)

ElevenLabs Voice Design, `POST /v1/text-to-voice/design`, model `eleven_ttv_v3`, guidance_scale 5,
preview 2 of 3 saved as "Papa - Sourabh brand" (voice id in `cast.json`). Description:

> A 55 year old Indian father from a small town in North India, speaking Hindi. Middle-class,
> short-tempered and very expressive: he gets irritated and loud fast, then sighs with relief.
> Slightly husky, mature, lived-in voice with a lower pitch, natural Hindi accent, warm underneath
> the anger. Clear audio, no background noise.

Preview text (romanized Hindi): "Uff, bahar toh bhatti jal rahi hai! Pura din office mein pisa hoon,
aur ghar aake bhi garmi? AC chalao, abhi ke abhi! Aur sunlo, mujhse behes mat karna, main thak gaya
hoon. Aah, ab thodi thandak aayi, sukoon mila. Achha, chalo, chai bana do." A redesign gives a
different voice each time: pick by ear against the reel-two take.

How to make a take, fix a line, pace and check it: the `reel` skill, step 4.

## Nani's voice recipe (reel six, 2026-10-21)

Voice Design, `POST /v1/text-to-voice/design`, model `eleven_ttv_v3`, guidance_scale 5, preview text = her real lines,
round 2 preview a1 saved as "Nani v2 - Sourabh brand" (id in `cast.json`). Description:

> A 78 year old grandmother from a village in Uttar Pradesh, India, speaking Hindi. Warm, soft, slow and loving, an
> aged voice with a gentle natural tremor and a little breath, slightly lower pitch. Recorded close to the microphone in
> a professional studio: completely dry, no reverb, no echo, no room sound, no background noise.

Lesson: the round 1 description had no "dry, close mic" words and Sourabh heard echo ("coming from a closed space"):
the room is baked into a designed voice, so ask for a dry studio voice in every design description.

## Mama's voice recipe (reel six, 2026-10-22)

Nani's son, about 50, a busy city man, heard only through a phone. Voice Design, `POST /v1/text-to-voice/design`, model
`eleven_ttv_v3`, guidance_scale 5, two descriptions x 3 previews (no visible credit charge for design calls); description b preview 1
saved (id in `cast.json`; the API key cannot rename voices, so it shows as "Mama test b1" until renamed in the web app
to "Mama - Sourabh brand"). Script and previews: `projects/everyday-ai-diwali-safai-hi/media/voice/mama-cast/`.
Description:

> A busy 50 year old North Indian man speaking Hindi, a son talking to his old mother. Energetic, fast and a little
> breathless from rushing, raising his voice to be heard, affectionate underneath. Clear, slightly nasal, mid-range male
> voice, not deep, natural Hindi accent. Recorded close to the microphone in a professional studio: completely dry, no
> reverb, no echo, no room sound, no background noise.

Preview text (his real line plus filler, the API wants 100+ characters): "Amma, hum sasural ja rahe hain... train
chhootne wali hai! Aapke paas jaldi aata hoon. Haan Amma, sun rahi ho? Bas, train aa gayi, chalo rakhta hoon!"
No platform or crowd words in the description: they would bake the noise into the voice (Nani round 1 lesson).
Pick by measure against PAPA on the SAME line in one take (`mama-cast/test/`): shouting lifts every voice to 200+ Hz, so
compare like with like; the other description's best preview had formants a twin of Papa's.
