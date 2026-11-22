# Darwaza Scene 2: sound credits

Voices: ElevenLabs Text to Dialogue (eleven_v4, stability 0.0), our subscription. MUMMY = Kahani, BETA = Chinku
(`brand/voice/cast.json`). Three full takes of the scene (`takes/take-a/b/c`), best per line by measurement
(`tools/lines.py`, `tools/voicequal.py`); "two minutes" spelt in Devanagari in the take text so the voice says the English
words (Scene 1's lesson). Her soft laugh under "salary" is a spare laugh from Scene 1's unused take C. No ElevenLabs
sound effects or music.

## Music (CC BY 4.0: credit required, caption last line)

"Midvinter" by Scott Buckley (Scene 1's candidate A, file `../S1/music/src/Midvinter.mp3`), CC BY 4.0,
https://www.scottbuckley.com.au/library/midvinter/ . Credit line:
`Music: "Midvinter" by Scott Buckley, released under CC BY 4.0. www.scottbuckley.com.au`
Built as its own stem (`stems/music.wav`): if Scene 1's candidate B is picked, only this stem is rebuilt.
Our edits: rung one continues from Scene 1's place in the track with its low notes filtered out; the hug's hold, rung two,
her lie and the last high note are the track's own ending (250.9 s, 245.6 s, 255.2 s, 259.4 s on), placed and faded;
levelled, ducked under the voices with a 2.5 dB dip at 1 to 4 kHz, stopped dead when the call drops.

## Sounds (all CC0, Freesound, high-quality mp3 previews, generic User-Agent, 2026-11-22)

No credit is legally required; listed for the record.

| File (`sfx/src/`) | Source | Author ("title") | Used for (`mix_s2.py`) |
|---|---|---|---|
| fs-752071_71257.mp3 | https://freesound.org/s/752071/ | qubodup ("Dubai Birds Common Myna and House Sparrow") | midday birds through the window, rung one only |
| fs-509181_4290180.mp3 | https://freesound.org/s/509181/ | guidofm ("Street Ambience India") | the far lane wash (its traffic stretches, far filtered) |
| fs-450702_612689.mp3 | https://freesound.org/s/450702/ | kyles ("scooters pass by slow and medium speed") | one scooter far off through the open door (S2-04); rung two's far lane wash |
| fs-275584_3191786.mp3 | https://freesound.org/s/275584/ | hinzebeat ("plate slide over table") | his plate drawn back to her side, the small clink |
| fs-425775_7179420.mp3 | https://freesound.org/s/425775/ | thatkellytrna ("Cardboard Box Handling") | the box handed over, the box creaking in her hug, the box lifted off the mat |
| fs-215475_9083.mp3 | https://freesound.org/s/215475/ | TheWAVLab ("CardboardBoxes_01") | the box set on the stack: a dull soft knock |
| fs-369839_1480854.mp3 | https://freesound.org/s/369839/ | SpliceSound ("Cell phone vibrate, on table hard surface") | her phone buzzing on the wood with the ring |
| fs-151213_140737.mp3 | https://freesound.org/s/151213/ | OwlStorm ("Cough Female") | her small dry cough (one, short) |
| fs-552615_9961300.mp3 | https://freesound.org/s/552615/ | Joao_Janz ("Small_Hard_Lay_Down_Wood_Table_01") | the thermometer laid face down (tiny) |
| fs-684760_13091475.mp3 | https://freesound.org/s/684760/ | Robhog ("Cheap Keyboard Typing") | the office behind him, through the phone, only under his rung-two lines |
| fs-737196_5287430.mp3 | https://freesound.org/s/737196/ | Sadiquecat ("Rural Distant Dog barks") | one far dog in the empty lane (S2-09) |
| ../H/sfx/src/fs-709948_3199363.mp3 | https://freesound.org/s/709948/ | Squidems ("Doorbell") | BELL 3 and BELL 4: the Hook's bell (one bell for the whole reel) |
| ../H/sfx/src/fs-232932_4211564.mp3 | https://freesound.org/s/232932/ | bmusic92 ("Sliding Wooden Chair") | her chair sliding back as she half rises (the Hook's chair, softer) |
| ../H/sfx/src/fs-635732_612689.mp3 | https://freesound.org/s/635732/ | kyles (room tone, quiet apartment) | the hall's room tone (a stretch Scene 1 did not use) |
| ../H/sfx/src/fs-803447_15375955.mp3 | https://freesound.org/s/803447/ | Valerie-Vivegnis ("Ceiling fan in silent room") | the fan in rung one; off in rung two (she is ill, in a shawl) |
| ../S1/sfx/src/fs-237403_1502374.mp3 | https://freesound.org/s/237403/ | squareal ("House Door Open Close Interior") | the same front door opening, twice (the swing; then from the latch, 3 % slower) |
| ../S1/sfx/src/fs-612272_13578264.mp3 | https://freesound.org/s/612272/ | thesfxcompany ("Distant Traffic Ambience ... Mumbai") | rung one's far lane wash (the end Scene 1 did not use) |
| ../S1/sfx/src/fs-536520_8268006.mp3 | https://freesound.org/s/536520/ | Jibanshil ("Pressure cooker whistle") | a neighbour's cooker, far, its FIRST whistle (Scene 1 used a later one) |
| ../S1/sfx/src/fs-249567_2474372.mp3 | https://freesound.org/s/249567/ | Calcuttan ("Crows of Calcutta") | a far crow as midday opens; another caw in the dead-line hold |

Synthesized here (no source file): her phone's ringtone (an original four-note marimba-like ring), the two call-drop pips,
the phone line's faint hiss, and the phone band itself on his voice.

Each new file was checked with the AST classifier (`tools/ast_check.py`, whole file and windows): birds "Chirp, tweet /
Squawk", street "Caw / Vehicle", scooters "Vehicle / Motorcycle", dog "Bow-wow / Dog", typing "Computer keyboard 0.90",
cough "Throat clearing 0.64 / Cough", the thermometer tap "Knock 0.85", box knock "Knock 0.62", plate "Chink, clink /
Dishes"; the buzz reads "Buzzer" and the box handling "Scrape" (short foley reads loosely: also chosen from the uploaders'
descriptions and onsets, `tools/onsets.py`). The cooker's first whistle reads "Hiss / Steam". The door's later events
(3.9 s on) read "Door / Slam": they are its closing, so the opening is used twice instead.
Rejected: 195651 (Kolkata lane: speech and music all through), 820267 (dogs: reads "Sonar"), 79037 (plate: noisy floor),
491094 and 537738 and 87412 and 844254 (not needed). No vendor's call was found clean and free; left out.

Edits (all ours): trims, filters, fades, panning, slow random gain drift on the beds, beds dipped 3 dB under speech,
the Hook's synthesized hall reverb (RT60 0.7 s) on her voice and the foley, far and lane reverbs outside, the phone band
(320 Hz to 3.4 kHz, a small 1.5 to 2.5 kHz lift, soft clip) on his voice, smaller and roomier before she lifts the phone.

Unused downloads were deleted.
