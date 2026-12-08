# Darwaza r13: voice perspective, line by line (SOUND-R13-BRIEF.md section 1)

Times are r12 seconds (the r13 clock = r12). "Where" is the speaker against the camera (the listener is the camera
unless said). Levels are dB against the line as r12 had it; "room" is the wet send in dB against the dry line at 0 dB.
One synthetic IR per place (`voices_r13.py`): **hall** RT60 0.6 s, top 6.5 kHz, pre-delay 6 ms (her hall and sitting
room); **porch** 0.35 s, 6 kHz, 8 ms (open front door); **lane** 0.9 s, 4.2 kHz, 24 ms (house fronts across the road:
a late slap); **office** 0.5 s, 7 kHz, 7 ms (glass corridor). A move "a > b" glides (raised cosine) over the stated part
of the line. Lines marked "as r12" keep r12's own small room (their scene mixes put a -17 to -24 dB room on every
close line) and are not touched.

Rules used (sound-mix): close 0, across the room -4 to -6, off screen -6 to -9; far = less top, a few dB down, more
room; sad plays close and dry; a key story word is never lost to distance (Whisper decides). Music under a line that
moves away dips by the line's mean drop (max 6 dB, 0.3 s ramps) so the score never closes the gap.

| Time | Line | Who | Where | Treatment |
|---|---|---|---|---|
| 0.20 | aa rahi hoon! | Mummy 68 | in the hall with the camera, hurrying | as r12 (approved hook) |
| 7.20 | Ghanti tod doge kya! Ungli hatao! | Mummy 30 | at the open door, camera over her shoulder | as r12: close, bright porch room |
| 16.60 | Mummy, flight chhoot jayegi! | Beta 25 | passes her with the trolley, out of the door toward the gate | 0 > -3 dB, LP 14 > 8 kHz, porch -19 > -15, pan 0 > +0.1, over the last 65 % (walking away) |
| 18.50 | Beta, ek baar gale toh... | Mummy 48 | at the doorway, camera behind her | close, porch -20 |
| 22.50 | Pahunch ke phone karta hoon. | Beta 25 | a hand at her feet, then down the step and away | 0 > -3.5 dB, LP 14 > 7.5 kHz, lane -20 > -15, pan 0 > +0.1, over the last 60 % |
| 29.35 | Aaoge toh ghanti aaram se bajana! | Mummy 48 | at the door, calling to the cab across the yard | close, lane -16 (her call opens into the lane) |
| 32.08 | (laugh) Bilkul nahi! | Beta 25 | at the cab window, the camera at the car | -2 > -3 dB, LP 11 > 9 kHz, lane -15 > -14; music -2.5 dB |
| 33.71 | Jab tak daantogi nahi, ungli nahi hataunga! | Beta 25 | in the cab pulling away (the wide at the gate), then her face: he is going away from her | **far and moving away:** -3 > -6.5 dB, LP 9 > 5 kHz, lane -12 > -10.5 (the room stays, the dry falls), pan 0 > -0.2, over the whole line; music -5.5 dB. (A first pass at -4 > -10 dB, LP 3 kHz lost "hataunga", the callback for scene 7: eased.) |
| 41.57 | Mummy! Pahunch gaya! | Beta 25 | phone voice on her chair shot | as r12 (phone band). On its own stem `voice-s4-phoneA.wav`: when the airport shot comes back the line goes DIRECT there (`airport/`) and this copy is dropped |
| 43.73 | Aur haan, khaana bhi kha liya! | Beta 25 | phone voice on her shot | as r12 (phone) |
| 50.23 | Beta, is saal toh aaoge na? | Mummy 55 | phone voice on his desk shot | as r12 (phone) |
| 53.23 | Dekhta hoon, Mummy... | Beta 30 | at his desk, close | as r12 (office room -24) |
| 57.57 | Haan haan, tum kaam karo... | Mummy 55 | in her chair, close | NEW TAKE; close, hall -20 |
| 67.50 | aa rahi hoon! (echo) | Mummy 68 | in the hall | as r12 (approved hook audio) |
| 70.57 | Aa rahi hai! Bhaag, bhaag! | lane boy | outside at her door, the camera with them | as r12 (inside the hook echo's own mix, already a lane voice) |
| 75.38 | Beta...? | Mummy 68 | on the floor in the wide, across the hall from the camera | -2 dB, hall -15 (more room than her close) |
| 76.92 | Abhi toh daanta bhi nahi... ungli kyun hata li? | Mummy 68 | floor close-up | close and dry: hall -23 (sad = close) |
| 85.40 | Suno! | Mummy 68 | at the gate, close, calling into the lane | NEW TAKE; close, lane -15 |
| 86.10 | Mera Beta nahi dikha? | Mummy 68 | OFF SCREEN: the picture is the boys in the lane, she is at her gate across it | NEW TAKE; -3.5 dB, LP 8 kHz, lane -12, pan -0.15; music -3.5 dB (first pass -5 dB / 6.5 kHz dropped "Mera") |
| 87.78 | Tumhare saath hi padhta hai. | Mummy 68 | back on her at the gate | NEW TAKE; close, lane -16 |
| 89.77 | (laugh) Pagal Dadi! | lane boy | the boys backing off, then running | -1.5 > -4 dB, LP 12 > 8 kHz, lane -14 > -12, pan 0 > +0.15 over the last 40 %; music -2.8 dB |
| 94.49 | Mummy, two minute hain bas. | Beta 45 | walking the glass corridor, phone at his ear | NEW TAKE; close (+1.5 dB: the weary low take carries less in the phone band), office -20 |
| 96.82 | Beta! School ki chhutti ho gayi? | Mummy 68 | in her chair at home, close (her shot) | NEW TAKE (this sentence only); close, hall -20 |
| 99.80 | Seedha ghar aana... | Mummy 68 | phone voice on his shot | as r12 (phone) |
| 105.07 | ...Mummy? | Beta 45 | his close-up | office -22 |
| 106.30 | Rakhti hoon, Beta... | Mummy 68 | phone voice on his close-up | as r12 (phone) |
| 117.31 | Aa gaya! Mera Beta aa gaya! | Mummy 68 | in her chair inside, the camera with her (he is outside) | NEW TAKE; close, hall -17 |
| 123.57 | Daantogi nahi? | Beta 45 | at the door, close | as r12 (porch) |
| 126.70 | Ji... aap kaun? | Mummy 68 | at the door, close | as r12 |
| 130.03 | Mummy... pehchaana nahi? | Beta 45 | close | as r12 |
| 135.13 | Mera Beta? Woh toh itna sa hai. | Mummy 68 | the doorway two-shot, wide | -1 dB, porch -17 (a first pass at -2.5 dB / LP 10 kHz blurred "itna sa": the reel's key line stays clear) |
| 139.80 | Aur aap ghanti aise mat bajaya kijiye... | Mummy 68 | close | as r12 |
| 146.83 | (sobs) | Beta 45 | bowed at her feet, the wide | -1.5 dB, LP 11 kHz, porch -17; music -1.5 dB |
| 150.13 | Ghar jaiye, Beta... | Mummy 68 | close two-shot, intimate | as r12: close and dry |

Phone lines (s4 A and B, s5 phone, s9 phone1 and phone2) keep their 320 to 3300 Hz band and saturation from the scene
mixes: no room is added (the phone is at the listener's ear).

## Airport insert (for the r13 builder)

| File t | Line | Who | Where | Treatment |
|---|---|---|---|---|
| 1.5 (cut + 1.0 s) | Mummy! Pahunch gaya! | Beta 25 | outside the glass airport, snow, phone at his ear, close | DIRECT: dry + open-air snow room (RT 0.25 s, 5 kHz) at -22, as the approved r8/r10 airport; the airport front ducks 3 dB under it |
