# Scene 3, beat 3B (the old voice message at night): three options for more depth

Director, 2026-11-17, for Sourabh's pick. Plan only, nothing drawn. Today's 3B (slideshow v1, 8.0 to 14.0 s, 6 s):
S3-03 floor wide 2.5 s (laugh + "Sun... na, mai-"), S3-04 screen insert 1.7 s (the stop), S3-05 head back 1.8 s.

## Why it feels thin now (what every option fixes)

1. **We never see his face while she talks.** In S3-03 his face is about 15% of the frame width, lit from below; the
   feeling cannot read on a phone. Our face benchmark for an emotional beat is 40 to 50%.
2. **No time after the stop.** The silence after he stops her is the beat, and it lasts 1.4 s before the phone hits
   the floor; S3-05 then holds 1.8 s and dissolves out with 1.37 s clean (under our 1.5 s rule).
3. **0.85 s of her words.** Too little to remember her by.

All three options add ONE close face frame, **S3-03c** (below), and give S3-05 a 3.5 s or longer hold. All keep him
strong: dry face with glossy lower lids, no tear, no open mouth. 3E (the cry under the blanket) must stay the scene's
peak, so 3B stays held in.

**S3-03c (NEW, needed by every option):** the S3-03 pose, a crop of S3-03 redrawn sharp (never a fresh drawing):
close, camera a little below his chin level; his face about 45% of the frame width, faces in the upper third; the
phone's top edge at the bottom of frame, its cool glow on his chin and cheeks from below; behind his head the warm
desk lamp as a soft blur at picture LEFT, the blue bedsheet edge at picture RIGHT (same sides as S3-03); gold eye =
his right eye = picture left. Face (reel-expression, Holding back hurt, 2): inner brow ends up and together, eyes
open and fixed down on the screen, lower lids full and glossy, iris shining, lips pressed, chin pushed up a little,
jaw still; "eyes glossy, no tear on the cheeks, no wet streaks". Never heavy lids (reads sleepy).

## Room at night (shared by all three)

Kept: room air -47, far crickets -48 (dB vs speech). Added, only in the silence after the stop, never on her words
and never in the first second after the stop: **one far dog** (two barks, far left), **one far two-wheeler** on the
main road (left to right, very faint, about -40), **his breath** (close, one long breath out as his head goes back),
cloth as the phone goes down.

Not used, and why: **fan** (the blades are drawn still in every night frame, a fan sound would need them spinning,
and a mid-November Bengaluru night is cool); **fridge** (a steady hum, our rule bans hum beds); **clock tick** (no
clock is drawn, and a tick is a repeating machine).

**The phone vs the room:** her voice through the small speaker (380 to 3800 Hz, a little grit), a touch roomier on
the wide, drier and 1.5 dB nearer on the close. The stop is DEAD: no tail, no fade. The room does not change at the
stop (it was always there; the ear finds it only now); 0.5 s later the crickets lift 2 dB over 1.5 s: the room comes
forward when she is gone. No music under 3B in the master; if Edits adds music later, it drops out on the stop.

---

## Option A: "Let her talk" (time; the camera stays on him)  RECOMMENDED

The message plays longer, and we watch his face while it plays. He stops it himself (we hear it on his face), then
the insert shows what is left: the dot frozen at 40%, the rest of her sentence he will never hear.

| # | Shot | Time (scene clock) | Camera | What we see, what he does | Face | Join in |
|---|---|---|---|---|---|---|
| 1 | S3-03 (reused) | 8.00 to 10.00, 2.0 s | floor wide, push 1.00 to 1.06 | he sits on the floor against the bed, phone at his chest; her laugh starts 8.56 | (small) | DISSOLVE 0.7 s from the plate (as now) |
| 2 | **S3-03c (NEW)** | 10.00 to 14.00, 4.0 s | close, very slow push 1.00 to 1.10 (2.5%/s) | her words begin on the cut: "Sun na... main aaj na, soch rahi th-"; at 12.4 his thumb stops it (the tap, heard; the thumb is out of frame); he does not move; one slow blink at 13.2 | holding back hurt, 2 | soft cut 8 fr, on the laugh's breath (same moment, size x3) |
| 3 | S3-04 (reused) | 14.00 to 15.80, 1.8 s | his eye line, push 1.03 to 1.08 | the stopped bubble: play icon, dot frozen at 40%, his thumb still on it | (hands) | soft cut 6 fr: his eyes, then what he sees |
| 4 | S3-05 (reused) | 15.80 to 19.60, 3.8 s | the floor wide again, push 1.03 to 1.10 | the phone onto the tiles 15.85, his head back 16.2; a thin cool glow at the phone's edges on the tiles dies at 17.6 (screen times out, motion layer); a blink at 18.4 | glossy, still | 4-fr cut, fully in on the phone's knock |

