# Part 2 trim plan: under 3:00, target 2:55

Editor, 2026-10-07. Plan only: nothing here has been built. Sources: `out/p2-s1-s7.mp4` (every cut frame-checked, voice
stems measured with silencedetect), `docs/STATE.md` (fine-tuning list, session seventeen), `s1/STORYBOARD.md` (v11) and
`make_s1.py`, `s4/STORYBOARD-v5.md`, `s5/STORYBOARD-v2.md`, `s7/STORYBOARD-v4.md` with `make_s7.py` (v5 render),
`s9/STORYBOARD.md` (v2), `script-roman.txt`.

Rules kept: no approved line changes; inside an approved take only silence is cut; gaps BETWEEN approved beats may close.
Protected: the hook and PART 2 title, her lie, the photo/flashback beat (S4 shots 4 to 13), the ChatGPT camera beat (S5
shots 3, 5, 7), the card handover, recognition (and its 1.5 s silence), thumb, palm (HOLD 3.4), grin, the song.

## 1. Where the reel stands

Reel times of the scene joins today: S1 0.00, S2 43.10, S3 55.00, S4 66.20, S5 89.50, S7 110.07, end 161.53.

| | Placement of the S11 narrator (9.43 s) | Reel end | Cut needed to 2:55 (175.0) | Cut needed to 3:00 |
|---|---|---|---|---|
| A | as briefed: ends 0.6 s after S9's 23.95 (so it starts at S9 time 15.12) | 161.53 + 23.95 + 0.60 = **186.1 s (3:06)** | 11.1 s | 6.1 s |
| B | after her last word: her "...game hi khel lo!" ends S9 22.83, narrator's soft laugh starts on the ear pull at 22.85 | 161.53 + 22.85 + 9.43 = **193.8 s (3:14)** | **18.8 s** | 13.8 s |

