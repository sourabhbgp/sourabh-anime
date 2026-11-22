# Darwaza Scene 1: sound credits

Voices: ElevenLabs Text to Dialogue (eleven_v4, stability 0.0), our subscription. MUMMY = Kahani, BETA = Chinku
(`brand/voice/cast.json`). No ElevenLabs sound effects or music.

## Music (CC BY 4.0: credit required, caption last line)

| Candidate | File (`music/src/`) | Track | Licence | Page |
|---|---|---|---|---|
| A (default) | Midvinter.mp3 | "Midvinter" by Scott Buckley: a slow, simple lullaby for piano with soft strings | CC BY 4.0 | https://www.scottbuckley.com.au/library/midvinter/ |
| B | sb_thelongwayhome.mp3 | "The Long Way Home" by Scott Buckley: soft, simple nostalgic piano | CC BY 4.0 | https://www.scottbuckley.com.au/library/the-long-way-home/ |

Neither track is in any earlier posted reel (both were only candidates on Thoda Waqt's music list). Downloaded from the
artist's site with a generic User-Agent (2026-11-22). Credit line, whichever is picked:
`Music: "Midvinter" by Scott Buckley, released under CC BY 4.0. www.scottbuckley.com.au` (or "The Long Way Home").
Our edits: trimmed, levelled, ducked under the voices with a 2.5 dB dip at 1 to 4 kHz, darkened after the door shuts.

## Sounds (all CC0, Freesound, high-quality mp3 previews, generic User-Agent, 2026-11-22)

No credit is legally required; listed for the record.

| File (`sfx/src/`) | Source | Author ("title") | Used for (`mix_s1.py`) |
|---|---|---|---|
| fs-690626_15050538.mp3 | https://freesound.org/s/690626/ | Audiobaaz911 ("North India Countryside Birds chirping") | morning birds: through the window, then the open door, then the lane (two stretches, 12 s and 24 s on) |
| fs-612272_13578264.mp3 | https://freesound.org/s/612272/ | thesfxcompany ("Distant Traffic Ambience, Kids, Birds, 7 am, Morning, Mumbai") | the lane waking, only as a far filtered wash (its voices never intelligible) |
| fs-536520_8268006.mp3 | https://freesound.org/s/536520/ | Jibanshil ("Pressure cooker whistle") | the far pressure cooker in a neighbour's flat, one long soft whistle as the morning opens (23.3 s on, filtered, far reverb) |
| fs-460466_923357.mp3 | https://freesound.org/s/460466/ | ramblinglibrarian ("Koel-01") | one far koel through the open door (S1-05) |
| fs-249567_2474372.mp3 | https://freesound.org/s/249567/ | Calcuttan ("Crows of Calcutta") | one far crow after the taxi has gone |
| fs-513428_3953729.mp3 | https://freesound.org/s/513428/ | annstory4520 ("Pat cloth") | her two pats on his shoulders (the naap) |
| fs-481075_6652872.mp3 | https://freesound.org/s/481075/ | khenshom ("Cotton clothes rustling") | the sweater folded into the suitcase, lifted back out, his bend to her feet |
| fs-590171_8198141.mp3 | https://freesound.org/s/590171/ | Greg_Surr ("Creaking in Room 8") | the wooden chair as the sweater lands on it |
| fs-254678_1835926.mp3 | https://freesound.org/s/254678/ | hsaunier10 ("Car Horn Beeps") | the taxi horn: two short toots, through the window (once) |
| fs-838763_13183432.mp3 | https://freesound.org/s/838763/ | JW_Audio ("Zip, Medium Suitcase") | he zips the suitcase shut |
| fs-237403_1502374.mp3 | https://freesound.org/s/237403/ | squareal ("House Door Open Close Interior") | the front door opening (latch and swing) |
| fs-237405_1502374.mp3 | https://freesound.org/s/237405/ | squareal ("House Door Closing Interior") | THE DOOR: she shuts it (the reel's first door sound; a 15 % saturated copy for phones) |
| fs-646777_11830391.mp3 | https://freesound.org/s/646777/ | pbimal ("churaa-01", bangles) | bangles at his collar |
| fs-175435_3263046.mp3 | https://freesound.org/s/175435/ | breglad15 ("Bangles") | bangles as her hand lands on his head |
| fs-577503_97550.mp3 | https://freesound.org/s/577503/ | TRP ("car idle") | the taxi idling in the lane |
| fs-468517_5547533.mp3 | https://freesound.org/s/468517/ | franciscopcoutinho ("Rolling around a suitcase on the street") | suitcase wheels on the paving (S1-07) |
| fs-778421_8927049.mp3 | https://freesound.org/s/778421/ | BlondPanda ("Car_Door_Closing_Dull_04") | the taxi door |
| fs-175836_2507638.mp3 | https://freesound.org/s/175836/ | amthomas101 ("Car starting up and pulling away") | the taxi pulling away to the right (the pull-off only, 8.2 s on) |
| ../H/sfx/src/fs-635732_612689.mp3 | https://freesound.org/s/635732/ | kyles (room tone, quiet apartment) | the hall's room tone (the Hook's own file, same hall) |
| ../H/sfx/src/fs-803447_15375955.mp3 | https://freesound.org/s/803447/ | Valerie-Vivegnis ("Ceiling fan in silent room") | the ceiling fan, softer than the Hook's night (two stretches, never repeated in earshot) |

Each new file was checked with the AST classifier (`tools/ast_check.py`, whole file and windows): crow "Crow 0.97", horn
"Vehicle horn 0.76", birds "Bird 0.76", idle "Vehicle / Idling", door "Door 0.54 / 0.46", zip "Zipper (clothing)",
creak "Creak 0.56", pull away "Engine starting / Car". Short foley reads loosely on AST (pats "Knock / Tap", bangles
"Chink, clink / Coin", cloth "Rustle"), so it was also chosen from the uploaders' descriptions and onset analysis
(`tools/onsets.py`). The cooker file has voices in the room: only a 4 s whistle stretch is used, high-passed and far.
Rejected: 508976 (Jaipur birds: speech and an owl), 272176 (roosters and speech), 401552 (idle too short), 453959
(door with speech), 119829 (pull-away too thin), 556763 and 481081 (read as other things), the scooter 828204 (left out:
the doorway beat already carries birds, the idle and her line).

Edits (all ours): trims, filters, fades, panning, slow random gain drift on the beds, beds dipped 3 to 4.5 dB under
speech, the Hook's synthesized hall reverb (RT60 0.7 s) on voices and foley inside, a short bright lane reverb (RT60
0.35 s) outside, the Hook's far muffle on her first word, opening up on the dissolve.

Unused downloads were deleted.