Out: DISSOLVE 0.7 s to the stall at 19.6 (3.45 s clean before it).

**Sound (11.6 s):** her message 8.56 to 12.4 (the laugh, then 2.3 s of words instead of 0.85 s; take 1
`audio/S3/takes/msg-1.mp3` already says "sun na, main aaj na soch rahi thi": cut inside "thi"; 0 credits). After the
stop: 1.0 s of bed only on his face, crickets lift, the knock of the phone on the tiles 15.85, his long breath out
16.3, the far dog 17.0 (two barks), the far two-wheeler 18.0 to 19.2, the stall street pre-laps 4 frames before the
dissolve.

**Why it gives depth:** the viewer finally watches HIM listen to her. Her "main aaj na soch rahi thi" is a thought
that will never be finished; he chooses to end it. The silence that follows, with the room coming forward and the
screen light dying beside him, is loneliness at rest. It answers Sourabh's "more audio" with more of HER, not with
noise.

**Cost:** 1 new frame (S3-03c). 3B 6.0 s to 11.6 s: **+5.6 s (scene 40 to 45.6 s)**. Changes: one more join, no
swaps: 17 in 45.6 s = one per 2.68 s (limit 2.5, now under it). Voice: 0 credits. Rebuild: re-clock
`audio/S3/timing.json` after 3B (+5.6 s) and rerun `mix_s3.py`; slideshow shot table shifts.

---

## Option B: "He plays it again" (action; his hand gives him away)

He stops it, sits in the silence, his thumb lifts and hovers over play, and he presses it again. The same laugh,
exactly the same (a recording never changes), and this time he lets it run further before he stops it for good.

| # | Shot | Time | Camera | What we see, what he does | Face | Join in |
|---|---|---|---|---|---|---|
| 1 | S3-03 (reused) | 8.00 to 10.50, 2.5 s | floor wide, push 1.00 to 1.06 | as now: laugh 8.56, "Sun... na, mai-" | (small) | DISSOLVE 0.7 s (as now) |
| 2 | S3-04, then **S3-04h (NEW)**, then S3-04 | 10.50 to 15.30, 4.8 s | his eye line, push 1.03 to 1.10 | tap 10.9, voice dead; 1.5 s frozen dot in silence; 12.4 the thumb lifts (registered 6-fr swap to S3-04h: the same frame, only the right thumb about 1 cm above the play button, its shadow on the glass); it hovers 1.5 s; 13.9 it presses (swap back to S3-04); the screen layer plays: the SAME laugh from 14.0 | (hands) | soft cut 6 fr (as now) |
| 3 | **S3-03c (NEW)** | 15.30 to 19.00, 3.7 s | close, very slow push 1.00 to 1.10 | the laugh ends, the words go further: "Sun na... main aaj na, soch rahi th-"; tap at 17.8 (heard), dead; he holds | holding back hurt, 2 | soft cut 8 fr mid-laugh |
| 4 | S3-05 (reused) | 19.00 to 22.50, 3.5 s | floor wide, push 1.03 to 1.10 | phone onto the tiles 19.05, head back 19.4, the glow at the phone's edges dies 20.8 | glossy, still | 4-fr cut on the knock |

**Sound (14.5 s):** the first play as now; 1.5 s of bed only after the first stop, the far dog at 11.6 inside it;
no sound for the hover (nothing, that is the point); the press is a soft tap; the second play is sample-identical to
the first and goes 1.4 s further; the second stop dead; then as A (knock, breath, far two-wheeler). 0 credits.

