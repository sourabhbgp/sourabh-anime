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
