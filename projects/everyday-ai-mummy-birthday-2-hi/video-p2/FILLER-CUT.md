# Part 2: filler cut plan for version four-f (editor, 2026-10-08)

Plan only. Nothing was edited, rendered or committed. I watched `out/p2-version-four-f.mp4` (151.53 s) as 4 fps contact
sheets (scratchpad `fc/sheet_*.jpg`, one sheet per 10 s, 8 frames a row = 2 s a row) and checked it against the voice map
in `out/join-tmp-v12/lines.json` and the shot tables in the current make scripts (S3 `S3_HELD=1`, S4 `S4_HELD=1`, S5 v3
tight, S6 draft11, S7 v9 `S7_HELD=1` with pc, S8 v2 tight, S9 v7 tight).

Scene starts in four-f (render lengths from `join-tmp-v12/list.txt`, checked against three voice anchors: S6 door line
67.90, S7 "Khaana kha liya" 73.81, S9 "Khaana kha lo" 117.56, all exact):
S1 0.00, S2 5.43, S3 10.90, S4 18.50, S5 41.10, S6 60.80, S7 70.00, S8 109.50, S9 114.10, end 151.53.

## The honest number first

- **Safe cuts only: 11.4 s, reel 2:20.2.** That is the part 1 length (2:21), not the 2:05 to 2:15 asked for.
- **Safe plus Sourabh's calls: 18.9 s, reel 2:12.6.** Inside the target.
- The gap is real: most of the remaining time is voice (approved lines), the photo and flashback, the card section and the
  song. I did not pad the safe column. To reach the target, Sourabh has to say yes to the song line (2.8 s) and some of the
  small holds.

## Where the time goes now (why these cuts)

