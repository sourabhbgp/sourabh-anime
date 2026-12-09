# Reel 14 Darwaza r14l: independent SOUND QA (whole reel)

Reviewer: independent QA agent (did not build this), 2026-12-09. Brief: `QA-R14L-SOUND-BRIEF.md`. Report only, nothing
fixed. Checked: `video/r14/darwaza-r14l.mp4` (its AAC audio, 141.43 s) first; then `sound/r14/` (r14k mix and stems),
`script-roman.txt`, `sound/score/NOTES.md` and `build_score_v9.py`, `video/r13/CHECK.md`, then `reviews/r11/qa-audio.md`
and `sound/r13/PERSPECTIVE.md` (read last). Times are r14l seconds (frame = s x 30). Evidence strips:
`reviews/r14l/qa-audio-frames/`.

**The r14l audio is the r14k audio, bit for bit** (decoded PCM of both MP4s compared: identical; `R14L-REPORT.md` says
only her mouths changed). So the r14k stems (`sound/r14/stems-r14k-*.wav`) are the stems of this render, except the last
1.9 s (nit 14).

## Verdict: PASS

**0 critical, 0 major, 8 minor, 6 nits. Audio score 7.8 / 10 (gate 7.5).**

Every r11 critical and major is gone: no digital hole anywhere (no 10 ms window under -70 dBFS before the final fade),
scene 8 opens on room, scene 9 has room under her shot and the office bed no longer holes or loops hard, the scene 3
honk is gone with its line, the "raah dekh" attack is gone. Every line reads on a phone-speaker sim, every bell start
and stop is on the finger, phone voices sit on the listener's side of every cut, and Mummy is one woman at 30, 48, 55
and 68. What keeps it from an 8.5: two music exits that drop in about 1 s (one through the scene 8 > 9 white flash),
the score crowding three lines in the phone band (the airport "Mummy!", the cab "hataunga" tail, "Haan haan"), and an
ending that fades out mid-note on ga in 0.7 s.

## Scripted results