**Why it gives depth:** behaviour, not a face, tells us he cannot let go: he knows it hurts and goes back for more.
The hover is the scene's best insert (hands carry it, as in Scene 1). The second, longer play says he wants her
voice even while it hurts. Stopping it again is his strength. Risk: two plays plus 3E's memory line make three of
her voices in 30 s; the beat may read as "he is stuck" rather than "he is healing slowly".

**Cost:** 2 new frames (S3-03c, S3-04h). 3B 6.0 s to 14.5 s: **+8.5 s (scene 40 to 48.5 s)**. Changes: one more
join, two swaps: 19 in 48.5 s = one per 2.55 s (just inside). 0 credits.

---

## Option C: "An older message" (meaning; it echoes Mother)

He does not replay the last one: he scrolls back up the chat, far back, to an old everyday message, and plays it. Her
warm voice asks the thing his mother asked him that afternoon.

| # | Shot | Time | Camera | What we see, what he does | Face | Join in |
|---|---|---|---|---|---|---|
| 1 | S3-03 (reused) | 8.00 to 10.40, 2.4 s | floor wide, push 1.00 to 1.06 | he scrolls; the cool glow on his face flickers softly as bubbles pass (light layer); no voice | (small) | DISSOLVE 0.7 s (as now) |
| 2 | **S3-04s (NEW)** | 10.40 to 12.80, 2.4 s | his eye line, push 1.03 to 1.08 | edit of S3-04: his right thumb resting mid-screen; the screen is a LAYER (our design, no text, no names, no faces): a long column of dusty-rose voice bubbles of different lengths scrolls up under his thumb, with two small photo squares (a tea glass on a wet ledge; a rainy window; no people), slows, settles; the bubble under his thumb lights (tap) at 12.3 | (hands) | soft cut 6 fr |
| 3 | **S3-03c (NEW)** | 12.80 to 16.80, 4.0 s | close, very slow push 1.00 to 1.10 | her voice, warm, a little teasing: "Khaana khaaya? ... Pehle kha le, phir-" tap at 15.0 (heard), dead; he holds 1.8 s | holding back hurt, 2 | soft cut 8 fr |
| 4 | S3-05 (reused) | 16.80 to 20.60, 3.8 s | floor wide | as A | glossy, still | 4-fr cut on the knock |

**Sound (12.6 s):** the scroll is silent (phones do not tick); crickets and the far dog under the scroll; her line
from 12.4 to 15.0; then as A. NEW voice take (GIRL, Srishti J): about 45 characters, 3 takes, about 150 credits.
Replaces today's "Sun... na, mai-" fragment.

**Why it gives depth:** the strongest meaning of the three. "Kha le" from her answers Mother's "Thoda kha le beta"
eight seconds earlier: the one who used to ask is gone, the one who still asks is in the next room, and he answered
her flatly. The long column of bubbles shows how much they talked without a word of plot. Risks: the echo can feel
written; the photo squares edge toward backstory; a new take and a new screen design add work.

**Cost:** 2 new frames (S3-03c, S3-04s) plus a screen layer design. 3B 6.0 s to 12.6 s: **+6.6 s (scene 40 to
46.6 s)**. Changes: one more join: 17 in 46.6 s = one per 2.74 s. About 150 voice credits.

---

## Recommendation: Option A

It fixes the real fault (his face during her voice) with ONE new frame, adds the most of HER (2.3 s of words, a
thought left unfinished) at zero credits, and keeps the held-frame grammar that works for our emotional beats. It
stays quieter than 3E, so the cry later in the scene is still the peak. B is the richer behaviour but costs +8.5 s
and a third voice of hers in 30 s; C is the cleverest but the echo risks feeling written. If, after seeing A, Sourabh
wants one gesture, B's thumb hover drops into A as one more insert (+2.5 s, frame S3-04h).

Push back on the brief's sound ideas: the fan, the fridge and the clock all fail our rules here (above); the night
gets crickets, one far dog, one far two-wheeler and his breath, placed only in the silence after the stop.

## DECISION (Sourabh, 2026-11-17): Option A, "Let her talk".