The slowest stretch is **10.4 to 31.4: 21 s with no voice** (S2's last word to "Mummy ne..."). About 12 s of it is process
(search, almirah, untie, box) and 8 s is the photo and flashback (emotional, kept). The other process stretches are the walk
to her door (S6, 60.8 to 66.3), the run-up to the song (S9, 114.1 to 125.4: 11 s for one line and a spoon), and the phone
and headphones set-up (40.1 to 42.7). Those are where the cuts are.

## Cuts, in reel order

Times are four-f reel times. "Old -> new" are shot lengths in seconds. Every later time moves up by the running total.

| # | Reel time | Scene / shot | What goes or shortens (old -> new) | Saves | Process or emotion | Risk | Re-render | Mark |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.90-12.90 | S3 `sm` (lifts the mattress, searching his room) | hold 2.00 -> 1.30 | 0.70 | Process (searching). His face still reads; the push is just quicker | low | S3 | safe |
| 2 | 12.90-14.90 | S3 `a` (almirah door easing open, eyes on her door) | 2.00 -> 1.50 | 0.50 | Process. The creak and the look to her door still land | low | S3 | safe |
| 3 | 14.90-16.30 | S3 `c` (wedding cards insert) | 1.40 -> 1.00 | 0.40 | Process. Stays in: S5's "Shaadi card ka safed hissa lo" needs it seen | low | S3 | safe |
| 4 | 16.30-18.50 | S3 `f` (the two boxes, "Neha" / "Sourabh", his pull) | 2.20 -> 1.80, pull swap 1.30 -> 0.95, box-slide foley with it | 0.40 | Process. Both name slips still read for 0.95 s before the pull | low | S3 | safe |
| 5 | 18.50-19.80 | S4 `u` (unties the string on his rug) | 1.30 -> 0.80 | 0.50 | Process (opening). String sound stays, lid sound moves with it | low | S4 | safe |
| 6 | 19.80-21.60 | S4 `b` (box insert: boat, elephant) | 1.80 -> 1.30, elephant dissolve 0.95 -> 0.65 | 0.50 | Process. Boat and elephant both still seen | low | S4 | safe |
| 7 | 40.10-41.10 | S4 `ph` (phone to silent) | 1.00 -> dropped; `i` (the idea) cuts straight to S5's headphones | 1.00 | Process (phone set-up). The phone is in his hand in every S5 shot and the ChatGPT screen (cam1) says what he is doing. Nothing in the story uses "silent" | low | S4, then bed chain | safe |
| 8 | 41.10-42.65 | S5 `hp` (headphones on, three drawn poses) | 1.55 -> 1.15, swaps 0.50/1.00 -> 0.38/0.75 (all three poses kept, his headphones fix) | 0.40 | Process (headphones) | low | S5 (voice LEAD and every later S5 time -0.40) | safe |
| 9 | 55.75-56.85 | S5 `cut` (scissors in the wedding card) | 1.10 -> dropped; `l2` (his smile) cuts to `da` | 1.10 | Process (making). `da` opens on the wedding card with the window already cut out, at the top of frame, so "he cut it" reads from the result | low | S5 (montage music lift follows) | safe |
| 10 | 60.80-61.80 | S6 `dk` (in his room, lifting the plate) | 1.00 -> dropped; S5's side-by-side cuts to `tp` (tiptoe down the hall with the plate) | 1.00 | Process (walking, preparing). The plate was on his desk in S2; `tp` shows him carrying it | low | S6, bed chain | safe |
| 11 | 63.70-65.20 | S6 `kn` (fist raised, the breath before the knock) | 1.50 -> 1.10; bump, fall and clang move -0.40 | 0.40 | Process with a small hesitation. 1.1 s still reads as "he cannot knock" | low | S6 | safe |
| 12 | 66.30-67.90 | S6 clang -> her "Beta? Kya hua?" through the door | GAP 1.60 -> 1.00 (`fl` 0.90 -> 0.60, the freeze starts sooner; lamp, steps, latch follow the line) | 0.60 | Gap between a sound effect and a line, not inside one. Note: `make_s6.py` says the 1.60 matches the hook, but the approved hook S1 v14b now has clang 1.60 -> line 2.30, a **0.70** gap. 1.00 keeps his frozen dread and sits nearer the hook | low to medium | S6 | safe |
| 13 | 71.70-73.81 | S7 `ws` (worry softens) and `d1` lead-in before "Khaana kha liya, beta?" | ws 1.20 -> 0.85 (its face dissolve kept whole), d1's 0.91 s before her first word -> 0.55 | 0.70 | Her soft smile is already on screen from about 72.2; it holds 1.6 s before she speaks. Now about 1.0 s | low | S7 (LEAD, SEC and every later S7 time -0.70) | safe |
| 14 | 95.18-96.82 | S7 `h3` (caught, he looks up) before his breath | remove the INS hold (31.30, 0.35) "the step to 1.00 s": the two-step shot it was made for was cut in v8; h3 1.40 -> 1.05 (look-up swap at 0.60 kept) | 0.35 | A leftover gap from a shot that no longer exists | low | S7 (`INS` list, voice-src, states.json, section times) | safe |
| 15 | 109.50-110.60 | S8 `tk` (he takes one katli) | 1.10 -> 0.60 | 0.50 | Process (taking). The feed, her bite and his laugh untouched | low | S8 | safe |
| 16 | 114.10-116.10 | S9 `qt` (the awkward quiet after the laugh) | 2.00 -> 1.50 | 0.50 | Half beat, half pause. 1.5 s still reads as "the laugh is gone" | low | S9 (everything after -0.50) | safe |
| 17 | 116.10-117.10 | S9 `pk` (she lifts the spoon off the plate) | 1.00 -> dropped; `qt` cuts to `ho` (spoon held out) | 1.00 | Process (preparing). `ho` shows the spoon in her hand beside the plate; her line explains it | low | S9 | safe |
| 18 | 120.30-121.80 | S9 `sl` (he looks at the spoon, before the idea swap) | the look 1.50 -> 1.10 (idea swap 7.70 -> 7.30 S9 time, the idea face keeps its 1.00) | 0.40 | Set-up beat. The idea face (the comic turn) is untouched | low | S9 | safe |
| 19 | 150.54-151.53 | S9 end card after "Aur follow karo" | TAIL 1.00 -> 0.60 (TRIM-10S #14, never applied: TAIL is still 1.00 in `make_s9v7.py`) | 0.40 | Dead tail. The comment card is up from about 143.8 | low | S9 (DUR, end fade, music tail fade) | safe |
| | | | **Safe total** | **11.35** | | | | |
| 20 | 10.90-12.90 | S3 `sm` | drop it whole instead of #1: S2's last look to the door cuts straight to the almirah | +1.30 more | Process. Loses "he searched his own room first" (his panic) | medium | S3 | Sourabh's call |
| 21 | 22.80-25.80 | S4 `pr` (the print in his hands, push into the boy's grin) | 3.00 -> 2.40 | 0.60 | Emotional, first sight of the photo. 3 s may outlast it, the flashback carries on from it | medium | S4 | Sourabh's call |
| 22 | 37.19-38.50 | S4 `f` (his face held after "Meri har ek cheez") | 1.31 after the word -> 0.90 | 0.40 | Emotional hold. Hand to mouth (36.29) still lands well before the cut | medium | S4 | Sourabh's call |
| 23 | 59.35-60.80 | S5 `side` (old and new card side by side) | 1.45 -> 1.10 | 0.35 | The payoff of the making. Already trimmed once | low to medium | S5 | Sourabh's call |
| 24 | 77.94-79.14 | S7 `h1`, the silence between his "Abhi... nahi..." and the gulp | 1.20 -> 0.80 | 0.40 | His stalled guilt. One continuous take in `voice-src.wav`, so this is a silence cut in `assemble_voice.py` plus new lip-flap states, not just a shot change | medium | S7 (voice assembly, states.json, every later time) | Sourabh's call |
| 25 | 83.37-84.72 | S7 `m2`, his requested pause before "Arre" | 1.00 -> 0.60 | 0.40 | Creator-requested pause | medium | S7 (INS 1.00 -> 0.60) | Sourabh's call |
| 26 | 89.60-90.94 | S7 `d2`, his requested concern hold before "Achha..." | 1.29 -> 0.90 | 0.39 | Creator-requested hold | medium | S7 (voice gap) | Sourabh's call |
| 27 | 99.09-100.59 | S7 `gv`, the card held out after "Mummy." before she takes it | INS 0.56 -> 0.20 | 0.36 | Emotional (the give). 1.5 s from his word to her laugh; 1.1 s may be enough | medium | S7 (INS) | Sourabh's call |
| 28 | 109.50-110.60 | S8 `tk` | drop it whole instead of #15: the hug cuts to him feeding her | +0.60 more | Process. Watch the plate's katli count at the cut (continuity review) | low to medium | S8 | Sourabh's call |
| 29 | 128.37-131.14 | S9 song, lyric line 2 "Class 2 mein jo banaya" (128.52-130.86) and her first reaction `lo` | cut the song file in the gaps (after L1 ends 128.22, before L3 starts 131.29); shots `sd` and `lo` go, `hr` runs to the cut, then `hw` | 2.77 | His favourite. The song becomes "Happy birthday Mummy... Aaj bhi wahi banaya, kyunki drawing karna ab tak nahi aaya": the joke (still cannot draw) survives and "wahi" points at the card she is holding. Loses the Class 2 callback and her confused face (her twitch and the ears laugh stay). L3 cannot go instead: L4's "kyunki" needs it | medium to high (a splice in a sung take, bar timing; listen at the joint) | S9 (voice, lip flap, shots, foley, music bed) | Sourabh's call |
| | | | **Sourabh's calls total** | **7.57** | | | | |
| | | | **All** | **18.92** | | | | |

Reel after safe only: 151.53 - 11.35 = **140.2 s (2:20.2)**. After all: 151.53 - 18.92 = **132.6 s (2:12.6)**.
Hitting 2:15 with the smallest risk: safe + the song line (#29) + #21 + #22 = 15.1 s, reel 2:16.4; add #25 and #26 for
2:15.6.

## The 3 biggest single wins

1. **Song line 2 out (#29): 2.77 s.** The one large block left. Sourabh's call: it is his favourite and it is a splice in a
   sung take.
2. **S3 search held shorter (#1 to #4): 2.0 s safe, 3.3 s with #20.** Four process shots of 1.4 to 2.2 s each, in the
   longest no-voice stretch of the reel. The four-shot "held" structure stays.
3. **The walk to her door (S6, #10 to #12): 2.0 s safe.** He walks, sets down, hesitates, then 1.6 s of silence before her
   line. Drop the desk shot, a shorter hesitation, and the clang-to-line gap nearer the hook's 0.7 s.

(Close behind: S9's run-up to the song, #16 to #18, 1.9 s; S4 phone and S5 headphones, #7 and #8, 1.4 s.)

## Not touched, and why

- **S1 hook and the PART 2 title**: approved.
- **S2** (5.47 s): voice-bound; the only spare is about 0.3 s before the voice and 0.3 s after. Not worth a re-render.
- **Every voice line**, the S4 inner voice (its sigh is inside the take), ChatGPT's lines, the S11 narrator (one take, its
  pauses inside it).
- **The photo, flashback and back of the print** (S4 `x1`, `fh`, `fg`, `bk`), except the optional #21: the emotional core
  and the reason for the card.
- **Her face at the card, `pc`, and the hug `hg`** (103.1 to 109.5): emotional peak, few frames held long, as he asked.
  `pc` was restored by him in four-f.
- **S7 `h1` and `d2` held singles**: his "held" rule; only the gaps inside them are listed (#24 to #26).
- **The ChatGPT stretch in S5** (42.7 to 54.6): all voice.
- No stickers, no PART 2 pill, no part 1 scold, no held-plate device.

## Story check after all cuts

A stranger still sees: her wet eyes and the crash call (hook, untouched); him numb at the monitor ("Kya karoon..."); a quick
search, the almirah, the wedding cards, his box; the photo, the flashback, "Mummy ne... sab kuch sambhaal ke rakha hai. Meri
har ek cheez."; the idea, headphones, ChatGPT's answer on screen; the cut wedding card and the drawing copied; the walk, the
crash at her door; her door, his stalled sorry, "Arre, koi baat nahi"; the card given; "Thank you, thank you beta!", her
thumb on the card, the hug; the katli; "Khaana kha lo, beta"; the spoon song; the ear pull and the narrator. Nothing in that
chain depends on a dropped shot.

## Build notes (when approved)

1. Rebuild with the same environment as four-f: `S3_HELD=1`, `S4_HELD=1`, `S7_HELD=1` (pc on), S5/S8/S9 tight defaults.
   `bedpos.py` reads `make_s3.py`, `make_s4.py` and `make_s5v3.py --dur` by subprocess, so it must run with the same
   variables, or S2/S3 and S5 beds start at the wrong file point and the S4/S5 and S5/S6 joins step.
2. S3 (#1 to #4): new durations in the `V10` CUTS row and the pull offset; the bed is one flat track, so nothing else.
3. S4 (#5 to #7, #21, #22): the `HELD` CUTS rows; foley rows follow their shots; drop `ph` from the list.
4. S5 (#8, #9, #23): `hp` and `NEWD` (drop `cut`), voice LEAD moves -0.40; the montage music lift follows `MONT`.
5. S6 (#10 to #12): SHOTS times, `GAP`, `BUMP`, `CLANG`; LAMP/STEPS/LATCH follow `LINE_END`.
6. S7 (#13, #14, #24 to #27): the `OPENING` ws row and LEAD; `INS` entries (remove the 0.35 one; 1.00 -> 0.60 for #25;
   0.56 -> 0.20 for #27); #24 and #26 need `assemble_voice.py` and a new `states.json`. SEC moves, so every card-section
   time moves with it (they are written as `T(t)`). Foley v9 and `music_v9.py` rebuild with it.
7. S8 (#15 / #28) and S9 (#16 to #19, #29): S8 `D_`; S9 `qt`/`pk`/`sl` lengths, `TAIL`, and for #29 the song splice, the lip
   flap states, the `sd`/`lo` rows and the music bed (`music_v7.py`) re-cut on the same joint.
8. Then `join_full_v2.sh` (stem lengths) and `join_full_v3.sh`. Listen at S3/S4, S4/S5, S5/S6, the S6 clang, and the song
   joint if #29 is taken.
