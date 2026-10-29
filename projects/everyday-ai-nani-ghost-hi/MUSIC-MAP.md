# Music map (issue 2, 2026-10-29 next session), on full-v3d (152.7 s)

Scene clock from the full-v3 join (30 fps): hook 0-19.9, S2 19.9-36.2, S3 36.2-40.2, S4 40.2-45.2, S5 45.2-65.1,
time-passing beat 65.1-68.6, S6/S7 68.6-97.1, S8 97.1-113.2, S9 113.2-127.5, S10 127.5-139.7, CTA 139.7-152.7.

Now: no melodic music anywhere. Only CC0 drones/beds: hook dream 0-5.8 (bed_a tension amb), S4 a low bowed string
note, S5 bed_a rising under Mummy's steps (hard cut), S8 bed_b drone rising with the peeks, S9 bed_a dread bed,
S10 a drone swell on the bag 133-136. Silent of music: 5.8-45, 65-97, 139.7-end.

Proposed music spots (to audition one at a time, Sourabh picks by ear):
| # | Where | Time | Mood | Note |
|---|---|---|---|---|
| M1 | S2+S3 morning, Diwali prep | 19.9-40.2 | light, warm, ordinary (flute/sitar, soft) | the longest stretch with nothing; contrast before the horror |
| M2 | S5 evening, Mummy's diya false scare | 45.2-65.1 | low creepy score under the existing bed | a real tune, not only a drone |
| M3 | time-passing beat + the call | 65.1-~80 | night dread (slow piano/music box, low pad) | stops before the knocking: S7 stays silent |
| M4 | S8 peeks | 97.1-~107 | horror strings rising, cut dead on the empty peek | replaces/adds to the drone |
| M5 | S10 morning + CTA | 127.5-152.7 | M1's morning theme returns, then a playful-creepy tag under the CTA | callback = closure |
Kept silent on purpose: hook steps/bell, S7 knocking and its near silence, S9 reveal (laugh), the faint.
S4 (village) waits for issue 3.

## M1 PICKED (Sourabh): Kevin MacLeod "Ishikari Lore" (CC BY 4.0)
Audition `media/sfx/score/m1/audition_m1.py` -> `out/music-m1/index.html` (Nu Flute, Ishikari Lore, Village Consort,
Wholesome). Placement as auditioned: from S2's cut (19.93), track from 0 s, 1.5 s fade in, -27 LUFS in gaps, -9 dB
under speech, 3.5 s fade out ending about 41.7 (into S4). Its theme returns in M5. Caption credit needed.

## M2 PICKED (Sourabh): Kevin MacLeod "Unseen Horrors" (CC BY 4.0)
Audition `media/sfx/score/m2/audition_m2.py` -> `out/music-m2/index.html` (Unseen Horrors, Echoes of Time, Darkest
Child, Gathering Darkness). Placement as auditioned: track from 0 s, enters at S5's start (45.17) with a 1 s fade in,
rises -34 to -24 LUFS under the six steps, HARD cut (20 ms) with the existing bed at S5 6.77 (51.94); silence after.

## M3 PICKED (Sourabh): Kevin MacLeod "Long Note Four" (CC BY 4.0)
Audition `media/sfx/score/m3/audition_m3.py` -> `out/music-m3/index.html` (Lightless Dawn, Long Note Four, Darkest
Child, Dark Times). Placement as auditioned: track from 0 s, in at the time-passing beat (65.43, 2 s fade in), -31
rising to -26 LUFS, ducked up to 8 dB under the bell and his lines, HARD cut at 84.90 (first soft knock 85.37).

## M4 PICKED (Sourabh): Kevin MacLeod "Gathering Darkness" (CC BY 4.0)
Audition `media/sfx/score/m4/audition_m4.py` -> `out/music-m4/index.html` (Penumbra, Gathering Darkness, The Descent,
Giant Wyrm). Placement: track from 20 s, in on peek 1 (100.96, 1 s fade in), -33 rising to -20 LUFS, HARD cut as
peek 3 opens on the empty corridor (108.06).
Sourabh then asked: does changing tracks this often (4 in 2.5 min) break the rhythm? Earlier reels used one track.
-> full-reel preview with M1 to M4 together + research (docs/research) before any more spots.

## M5 (made, not yet judged): Ishikari Lore returns (M1's theme)
M5a next morning: S10 cut 127.51 to 135.80 (door closes, before the bag swell 136.68), 1.5 s fades, -27, ducked -9.
M5b under the CTA: 139.68 to 152.73, track from 8 s, -30, ducked -8, 1.5 s fade out.
Full versions (Sourabh: make all, decide later): `preview_full.py more|less` -> `out/music-full/index.html`:
more = M1 M2 M3 M4 M5a M5b; less = M1 M3 M5a M5b. On full-audio-v3 (old door line, old CTA) to match full-v3d.

## M1 + M5 CHANGED (Sourabh): Ishikari Lore sounded Japanese -> Kevin MacLeod "Nu Flute" (his first option)
Same placements (M1 19.93-41.73; M5a 127.51-135.80; M5b 139.68-end, track from 8 s). Full versions rebuilt.

## After full-v4 (Sourabh): M5a OUT (no music after he wakes); M6 = Unseen Horrors under S9 (113.60-122.50, cut
before the snap; picked from out/music-horror/index.html). Sets: LESS = M1 M3 M6 M5b; MORE = M1 M2 M3 M4 M6 M5b.
- Sourabh: Long Note Four (M3, the call) removed. LESS = M1 Nu Flute, M6 Unseen Horrors (S9), M5b Nu Flute (CTA); MORE adds M2 Unseen Horrors (steps), M4 Gathering Darkness (peeks).
- Sourabh: Unseen Horrors (M2, Mummy steps) now in LESS too: LESS = M1, M2, M6, M5b. CTA laugh only after "follow karo" + echo (S11 14.30 s, laugh at 12.35).
- Sourabh: M2 (Unseen Horrors) now starts at the village diya (43.40), very low (-42) rising to -24 under the steps, hard cut at 51.94 as before; limiter -2 dBFS (AAC TP was -0.5).
- Sourabh: M4 Gathering Darkness (peeks, Nani closer in the corridor) in LESS too: LESS = M1 M2 M4 M6 M5b (= MORE).
- Sourabh: morning flute fade-out now a 6 s cosine (36.0-42.0; the squared ramp felt instant); after he wakes (S10) no ambience at all (colony/traffic/birds/bell out; mix_s910_v3 S10_AMB=0 with an inaudible floor).
- Sourabh: no music in the ending or the CTA (M5b out). Music now: M1 Nu Flute (morning), M2 + M6 Unseen Horrors, M4 Gathering Darkness. Bag drone left as is (felt only).
- Sourabh: the waking breath = a short sequence, fast then calming (take media/voice/s910/takes/wake-a 0-2.75 s, -38 fading to -47, from S10 +0.45), normal to low.

## FINAL MUSIC (Sourabh, 2026-10-30): Ishikari Lore (morning, 0:20-0:42, 6 s fade), Unseen Horrors (village diya ->
Mummy's steps; S9), Gathering Darkness (peeks). No music in the ending or the CTA. Nu Flute and Long Note Four out.
Caption credit: Ishikari Lore, Unseen Horrors, Gathering Darkness (Kevin MacLeod, CC BY 4.0). Limiter -2.5 dBFS:
-14.9 LUFS, AAC -1.1 dBTP. out/full-v4-less.mp4 = the final.