**Placement A is not possible as it stands.** Starting the narrator at S9 15.12 puts him over the high note "karna...",
the crack "aaya!", her laugh and her whole line "Bas karo, beta... isse achha toh tum game hi khel lo!" (20.47 to 22.83).
Two voices at once happens nowhere in this reel. The approved note ("starts while they are still laughing") fits only
the ear pull, after her last word. So **B is the real figure** and this plan is sized to it. B also needs about 8.4 s
of picture after S9's planned end (the ear pull and both laughing held under the narrator, or an end card): S9's plan
stops at 23.95 and has to be extended for it. (Trims to S9's ear-pull tail save nothing in B: the narrator sets the end.)

## 2. Cost key

- **F** free: S9 is not built yet, change its plan.
- **J** join trim: a scene's head or tail, done by trimming frames in the join script; no re-render. The scene's
  music.py still has to be re-run with the new length (S2 to S7's beds continue the previous scene's file positions), as
  v10/v11 of S1 did.
- **R** re-render: a cut inside a scene (make_sN.py times, foley, music EASE, sync_render).
- **M** music chain: any length change in S1 to S5 moves the file positions every later scene's bed starts from. One
  pass at the end re-sets them for all (the S1 v10 method: pick offsets so each scene still ends where the next expects).

## 3. Every candidate, ranked least to most damaging

Scene times are inside that scene (its own 0.00). Running total = seconds saved so far.

### Low risk (holds, repeated or dead setups, walks)

| # | Scene | Cut | Scene time | Saves | Cost | Risk to story / emotion | Running |
|---|---|---|---|---|---|---|---|
| 1 | S3 | Drop the gift-paper and polythene-bag inserts; keep the wedding-card insert | 5.60 to 6.80 (reel 60.60 to 61.80) | 1.20 | R, M | None: the CARD REWORK removed gift paper and ribbon; these set up things the story no longer uses | 1.20 |
| 2 | S1 | Drop the hall walk-away `m5`; S1 ends on his turn, S2 opens on him already walking in | 42.02 to 43.10 | 1.08 | J, M | Very low: S2's first 1.4 s is the same walk; the ellipsis reads cleanly | 2.28 |
| 3 | S5 | Last shot (the two cards side by side) 2.20 to 1.40 | 19.75 to 20.55 | 0.80 | J, M | Low: the payoff reads in 1.4 s; music lift still carries into S7 | 3.08 |
| 4 | S7 | His wait mid-hall (`stepback`), shot 5, 3.00 to 2.40 (storyboard trim order) | 5.90 to 8.90 | 0.60 | R | Low | 3.68 |
| 5 | S2 | Opening walk 1.40 to 0.90 (head) | 0.00 to 0.50 | 0.50 | J, M | Very low (pairs with #2) | 4.18 |
| 6 | S4 | Shot 1 untie 1.80 to 1.40 (storyboard trim order) | 0.00 to 0.40 | 0.40 | J, M | Very low | 4.58 |
| 7 | S2 | Door tail after his last word 0.84 to 0.50 | 11.56 to 11.90 | 0.34 | J, M | Very low | 4.92 |
| 8 | S4 | Shot 10 (back to now) 0.90 to 0.60 (trim order) | 12.20 to 13.10 | 0.30 | R, M | Low | 5.22 |
| 9 | S4 | Shot 16 phone to silent 1.00 to 0.70 | 22.30 to 23.30 | 0.30 | J, M | Very low | 5.52 |
| 10 | S9 | Shot 1 (her eyes well) 1.10 to 0.80 (S9 trim order) | 0.00 to 1.10 | 0.30 | F | Low | 5.82 |
| 11 | S7 | Clock 1.20 to 1.00 (trim order) | 0.00 to 1.20 | 0.20 | J | Very low | 6.02 |
| 12 | S1 | Silence after the narrator before the ring restarts 0.50 to 0.25 (title stays) | 9.12 to 9.62 | 0.25 | R, M | Low: title and narrator untouched | 6.27 |
| 13 | S1 | "Neha" incoming screen 1.00 to 0.70 | 10.32 to 11.32 | 0.30 | R, M | Low | 6.57 |
| 14 | S5 | Headphones-on 1.30 to 0.90 (the action still shown, fine-tuning fix kept) | 0.00 to 1.30 | 0.40 | J, M | Low | 6.97 |
| 15 | S5 | Montage: cut, sun/heart, boy/Mummy each 0.20 shorter | 15.55 to 18.35 | 0.60 | R, M | Low: a montage only gets snappier | 7.57 |
| 16 | S3 | Door ajar, closing, shut 2.60 to 2.00 | 8.60 to 11.20 | 0.60 | J, M | Low | 8.17 |
| 17 | S1 | Phone face down on the pillow 1.00 to 0.70 | 37.52 to 38.52 | 0.30 | R, M | Low | 8.47 |
| 18 | S7 | Held silence after the second knock 1.00 to 0.60 | 2.45 to 3.45 | 0.40 | R | Low | 8.87 |
| 19 | S4 | Shot 14 hold after "Meri har ek cheez" to 1.00 (trim order) | 19.15 to 20.70 | 0.55 | R, M | Low | 9.42 |
| 20 | S7 | Shot 24 (card to her heart) 2.20 to 1.90 (trim order) | 43.05 to 45.25 | 0.30 | R | Low | 9.72 |
| 21 | S7 | Dupatta 1.60 to 1.20 | 4.30 to 5.90 | 0.40 | R | Low | 10.12 |
| 22 | S3 | Lost in the hall (left, right, sees the almirah) 0.50 shorter | 0.00 to about 3.50 | 0.50 | R, M | Low | 10.62 |
| 23 | S1 | His turn from her door 0.90 to 0.60 | 41.12 to 42.02 | 0.30 | J, M (tail, with #2) | Low | 10.92 |
| 24 | S7 | Drop the pillow insert (repeats S1's pillow shot); knock cuts to the dupatta | 3.45 to 4.30 | 0.85 | R | Low to moderate: loses the "she hears it" sound bridge; the knock still carries over the dupatta | 11.77 |

### Moderate risk (emotional holds, pauses between approved beats)

| # | Scene | Cut | Scene time | Saves | Cost | Risk to story / emotion | Running |
|---|---|---|---|---|---|---|---|
| 25 | S4 | Cut shot 3 (print lifted); the print is first seen in the push (trim order) | 4.20 to 5.40 | 1.20 | R, M | Moderate: the lift from the box goes; piano rise must move to the new 4.20 | 12.97 |
| 26 | S2 | Black-screen guilty face before his inner voice 2.40 to 1.80 | 1.92 to 4.31 | 0.60 | R, M | Moderate: his guilt beat | 13.57 |
| 27 | S5 | Pause between "Kya banaun?" and ChatGPT's answer 0.87 to 0.47 (silence inside the approved file) | 6.89 to 7.76 | 0.40 | R, M | Moderate: a quicker answer, still natural | 13.97 |
| 28 | S7 | Pause between "Abhi... nahi..." and his gulp 1.21 to 0.81 (between beats) | 13.94 to 15.15 | 0.40 | R | Moderate | 14.37 |
| 29 | S7 | Caught face and look-up after "chhupa rahe ho?" 1.30 to 1.00 | 30.17 to 31.47 | 0.30 | R | Moderate: review-3 asked for the 0.40 look-up; keep that, cut the lead-in | 14.67 |
| 30 | S1 | Frozen hand at her door 2.60 to 2.00 | 38.52 to 41.12 | 0.60 | R, M | Moderate: his realisation | 15.27 |
| 31 | S7 | Her "Thank you" shot tail after "beta!" 0.96 to 0.66 | 37.19 to 38.15 | 0.30 | R | Moderate | 15.57 |
| 32 | S1 | Hold after her smile drops 0.80 to 0.60 (already cut from 1.30) | 36.72 to 37.52 | 0.20 | R, M | Moderate | 15.77 |
| 33 | S9 | Tighten the lead before the throat clear (panic and spoon) 2.90 to 2.60 | 1.10 to 2.60 | 0.30 | F | Moderate: comic timing of the silence | 16.07 |
| 34 | S11 | Close the two pauses inside the take ("...baaki hai..." 0.62 to 0.35; before "Aur follow" 0.46 to 0.30), silence only | file 3.45 to 4.07, 7.81 to 8.27 | 0.43 | F | Moderate: his approved delivery; Sourabh hears it | 16.50 |

### Sourabh decides

| # | Scene | Cut | Scene time | Saves | Cost | Risk to story / emotion | Running |
|---|---|---|---|---|---|---|---|
| 35 | S1 | Remove "Subah subah, sabse pehle." Splice from the gap after "kiya na!" (23.95 to 24.38) to the gap before Neha's "Pakka?" (26.35 to 26.69); shot `g` goes, `c` runs into `h` | 24.10 to 26.50 (shot `g` 24.22 to 26.52) | 2.30 | R, M | High: removes a whole approved line. Her lie still lands on "Haan... haan, kiya na!" and "Pakka?" still makes sense after it, but the lie loses its detail | 18.80 |
| 36 | S11 | Start the narrator's soft laugh 0.35 s earlier, over her laughing breath right after "lo!" (placement B only) | S9 22.50 | 0.35 | F | Moderate: two laughs touch; check it is not over "lo!" itself | 19.15 |

### Looked at, not candidates

- S1 hall cutaway `hc` (12.60 to 13.80 voice): removing it saves nothing, Neha's voice runs under it.
- S1 "Hello" shot (11.71 to 15.47 scene): the take is continuous from "Hello" into Neha (no silence of 0.25 s or more),
  so it is approved voice, not cuttable.
- S7 1.40 s concern hold (24.56 to 25.94: Sourabh asked for it), the HOLD 0.9 after "Mummy." (33.71 to 34.69), the 1.5 s
  recognition silence, the palm (HOLD 3.4), the grin (about 2 s, approved), the POV handover, the thumb.
- S4 shots 4 to 13 (photo, flashback, print back, contrast) and S5 shots 3, 5, 7 (camera): protected; S5 has no slack
  under ChatGPT anyway (its last word ends 0.18 s before the montage).

## 4. Recommended set

**Placement B (the real one): items 1 to 34 = 16.50 s saved -> 193.8 - 16.5 = 177.3 s (2:57.3).** Under 3:00 with
2.7 s of safety, no approved line touched. To reach the 2:55 target exactly Sourabh has to choose:
- add #35 "Subah subah" (2.30): **175.0 s (2:55.0)**; plus #36: **174.7 s (2:54.7)**; or
- keep "Subah subah" and accept 2:57.3 (2.7 s safety instead of 5).
175 is not reachable in B without the line or deeper cuts into protected beats.

**Placement A (as briefed, only if the overlap is accepted): items 1 to 24 = 11.77 s -> 186.1 - 11.8 = 174.3 s (2:54.3).**
Low-risk cuts only; "Subah subah" stays.

Order of work: S9 plan changes (#10, #33, #34, #36, and the B tail picture) go into S9's build; the J items are the
join's head/tail frames; the R items are one re-render pass per scene (S1, S3, S4, S5, S7; S2 only for #26), then one
music-chain pass from S1 forward, then the join. Measure the joined length after each scene; stop cutting at 175.