| Check | Result |
|---|---|
| Streams | H.264 1080x1920 30 fps; AAC 48 kHz stereo; 141.433 s, audio = video |
| Loudness (MP4, after AAC) | **-13.8 LUFS** integrated, true peak **-1.8 dBTP**, LRA 9.2 LU: PASS |
| Short-term max (3 s) | -10.8 LUFS at 9.6 s (her scold over the bell): PASS (about -10 limit) |
| Short-term min | -32.9 LUFS at 127.0 (his sobs bowed, before the score enters): designed |
| silencedetect -45 dB / 1 s | none |
| Floor scan | 100 ms windows under -60 dBFS: only 141.3 (the final fade). 10 ms under -70: only 141.43. Quietest 1 s windows: -46.1 dBFS at 88.0 (scene 9, minor 6), -42.9 at 63.5 (scene 7 > 8 dissolve). PASS |
| Mono fold-down | L/R correlation (1 s) min 0.15 at 88 s, never negative; mono level loss -0.03 dB: PASS |
| Clicks / splices | no 10 ms jump at any picture cut except designed hits (jump catch 11.20, the scene 10 bell going faint 106.10, 16 dB over about 20 ms). No splice click heard in the data: PASS |
| Music stem dip table (1 s vs centred 10 s median) | over 6 dB only at the planned exits/outs: 54-55 (exit before the echo), 79-80 (exit into scene 9), 106-109 (drone out for "aap kaun"), 127-128 (re-entry on the sob), 140-141 (end) |
| Loops | scene 5, 7, 8 and the scene 10 porch tail beds: no repeat over 0.5 correlation (0.8 s segments). Scene 9 office: 3 windows at 0.55 to 0.59 (lag 5.6 s), minor 6 (r11 was 0.84). Faint bell: the 1.24 s chime train (nit 11). Tanpura drone: exact 2.85 s cycle (minor 7). The score repeats only its designed callbacks (scene 2's opening Sa phrase returns under the scene 8 gate, 68.6-72.4, and at the sob, 129.1) |
| Whisper small (mlx), per line: mono mix, phone sim (mono, HP 300 Hz x2, LP 4.5 kHz, +3 dB at 1.5 kHz), and the dry voice stem where a line was weak | every line present in mono and phone; weak reads traced to the takes (table below) |

## Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 77.5-78.6 (f 2325-2358) | minor | music exit | **The score leaves scene 8 in about 1 s, through the white flash into scene 9.** Music stem -22 dB at 77.4, -45 at 78.2, -54 at 78.5, gone at 79.6, under his first word "Mummy, office mein hoon" (78.24). Scene 9 without music is planned (since r11), but the rule (Sourabh 2026-12-02) names white flashes: "lower it, never drop it, else it looks broken". 23 dB in 0.8 s on a flash can read as the music cutting. Strip: `qa-audio-frames/s8s9.png` | Start the exit at 75.9 (on her gate smile after the boys run) with a 2.5 s qsin ramp, so the score is at about -40 dB as the white flash peaks (77.8) and gone before his line. No change inside scene 9 |
| 2 | 52.8-54.1 (f 1584-1623) | minor | music exit | **The exit before the hook echo is about 1.2 s again** (r11 #8 was fixed to 2.3 s; the r14i trim of the "next evening" wide squeezed it): -23 dB at 52.7, -35 at 53.1, -50 at 53.8, -70 at 54.1, gone 54.5 at the ring. It comes straight off the score's loudest scene 5 moment (-17 at 52.1). Strip: `qa-audio-frames/s5s6.png` | Begin the ramp at 51.8 (on the call-ended screen, 50.7-52.5) and reach -40 dB at 54.1, so the last 2.3 s glide; keep the silence under the ring |
| 3 | 30.9-31.2 | minor | music under a line | **Airport "Mummy! Pahunch gaya!"**: in 300 Hz-4 kHz the score sits only 4 to 5 dB under "Mummy!" (voice -15/-16, music -20, 100 ms) and 11.8 dB under the line (median); rule 15 to 18. The flight swell lands on his first word. Reads on both passes ("pahuch/pahucha gaya"). | Dip the music 5 dB at 30.7-32.5 (0.3 s ramps), letting the swell return in the gap before her chair shot (32.9) |
| 4 | 23.8-24.6 | minor | music under a far line | **"...ungli nahi hataunga!"** (Beta in the cab, far, moving away: perspective is right, -16.6 > -23 dB and the top falls 8 to 12 dB). But the score is level with or over its tail: 24.3 v -27 / m -30, 24.4 v -31 / m -29, 24.5 v -34 / m -28 (band). Whisper reads "hataunga" as "rada/ata" in the mix; dry it is "rathavaga", so the take is soft there too, and the music takes the rest. The word sets up "Daantogi nahi?" and the bell in scene 10. | Dip the music 4 dB at 23.6-24.8 (0.3 s ramps). Leave the far treatment as it is |
| 5 | 46.3-47.3 | minor | music under a line | **"(laughs) Haan haan, tum kaam karo."** A bansuri swell lands on the laugh and "haan haan": music -27 to -30 dB against her -25 to -29 there (band, 100 ms); from "tum kaam karo" (46.9) it is 18 dB under. The words themselves are the weak take (dry stem also reads "ahaha", r11 nit 13), so this is small, but the music makes the soft part softer. | Pull the music 4 dB at 46.1-47.4 (0.25 s ramps); the swell can bloom after "karo" (47.4). Voice: note for the next voice pass only |
| 6 | 78.0-95.2 | minor | room tone | **Scene 9 office bed is thin**, though no longer dead: band level -45 to -56 dB, 30 to 41 dB under his lines and her phone lines ("Seedha ghar" 39, "Rakhti hoon" 41; rule 25 to 35). Quietest 1 s of the reel is here: -46.1 dBFS at 88.0, between "...bajana" and his "...Mummy?". A weak repeat remains (0.55 to 0.59 at 5.6 s lag, 80.0-81.5 vs 85.6-87.1). | Raise the office bed 4 dB from 78.0 to 88.4 (still thinning 3 dB after "Rakhti hoon" as planned). If the repeat is the office file, offset the second pass by a non-repeating start point |
| 7 | 101.1-126.2 | minor | score | **The tanpura drone does not reach the listener.** It sits -46 to -50 dB in 300 Hz-4 kHz, 4 to 8 dB UNDER the porch bed and faint bell (-43 to -45). On a phone it is gone, so judge 1's "carry the melody through the doorway" is not delivered; it is also an exact 2.85 s pluck cycle for 25 s (a tanpura cycles, so this is fine if heard as one). | Decide the intent. To be felt: lift it 4 to 6 dB (it stays about 25 dB under speech) and vary the cycle (two alternating pluck patterns). Otherwise drop it and save the layer |
| 8 | 139.5-141.43 | minor | ending | **The reel ends mid-note.** The last held note is ga (about 416 Hz, G#4; Sa is E4 330 Hz) and it is faded 38 dB in 0.7 s (-21 at 140.5, -48.6 at 141.0, -58.8 at 141.25) with the picture fade. No resolved note and no beat of quiet (skill: end on a resolved note plus about 1 s of quiet). Strip: `qa-audio-frames/end.png` | Let the alap land on Sa before the fade (bridge the last 2 s with a held Sa, as the score's other bridges), or start the fade at 139.6 so the tail decays over 1.8 s, and end with about 0.5 s of room under black |
| 9 | 0.68, 0.88; 55.31 | nit | footsteps | Carried r11 #9: one slipper slap (0.68, mid band) and a low step-thump as the toe catches the rug (0.88, -5 dBFS on the stem); the same in the echo (55.31). The foot lands on frame 26-27 (on picture), so sync is right. The brief says "no footsteps (his rule)"; the hook was approved by him with this sound (2026-12-04). Strip: `qa-audio-frames/hook_fine.png` | His call. If the rule holds: drop the 0.68 slap (and its echo copy), keep the 0.88 catch (it causes the fall) |
| 10 | 60.02 vs 60.10 | nit | SFX sync | Scene 6 bell stops at 60.00-60.04; the finger leaves the switch at 60.10 (2.4 frames late). Within 2 to 3 frames, a viewer will not see it. Strip: `qa-audio-frames/s6_fine.png` | Optional: move the bell stop to 60.08 |
| 11 | 106.1-124.65 | nit | bell | Carried r11 #12: the faint ring is a 1.24 s chime train repeating (0.54 to 0.67), as a held chime does. Its band level (-46) is about equal to the porch bed, so on a small speaker under "aap kaun" it may vanish. | Phone pass: if he cannot hear it under "aap kaun", lift 3 dB |
| 12 | 0.2, 99.1 | nit | voice age | Carried r11 #10: old Mummy's excited lines sit above her at 30 (hook "aa rahi hoon" median 326 Hz, "Aa gaya!" 280, vs 238 Hz for "Ghanti tod doge"). "School ki chhutti" is now 235 Hz (was about 400): better. Her calm 68 lines are 164 to 228 Hz: right. | His ear only (approved hook take) |
| 13 | 1.56, 56.00 | nit | limiter | The two thuds peak +1.7 / +2.7 dBFS on the stem and are limited; carried r11 #14. | None unless he hears the thud flatten |
| 14 | 139.5-141.43 | nit | bookkeeping | `stems-r14k-{voice,scene,music}.wav` are digital zero from 139.6 to the end, but the master carries the score's tail there (correlation stems vs master 0.29, then 0). Any re-mix built from these stems would lose the ending. | When the mix is next touched, re-export the three stems to the full 141.43 s so they sum to the master |

## Say-hear table (every line; Whisper small: mono mix / phone sim)

| Time | Words (script) | Who, where (picture) | Heard | Perspective | Verdict |
|---|---|---|---|---|---|
| 0.20 | Aa rahi hoon! | Mummy 68, hall, rising from her seat | "aa rahi hoon" / same | close, hall room | clear |
| 2.1-3.2 | (her groan on the floor) | Mummy 68, floor close | (no words) | close, low (-28) | as designed |
| 7.20 | Ghanti tod doge kya! Ungli hatao! | Mummy 30 at the door, over the bell | "ghanta tor doge kya? ungli hatao" / same | close, porch | clear |
| 10.6 | (giggle) | Chhota, the jump | giggle | close | as designed |
| 17.48 | Aaoge toh ghanti aaram se bajana! | Mummy 48 at the door, calling to the cab | 2/2 | close, lane room | clear |
| 20.0-24.6 | (laughs) Bilkul nahi! Jab tak daantogi nahi, ungli nahi hataunga! | Beta 25, cab window then the cab leaving | 2/2 up to "ungli nahi"; "hataunga" weak | far and receding: -16.6 > -23 dB, top -18.7 > -30 dB: right | clear, **minor 4** |
| 30.90 | Mummy! Pahunch gaya! | Beta 25 at the snowy airport, DIRECT | "Mummy pahucha gaya" (phone) | close, outdoor | clear, **minor 3** |
| 33.54 | Aur haan, khaana bhi kha liya! | his phone voice on her chair shot | 2/2 | phone (lows -25, highs -23 dB): right side of the cut | clear |
| 38.32 | Beta, is saal toh aaoge na? | her phone voice on his desk shot (cut 37.93, line after it) | 2/2 | phone (highs -33 dB) | clear |
| 41.34 | Dekhta hoon, Mummy... meeting shuru ho rahi hai, kal karta hoon. | Beta 30 at his desk | 2/2 | close, office | clear |
| 45.68 | (laughs) Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon. | Mummy 55, her chair | rest 2/2; "Haan haan" reads "ahaha" (dry too) | close, hall | **minor 5** (take is the root) |
| 54.64 | Aa rahi hoon! (echo) | Mummy 68, hall | 2/2 | as the hook | clear |
| 57.3-60.4 | Aa rahi hai! Bhaag, bhaag! | lane boy, outside at her door (scene stem) | "aa rahi hai bhaag bhaag" / same | lane, the camera with the boys | clear |
| 61.74 | Beta...? | Mummy 68, floor | "beta" 2/2 | across the hall (-18.8, more room): right | clear |
| 69.88 | Suno! Mera Beta nahi dikha? Tumhare saath hi padhta hai. | Mummy 68 at the gate | "suno, mere beta nahi dikha, tumhare saathi padhta hai" 2/2 | close, lane room | clear |
| 73.6 | (laughs) Pagal Dadi! | lane boy, backing off and running | "pagal dadi" 2/2 | -6 dB under her, lane room | clear |
| 78.24 | Mummy, office mein hoon. Kaisi ho? | Beta 45, snowy corridor | 2/2 | close, office | clear |
| 80.8 | Beta! School ki chhutti ho gayi? | Mummy 68, her chair (cut 80.60; her line starts 80.8, after the cut) | 2/2 ("ho gai" on phone pass) | full range on her own shot: right | clear |
| 83.84 | Seedha ghar aana... aur ghanti aaram se bajana! | her phone voice on his shot (cut 83.33) | 2/2 | phone (lows -20, highs -26) | clear |
| 89.04 | ...Mummy? | Beta 45, his close | 2/2 | close, dry office | clear |
| 90.26 | Rakhti hoon, Beta. Tumhare aane se pehle bahut kaam hai. | her phone voice on his close | 2/2 | phone (lows -17, highs -28) | clear |
| 99.08 | Aa gaya! Mera Beta aa gaya! | Mummy 68 inside, rising, bell loud | full pass "aa gaya mera beta aa gaya"; tight clip "aagaya mere bita aagaya" | close, hall; bell inside with her | clear |
| 103.44 | (laughs) Daantogi nahi? | Beta 45 at the door, bell on | 2/2 | close, porch | clear |
| 106.56 | Ji... aap kaun? | Mummy 68 at the door, faint bell, drone out | "ji aap kaun" (phone); "ji aapko" (mono) | close, near silence as planned | clear |
| 109.9 | Mummy... pehchaana nahi? Sourabh... tumhara Beta. | Beta 45, crying close | 2/2 ("Sourabh" as "Sarab", as r11) | close | clear |
| 115.0 | (laughs) Mera Beta? Woh toh itna sa hai. | Mummy 68, two-shot | "mera beta, vo to itna sa hai" (phone) | doorway, -1 dB porch: right | clear |
| 119.66 | Aur aap ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya. | Mummy 68 close | 2/2 | close | clear |
| 126.3 | (sobs) | Beta 45 bowed at her feet | sobs | wide, low (-20.9) by design | as designed |
| 129.60 | Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi. | Mummy 68, the wipe | "ghar jaaiye beta, aapki maa raah dekh rahi hogi" (phone) | close and dry | clear (r11 #6 fixed) |
| 136.8 | (last sob) | Beta 45, last picture | under the score's last swell (7 dB under) | wide | as designed |

**Levels between characters and scenes:** close lines sit at -11.4 to -14.3 dB (full band, active speech), a 3 dB
spread across ten scenes and four ages. Lower by design and by perspective: cab far line -18.9, lane boy -19.7,
"Beta...?" -18.8, sobs -21 to -26. PASS.

**Mummy as one woman:** same voice across all ages; median F0 238 Hz at 30, 253 at 48, 197 to 266 at 55, 164 to 280
at 68 (excited hook 326, nit 12). Ranges overlap in every scene. PASS. **Beta:** 177 Hz at 30, 155 at 45 on the
office call (r11's 267 is gone), 146 to 210 at the door (crying lifts it). PASS.

**Phone voices:** all four phone lines lose lows (-17 to -25 dB under 250 Hz) and highs (-23 to -33 dB over 3.5 kHz)
against her in-room lines (-2 to -9 lows, -17 to -22 highs). Each is heard only while the picture is on the other
person; the airport line is direct on his own shot. PASS.

**Perspective:** PASS. The cab line recedes in level and top over the wide; the gate, lane and porch lines carry their
place's room; inside "Aa gaya!" is with her and the bell, then the porch takes over on the door; the scene 10 bell
drops to faint exactly on the cut to her face. No line was found on the wrong side of a cut.

## SFX table

| Cue | Sound at | Picture event | Offset |
|---|---|---|---|
| Hook bell | 0.00 | frame 0, her head up | on |
| Hook slap + toe catch | 0.68, 0.88 | foot lands, toe in the rug (frames 26-27) | on (nit 9) |
| Hook THUD | 1.56 | cut to her face on the floor (1.57) | on |
| Hook bell stops | 4.20 | floor wide, no finger shown (boys not in this hook) | by design |
| S2 bell | 5.77 | pre-lap under the white bloom, scene 2 at 6.17 | 0.4 s J-cut, fine |
| S2 bell dies | 10.02-10.06 | button released at 10.03 (switch close-up) | on |
| S2 jump catch | 11.20 | the jump cut 11.20 | on |
| S3 trolley | 16.28 | trolley/legs cut 16.27 | on |
| S4 airport gust | 30.36 | airport cut 30.30 | +2 frames |
| S5 call ended | 50.66 | call-ended screen 50.70 | on |
| Echo ring | 54.43 | cut 54.50 | 2 frames early (as r14i, fine) |
| Echo THUD | 56.00 | her face on the floor (56.0) | on |
| S6 boys outside | 57.33 | cut outside, bell heard from outside, the boys' line | on |
| S6 bell stops | 60.02 | finger leaves the switch 60.10 | 2.4 frames early (nit 10) |
| S8 trunk, shoes set | 66.06; 67.13, 67.48 | trunk lid, shoes placed (cut 67.03) | on |
| S10 bell starts | 96.38-96.42 | finger presses at 96.40 | on. Strip `s10_press.png` |
| S10 bell loud > faint | 106.10-106.18 | cut to her face 106.10 | on |
| S10 bell under "aap kaun" | 106.56-108.6 | faint (-46 band), drone out, no score | as briefed |
| S10 bell stops | 124.64-124.68 | his hand slides off 124.63-124.70 | on. Strip `s10_release.png` |
| Score in on the sob | 127.8 rising | first sob 126.3, bow wide | on, slow |

No sound without a cause found; no big visible event without sound.

## Score

- One track (bansuri, raga Bhairav alap), one continuous piece with planned silences: hook (0-5.8), the echo to the
  scene 7 floor (54.5-63.0), scene 9 to her "Aa gaya!" (79.6-101.1), "aap kaun" (106.4-108.5). No looped passage; the
  two repeats are designed callbacks of scene 2's phrase (scene 8 gate, the sob).
- Rises land on their beats: the shoes, her face after the cab, the flight, the call-ended reveal (52.1), the scene 8
  memory theme (63-72), the sob (127.8 > 129), the last picture (134-139.5).
- Never louder than the emotion: in gaps the score peaks -17 to -20 dB (band) against speech at -15; the last-picture
  swell sits about 5 dB under speech level. Under speech the close lines get 14 to 36 dB (median); the three tight
  spots are minors 3, 4, 5.
- Weak points: the two fast exits (minors 1, 2), the inaudible drone (minor 7), the unresolved 0.7 s ending (minor 8).

## What is genuinely good (keep it)

- Loudness and peaks on target after AAC; mono-safe; no holes anywhere: the r11 room failures are all fixed.
- Every bell start and stop is on the finger, and the scene 10 bell design (loud while he holds it, faint from her face
  on, gone on the hand slide) works exactly.
- Perspective reads on every line: the receding cab, the lane, the porch, inside with her, the phone on the right side
  of each cut.
- Mummy is one voice across 40 years; Beta 45 is now lower than Beta 25.
- "Ghar jaiye... raah dekh rahi hogi" is clean now; the key scene 10 lines get 28 to 36 dB over the score.

## Audio score: 7.8 / 10 (gate 7.5: PASS)

Technically clean and the perspective work is right. Points lost to the two 1 s music exits, three lines where the
score crowds a word in the phone band, an inaudible drone layer and an ending that fades mid-note. Minors 1, 2 and 8
are the ones a viewer may feel; 3 to 5 are quick music dips.
