# QA of rough-v1 (film 02) against the posted reel

Reviewer: independent QA (did not build this; read only). Inputs: `render/rough-v1.mp4` (1920x1080, 24 fps, 217.67 s,
v3 audio), `../everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4` (posted, 1080x1920, 30 fps, 140.77 s),
`audio/timeline-v3.json` (the timeline this render was built on; `audio/timeline.json` is already v4 with the S2 temple
trip), DIRECTOR-PLAN (every flagged cut's row read), EXPRESSION-ARC, DETAILS, reel-qa skill. No time box (Sourabh): every
cut sampled at start, middle and end; every emotional beat put side by side with the posted frame; sizes measured on
full-res frames with a 10 % grid; in-shot face changes stepped frame by frame; hands, phones and faces zoomed at full size;
every trim checked against `lines` and `sound_events`. Times are rough-v1 times unless marked "posted".

Labels used below: **[build]** = the render departs from the director plan or DETAILS/EXPRESSION-ARC (a fault to fix);
**[plan]** = the render does what the plan says, and I recommend changing the plan (needs the director's or Sourabh's
yes); **[hook]** = touches the locked hook (Sourabh's yes needed).

**QA score now: 5/10 (I agree with Sourabh).** The drawings are mostly good and several of her faces beat the posted
reel. What loses: the same events take 76 % longer than the posted reel with nothing new in the extra time, the S5
scold plays 37 s with no music, and the frames that carry the feeling (the photo with its card, the wishes in her hand,
her eyes on him, his reaction to "Kya gift diya?") are weaker than the posted ones. With the top 10 fixes I expect
8.5 to 9; without fix 1 (the trims) it cannot reach 8.5.

Posted scene times (hook 13.90 s + version B, from `video-v9b/PLAN.md` and `storyboard.md`): S1 13.90 to 33.07,
S2 33.07 to 47.31, S3 47.31 to 56.18, S4 56.18 to 68.18, S5 68.18 to 89.24, S6 89.24 to 103.24, S7 103.24 to 120.10,
S8 + end card 120.10 to 140.77.

A note on size: on full-res frames our characters fill about the same share of the frame height as the posted ones
(H5 about 56 % vs posted 55 %; S3-02 about 82 % vs 51 %; S5-16 about 70 % vs 69 %; S1-03 about 83 % vs 76 %; heads 100
to 130 px of 1080 vs 150 to 230 px of 1920). Because ours is 16:9, the same share is physically smaller on a phone held
sideways and larger on a laptop or TV. Size is therefore not the main gap. Pose, eyeline, expression and length are.

---

## 1. Scene by scene against the posted reel

| Scene | Posted | Ours | Ratio |
|---|---|---|---|
| Hook | 13.90 | 13.90 | 1.0 |
| S1 morning | 19.17 | 21.05 | 1.1 |
| S2 (posted: Ask Maps; ours: door + bell) | 14.24 | 13.50 (v4: 27.0) | 0.9 (v4: 1.9) |
| S3 the sweets | 8.87 | 19.00 | 2.1 |
| S4 the wishes | 12.00 | 22.00 | 1.8 |
| S5 the scold | 21.06 | 43.29 | 2.1 |
| S6 her room | 14.00 | 31.50 | 2.3 |
| S7 the voice note | 16.86 | 36.43 | 2.2 |
| S8 the clock (posted incl. 12 s end card) | 20.67 | 17.00 | 0.8 |
| **S1 to S7** | **106.2** | **186.8** | **1.76** |

The extra time is not new story: it is 4 to 7 s holds on one unchanging drawing (section 2; S4-04 and S6-06 are a
single drawing for their whole 4.5 s and 6 s, measured frame to frame). That is "sometimes it looks very lengthy".

**Hook (13.9 vs 13.9).** Posted: night kitchen, pendant lamp, dusk window; her face stops while still turned to the
arch; the frozen back view with the head bowed. Ours worse: daylight (known); H2 turns her back (known); in H5 her
head is upright, so the frozen beat reads as "standing" (EXPRESSION-ARC and posted: head bowed down) [build][hook].

**S1 (19.2 vs 21.1).** Posted: a full-frame calendar insert with a red heart and "Mummy", the twirl looking down at
him, his bored face front-on, the odd face, the purse ask, the falter, a two-shot. Ours better: the odd face (S1-05)
and the decision face (S1-08) are closer and stronger. Ours worse: S1-01 starts already wide with the calendar small at
the frame edge, although the plan says the shot starts on the calendar crop and pulls out 1.50 to 1.05 [build], so the
birthday is never seen; in the twirl (S1-03) she looks up and to the right, away from him (plan: "settling facing
screen left toward him") [build]; S1-04 is built as a high wide with his face turned up to the phone (plan: "Medium,
high angle"), so his carelessness does not read (posted: front-on, half-lidded, bored) [build]; S1-07 he smiles (known).

**S2 (14.2 vs 13.5).** Ours: the door beat and the bell. S2-02 her last look goes above him (eyes up and right; he is
lower right on the sofa) with a content smile (plan: "looks back over her shoulder at him, eyes lift, hopeful")
[build]. S2-03 and S2-04 are two near-identical views of him on the sofa, 5 s with nothing new [plan]. The bell is calm
and good. v4 adds Sourabh's approved temple trip (+13.5 s): fine as story, but every other scene must pay for it.

**S3 (8.9 vs 19.0).** Posted: two steps into the room, box held out, big smile, a cutaway to him laughing mid-line, his
wave-off, the box down, a 1.4 s hurt hold. Ours worse: S3-02 is one drawing for her whole 5.3 s line, standing in the
doorway with the box at her chest and a polite smile (plan: "box held out in both hands, happy") [build]; S3-05 holds
5.5 s [plan]. Ours better: S3-05's face (eyes on the box, inner brows up) is a stronger hurt than the posted wide;
S3-03's over-her-shoulder with his hand up is good staging.

**S4 (12.0 vs 22.0).** Posted: the cards on her phone in her hand, her smile, then an over-the-shoulder where her
phone shows the three wishes AND he laughs behind (one frame says "the phone wished her, her son did not"). Ours
better: S4-02 smile and S4-04 hurt-alone faces are bigger and stronger. Ours worse: S4-01 full-screen UI (known); S4-03's
phone shows blank white bars (plan: "her phone with the wishes") [build]; S4-04 and S4-05 hold 4.5 and 6 s.

**S5 (21.1 vs 43.3).** Posted: night call, his game, his angry face, a small cool back view after the shout, his hand
stopped on the mouse, the thali covered, her at his door with a tired kind face. Ours worse: **no music from 89.45 to
126.74 (37 s)**: the plan says the sad bed "never stops: it is ducked deep ... under the S5 call, under the 2.5 s after
the clang ... and it rises in the gaps", but the v3 audio fades it out at 89.45 ("the kitchen plays as the hook did") and
only brings it back on "Khaana rakh diya hai" [build, sound]; the posted reel also kept its sad cue here after a 1 s
hole. S5-05 to S5-09 replay the hook's own drawings (H2, H3a, H3b, H3c, H4: 9.2 s the viewer saw 90 s earlier), which is
the plan's choice [plan]; S5-12 (5 s) and S5-16 (6 s) are static; S5-16 her eyes look down and away from him (plan:
"looking screen right at him") [build]; S5-02 reuses H1 so it inherits H1's missing lip flap (known). Ours better: his
angry face (S5-04, flap present) is clearer than posted.

**S6 (14.0 vs 31.5).** Posted: switch, dark, her face lit by the phone, the lock screen with the class 2 photo holding
the crayon card "Happy Birthday Mummy", her thumb on his face with the card under it, dark. Ours better: her faces
(S6-03, S6-06) are closer and softer. Ours worse: the card is gone (plan: "holding his crayon card") [build], the clock is
cut off by the frame top, the thumb rests on his collar (plan: "on his small face") [build]; S6-06 is one drawing for
6 s and S6-07 a dark still for 7 s, so the photo beat drains away [plan lengths].

**S7 (16.9 vs 36.4).** Posted: winning, the voice note, he freezes (eyes wide, headphones pulled down, ELIMINATED behind
him unnoticed), three grey memories, the cover lifted, head in hands. Ours better: the full thali, the head-in-hands
close. Ours worse: S7-04 on "Kya gift diya?" is a neutral face with the mouth closed for 3 s (plan: one state, "the grin
stops, his eyes stop moving"; EXPRESSION-ARC adds "mouth slightly open"), so the film's turn has no visible moment
[build for the mouth, plan for more]; his forearm wears a long sleeve in S7-03 and S7-11 [build]; S7-11 to S7-13 hold
4.5, 4, 4 s.

**S8 (20.7 vs 17.0).** Ours: clock 11:05, the dark hall from his doorway with the box and gajra still on the table,
him in the doorway, the night wide. Quiet and good. S8-03 his eyes go to the floor (plan: "eyes screen left on her
door") [build].

---

## 2. Where it drags (3 s or more with nothing new), with exact trims

Every trim below names the span cut (picture AND the same span of the mix) and was checked against `lines` and
`sound_events` in `timeline-v3.json`: no line is touched; only three cues fall inside a cut span (listed). All trims are
[plan] length changes. After the trims the mix must be re-conformed (sound job) and Sourabh hears the full audio again
before picture work resumes.

| # | Cut | Now | New | Span removed | Cues inside / note |
|---|---|---|---|---|---|
| 1 | S1-08 her decision, one drawing | 3.50 | 2.30 | tail 33.75 to 34.95 | none |
| 2 | S2-01 | 3.00 | 2.50 | tail 37.45 to 37.95 | silk 36.85 stays |
| 3 | S2-03 him on the sofa (same as S2-04) | 2.50 | 0 | whole cut 40.45 to 42.95 | none |
| 4 | S2-04 | 2.50 | 2.00 | head 42.95 to 43.45 | door close 43.95 stays (0.5 s in) |
| 5 | S2-05 bell | 3.00 | 2.50 | tail 47.95 to 48.45 | ring 46.55 stays; its tail over the cut is shorter |
| 6 | S3-01 | 3.00 | 2.20 | head 48.45 to 49.25 | latch 49.35, step 50.05, his laugh 50.27 stay |
| 7 | S3-02 one drawing for the whole line | 6.00 | 6.00 split | none | split 2.5 her ("Lo beta, mandir ka prasad") / 1.5 him laughing on the call, not hearing / 2.0 her ("...bhi laayi hoon"), as posted |
| 8 | S3-03 | 3.00 | 2.30 | tail 59.75 to 60.45 | his line ends 59.51; this sits inside the light-to-sad crossfade (59.0 to 61.8): re-lay the crossfade |
| 9 | S3-05 | 5.50 | 3.00 | head 61.95 to 63.45, tail 66.45 to 67.45 | clock ticks 62.35, 63.35 go; ticks 64.35 to 66.35 and his far laugh 64.95 stay |
| 10 | S4-01 (being replaced, fix 4) | 4.00 | 3.00 | tail 70.45 to 71.45 | none |
| 11 | S4-02 smile | 3.50 | 2.50 | tail 73.95 to 74.95 | ticks 71.75 to 73.75 stay |
| 12 | S4-03 | 4.00 | 3.00 | head 74.95 to 75.95 | screen-off click 78.15 stays |
| 13 | S4-04 hurt, one drawing | 4.50 | 2.50 | tail 81.45 to 83.45 | none |
| 14 | S4-05 table, light turns, last 1.6 s frozen | 6.00 | 4.00 | tail 87.45 to 89.45 | re-time the sad bed's fade (or, better, do not fade it: fix 3) |
| 15 | S5-01 her back before the call | 3.00 | 2.00 | head 89.45 to 90.45 | ladle 90.65 stays (0.2 s in) |
| 16 | S5-05 | 4.50 | 4.20 | tail 102.70 to 103.00 | his line ends 102.42 |
| 17 | S5-06 hand on the spoon (H3a repeat) | 1.50 | 1.00 | head 103.00 to 103.50 | the silence after the shout is still about 1.3 s (102.42 to 102.70 plus 1.0) |
| 18 | S5-11 | 2.00 | 1.50 | tail 112.74 to 113.24 | beep 111.84, click 112.24 stay |
| 19 | S5-12 she cooks alone | 5.00 | 2.50 | head 113.24 to 114.24, tail 116.74 to 118.24 | steel 114.64 and spoon 116.54 stay |
| 20 | S5-13 cover | 3.00 | 1.50 | head 118.24 to 119.24, tail 120.74 to 121.24 | cover down 119.84 stays |
| 21 | S5-14 | 3.00 | 2.50 | tail 123.74 to 124.24 | plate 122.24, gunfire 121.64 and 123.04 stay |
| 22 | S5-15 him gaming (repeated by S5-16) | 2.50 | 0 | whole cut 124.24 to 126.74 | **bangles 124.74 move to S5-16's head**; the S5-15 plate plant is also seen in S7-01 |
| 23 | S5-16 | 6.00 | 5.00 | head 126.74 to 127.24, tail 132.24 to 132.74 | her line 127.60 to 131.48 stays; move the bed's entry with the new head |
| 24 | S6-02 | 3.00 | 2.00 | tail 137.24 to 138.24 | dog 135.84, scooter 136.24 stay |
| 25 | S6-03 | 4.00 | 3.50 | tail 141.74 to 142.24 | none |
| 26 | S6-05 | 5.00 | 4.50 | tail 150.74 to 151.24 | none |
| 27 | S6-06 one drawing, last 1.7 s frozen | 6.00 | 3.50 | tail 154.74 to 157.24 | none |
| 28 | S6-07 dark still | 7.00 | 3.50 | tail 160.74 to 164.24 | re-time the leitmotif fade to end on the new cut |
| 29 | S7-01 | 2.00 | 1.50 | tail 165.74 to 166.24 | **gunshot 165.84 goes** (five others stay) |
| 30 | S7-04 | 3.00 | 2.00 | tail 172.57 to 173.57 | "Kya gift diya?" 170.73 to 171.45 stays |
| 31 | S7-05 | 3.00 | 2.50 | tail 176.07 to 176.57 | headphones 174.37, hit 175.12, eliminated 175.52 stay |
| 32 | S7-09 | 2.00 | 1.50 | tail 184.67 to 185.17 | clang 183.37 stays |
| 33 | S7-10 | 3.00 | 2.00 | tail 187.17 to 188.17 | re-time the face-to-plate pan to end on the new cut |
| 34 | S7-11 | 4.50 | 3.50 | tail 191.67 to 192.67 | lift 188.97, clink 189.01 stay |
| 35 | S7-12 guilt face | 4.00 | 3.00 | tail 195.67 to 196.67 | none |
| 36 | S8-03 | 6.00 | 4.50 | tail 212.17 to 213.67 | narrator ends 209.37 |

Kept long on purpose (the big feelings): S5-10 (3.5, after the clang), S6-04 + S6-05 (8.5, the photo and the thumb),
S7-13 (4.0, head in hands), S8-04 (4.0, the last frame).

**Result (41.5 s out):** hook 13.90, S1 19.85, S2 9.50 (v3), S3 15.00, S4 15.00, S5 32.99, S6 23.50, S7 30.93, S8 15.50.
**Total 176.2 s with the v3 S2.** With v4's temple trip tightened (S2-06 2.0, S2-07 2.0, S2-08 2.0, S2-09 2.0, S2-05
2.5, S2-10 3.5 plus S2-01 2.5, S2-02 2.5, S2-04 2.0 = 21.0) the total is about 187.7 s. S1 to S7 goes from 1.76x to
1.38x the posted reel, and the extra time sits at the big holds, which is where a 16:9 film should spend it.

---

## 3. Frame-by-frame faults

Severity: C critical, M major, m minor. Known items appear only where something new was found.

| # | Time | Cut | Sev | Label | Fault | Exact fix |
|---|---|---|---|---|---|---|
| 1 | 142.3 to 146.2 | S6-04 | C | build | The lock screen photo is cropped to the boy's face: the crayon card "Happy Birthday Mummy" (plan: "holding his crayon card"; posted 97.0; the part 2 plant) is missing. "10:45" is cut off by the top of the frame for the whole shot; "Sunday" is cut at 146.2 | Rebuild as posted 97.0: the phone upright in the centre of the frame (her fingers on its edges, dark room soft behind), the whole photo inside the screen with the card, crayon lettering, sun and heart, the clock fully inside; push 1.00 to 1.10 toward the card (plan move) |
| 2 | 146.2 to 151.2 | S6-05 | M | build | The card band is blank white (no lettering). Her thumb lies across his collar, not his face (plan: "thumb comes to rest on his small face"). The hand is oversized for the phone (each finger about a quarter of the screen width). "10:45" clipped at the left edge at 151.2 | Same photo as fault 1 with the lettering; thumb arriving on his cheek (plan's 2 drawings: near, resting); phone about 1.4x bigger relative to the hand; clock inside the screen |
| 3 | 67.5 to 71.4 | S4-01 | M | plan | Besides the known full-screen UI: the blurred class 2 photo as wallpaper is the plan's choice, but the script (v8) keeps the photo hidden until S6, and even blurred it reads as a child's face, which spoils the S6 reveal. The app icon is a green circle with "W" (a WhatsApp look; rule: rebuild UI as our own) | Plain soft rose-lavender wallpaper as posted; our own initials avatars (N, K, L) in neutral colours |
| 4 | 75.0 to 78.9 | S4-03 | M | build | Her phone shows blank white bars (plan: "her phone with the wishes"), so the "wishes in her hand, son laughing behind" frame does not read. He laughs with his head thrown back (75.0, 77.0): DETAILS forbids that pose | The three wish cards readable on her phone. Him in the DETAILS S3/S4 pose (head level, right shoulder on the window frame, phone at his right ear, left hand in pocket) |
| 5 | 168.5; 188.2 to 192.6 | S7-03, S7-11 | M | build | His forearm wears a long navy sleeve with a yellow cuff at the wrist; the tee is short-sleeved (S7-05, S7-12, S7-13). Costume break | Bare forearm; the yellow sleeve edge only above the elbow |
| 6 | 170.6 to 173.6 | S7-04 | M | build + plan | On "Kya gift diya?" his face is neutral, mouth closed, unchanged for 3 s (frame-stepped: one drawing). EXPRESSION-ARC: "grin stops, eyes stop, mouth slightly open" (the mouth is the build fault). Posted 107.2 is much stronger: eyes wide, both hands pulling the headphones down | Build: mouth slightly open, eyes fixed. Recommended plan change: two states (the S7-02 grin freezes; 0.6 s later eyes widen, mouth opens a little, hands come up to the headphones) |
| 7 | 21.4 | S1-03 | M | build | Twirl eyeline: she looks up and to the right; he is in the left foreground (plan: "settling facing screen left toward him"). "Kaisi lag rahi hoon?" is said to the ceiling | Eyes left and down on him (posted 21.5); a feature edit on the same head |
| 8 | 23.3 to 24.7 | S1-04 | M | build | Built as a high wide (his head about 120 px of 1080, face turned up to the phone); plan: "Medium, high angle". His carelessness does not read | The plan's medium: his face about 250 to 300 px tall, half-lidded, eyes locked on the phone, earbud, flat mouth (posted 24.8 is the reference expression) |
| 9 | 39.2 | S2-02 | M | build | Eyes go up and right, above him (he is lower right); a content smile (two hard-swapped states, both looking up). EXPRESSION-ARC: eyes lift to him, brows softly up, mouth closed | Eyes down-right on him; brows softly up; mouth closed, no smile |
| 10 | 36.45 / 39.2 | S2-01 to S2-02 | m | build | Hand swap: from behind (S2-01) her LEFT hand is on the door, in S2-02 her RIGHT hand on the bolt. The bag hangs low at her side in S2-01, on her left forearm in S2-02; DETAILS: bag on her LEFT shoulder. No sandals at the door | Right hand on the door in both; bag on the left shoulder in both; feet into sandals in S2-01 (or the v4 S2-06 shows them on) |
| 11 | 122.7 | S5-14 | M | build | Plan: "set the covered plate on the desk by his LEFT elbow". The plate lands beyond the keyboard on the mouse side (his right, given the right hand on the mouse in S5-11), while S5-15, S7-01, S7-03, S7-05 show it left of the keyboard. Confirm against the RL camera; if it is his right side, it is a break | Redraw with the plate set by his left elbow, beside the glass |
| 12 | 129.7 | S5-16 | M | build | Her eyes look down and to the left, away from him (plan: "looking screen right at him"). Lip flap missing (known) | Eyes on him (posted 86.5); tired kind half-smile that does not quite smile |
| 13 | 10.2 | H5 | M | build, hook | Her head is upright. EXPRESSION-ARC H5: "head bowed DOWN so only a little of her lowered face shows". S5-10 (109.5) does bow, so hook and payoff disagree. The plan's wide framing matches the posted share of the frame and is fine | One bowed-head drawing used for both H5 and S5-10. H5 is in the locked hook: needs Sourabh's yes |
| 14 | 98.5 to 107.7 | S5-05 to S5-09 | M | plan | 9.2 s of the hook's own drawings replayed (H2, H3a, H3b, H3c, H4); with the H2 fix pending, S5-05 also turns her back | Keep release, fall and clang (that is the payoff), trim S5-06 (section 2), and make S5-10 the new bowed drawing so the payoff ends on a picture the hook did not show |
| 15 | 113.3 | S5-12 | m | build | Blue tube light, while S5-10 two seconds earlier has warm sun patches: a light jump inside the scene (part of the known night fix) | Every kitchen cut (H, S5-01 to S5-13) from KITCHEN-N |
| 16 | 62.0 to 67.4; 79.0 to 83.4 | S3-05, S4-04 | m | build | Pink cheek blush on sad faces (EXPRESSION check 6: no blush on sad beats) | Remove the cheek blush |
| 17 | 13.9 to 16.4 | S1-01 | M | build | The shot starts already wide with the calendar small at the frame edge (about 3 % of the width); the plan says it starts on the calendar crop and pulls out 1.50 to 1.05. The birthday is not seen | Start on the calendar crop (the heart and the date filling the frame), then the plan's pull and pan; posted 14 to 17 is the reference |
| 18 | 181.2 to 183.2 | S7-08 | m | plan | Held pose with the mouth open and still for the whole echo and 0.4 s after it ends (182.76). The plan chose held plates and "less grey" for this memory (so the colour is intended) | Optional: a closed-mouth held drawing from 182.8, or flap on the echo from the S5-04 mouth set |
| 19 | 135.3 to 138.2 | S6-02 | m | build | No phone by her hand (plan: "the phone by her hand"; DETAILS: charging on the bedside table); in S6-03 she suddenly holds it. S6-03 also has no wake moment (frame-stepped: no change in the glow; plan: "she wakes it") | Phone by her hand in S6-02; in S6-03 the glow comes up once |
| 20 | 164.3 / 95.3 | S7-01 vs S5-03 | m | build | The game image changes from a green field (S5) to grey mountains at dusk (S7) | One game image for the film |
| 21 | 168.5 | S7-03 | m | build | Voice note card has a green WhatsApp-like header (posted: our own indigo card); the finger taps the waveform, not the play button | Our own indigo card; fingertip on the play button |
| 22 | 210.7 | S8-03 | m | build | His eyes go to the floor at frame left (plan: "eyes screen left on her door") | Eyes on her door (left of centre in S8-02) |
| 23 | 54.4 | S3-02 | M | build | She stands in the doorway, box at her chest, polite smile (plan: "box held out in both hands, happy, eyes screen right to him"). Lip flap present | Redraw from posted 48.5: a step or two in, box held out toward him, open warm smile, eyes on him |

Checked and fine: two arms and two hands in every frame looked at; S3-04 box hands (thumbs inward, correct); S1-06
purse grip; S2-02 bolt grip; S5-11 mouse hand; S5-13 cover hands; S6-03 phone grip; S7-11 knob grip; S7-13 hands in
hair. In-shot face changes in S1-05, S1-08, S2-02 are clean hard swaps on a locked head (no double exposure);
S4-04, S6-06, S7-04 are a single drawing each. Lip flap present in S1-03, S3-02, S3-03, S5-04. Ornaments: none in H1,
S5, S6 (correct), full set in S1 to S4 (correct). The S7-11 thali matches DETAILS (two rotis, dal, sabzi, kheer, two
kaju katli, no steam). The box stays closed with its red string everywhere; box and gajra still on the table in S8-02
and S8-04. The hook spoon does not jump between H3c and H4 (frame-stepped 8.30 to 8.55). S6-06's phone light on her
face is in the plan.

---

## 4. Technical

- Format: 1920x1080, 24 fps, H.264, AAC 48 kHz stereo, 217.67 s = timeline-v3 picture end. OK.
- Black frames (blackdetect d=0.2): none. Flash frames (`flicker_scan.py`): 0 of 5224.
- Dropout scan: 3 suspects, frames 3944 to 3946 (164.33 to 164.42, S7-01): a muzzle-flash bloom on the monitor, by
  design. Pass.
- Freezes (freezedetect n=0.003 d=1.5): 87.75 to 89.38 (end of S4-05) and 155.58 to 157.25 (end of S6-06), the tails of
  long holds; the trims remove both.
- Loudness: integrated -14.1 LUFS (posted -14.1). Per scene: hook -12.1, S1 -13.0, S2 -13.5, S3 -13.4, S4 -15.5,
  S5 -12.2, S6 -17.1, S7 -15.1, S8 -13.0. OK.
- **True peak -0.8 dBTP, measured in the S7 segment (164.24 to 200.67); limit -1.0: fail.** Not located to a single
  cue. Fix: bus limiter ceiling -1.5 dBTP.
- Silence (silencedetect -45 dB, run alone): one stretch of 1 s or more, 4.99 to 7.33 in the hook, identical to the
  posted hook (4.99 to 7.35): designed. OK.
- Music gap: none of the music stems plays from 89.45 to 126.74 (37 s), against the plan's continuous bed (fix 3).
- Joins: all 76 cuts sampled at start, middle and end: no stream-copy freeze, no uncovered strip, no stray overlay.
  H6's white wash into H7 is clean.

### Say-see (lines)

| Time | Line (romanized) | On screen | Verdict |
|---|---|---|---|
| 13.90 | N: Aaj Sourabh ki Mummy ka birthday hai... aur Sourabh ko yaad hi nahi | wide hall, calendar small, pan to him | MATCH, the calendar does not read (fault 17) |
| 19.75 | M: Beta! Dekho na... kaisi lag rahi hoon? | twirl, flap | eyeline wrong (fault 7) |
| 22.75 | B: Haan haan... theek lag rahi ho | her settle, then him in a high wide | MATCH, face does not read (fault 8) |
| 28.85 | M: Beta, | she lifts the purse (no flap, known) | MATCH |
| 29.68 | M: mujhe mandir tak le... (from his earbud) | his close-up with the earbud | MATCH (good idea) |
| 51.75 | M: Lo beta, mandir ka prasad... kaju katli bhi laayi hoon | one drawing, flap, 5.3 s | MATCH, too long on one drawing |
| 57.65 | B: Mummy, baad mein! Rakh do wahin | OTS her, his hand up, flap | MATCH |
| 92.25 | M: Beta! Aaj kheer banaun ya gajar ka | kitchen call (H1 drawing, no flap, known) | MATCH |
| 95.24 | M: halwa? Aaj toh... | his game OTS | MATCH |
| 97.35 | B: Kya hai yaar Mummy! | his angry face, flap | MATCH |
| 98.65 | B: Subah se dimaag kha rahi ho! ... game chal raha hai! | her (H2 states) | MATCH |
| 127.60 | M: Khaana rakh diya hai, beta... jab time mile, kha lena | at his door, no flap (known), eyes away | eyeline wrong (fault 12) |
| 168.15 | Neha: Bhaiya! Mummy ko birthday wish kiya na? | phone insert | MATCH |
| 170.73 | Neha: Kya gift diya? | his neutral face | weak (fault 6) |
| 176.85 / 178.85 | echoes: kaisi lag rahi hoon / kaju katli bhi laayi hoon | grey memories (held, as planned) | MATCH |
| 181.29 | echo: dimaag kha rahi ho! | his angry face, held, mouth open | MATCH as planned (fault 18 optional) |
| 201.52 | N: Gyarah baj chuke hain... bas ek ghanta bacha hai | clock 11:05, dark hall, him | MATCH |

---

## 5. The top 10 fixes, ranked by impact (5 to 9)

1. **Cut the drag (edit + sound) [plan].** Apply section 2 exactly: 41.5 s out (217.7 to 176.2 s with the v3 S2; about
   187.7 s with the tightened v4 S2). Drop S2-03 and S5-15 (bangle cue to S5-16's head); split S3-02 into 2.5 / 1.5 (him
   laughing, not hearing) / 2.0. Re-conform the mix on the same spans: re-lay the light-to-sad crossfade in S3-03 and the
   leitmotif fade at the new end of S6-07; music crossfades at every cut, no jumps. Sourabh re-hears the whole audio
   before picture work resumes. Without this nothing else lifts the score.
2. **The photo (drawing + build) [build].** S6-04 and S6-05 rebuilt as posted 97.0 and 100.0 and as the plan says:
   the phone in frame, the whole class 2 photo with the crayon card "Happy Birthday Mummy" (sun, heart), the clock
   inside, thumb arriving on his cheek. This was the posted reel's strongest moment; ours shows a cropped face.
3. **Music under S5 (sound) [build: restores the plan].** Keep the sad bed running, ducked deep, from S4 through S5 as
   the plan says: deep under the call and the shout, a true 1 s hole after "abhi game chal raha hai!", back in over 3 s
   under the hand on the spoon, the hook's swell inside it on the fall, rising under S5-10 and S5-12, ducked under
   "Khaana rakh diya hai". Also bus ceiling -1.5 dBTP (the S7 peak fails).
4. **The wishes in her hand (drawing + build) [build].** Replace S4-01's full-screen UI with posted 62.5's composition:
   over her shoulder, her maroon phone in her hand with the three cards readable (cards at least 40 px tall in the 16:9
   frame), him laughing at the window behind in the DETAILS pose; the screen goes dark on the click (78.15) in the same
   shot. Plain wallpaper (no class 2 photo before S6), no green "W". This merges S4-01 and S4-03 into about 5 s.
5. **Eyes on the right person (drawing; feature edits on the same heads) [build].** S1-03 eyes down-left on him; S2-02
   eyes down-right on him, no smile; S5-16 eyes on him; S8-03 eyes on her door. Each of these lines is about looking at
   him, and the plan already says so.
6. **His reaction to "Kya gift diya?" (drawing) [build + plan].** S7-04: at least the EXPRESSION-ARC face (eyes fixed,
   mouth slightly open); recommended two states as posted 107.2 (grin freezes, then eyes widen, hands to the headphones).
   Without it the film has no turning moment.
7. **Poses and faces where the feeling is (drawing) [build].** S3-02 box held out toward him with an open smile (plan;
   posted 48.5); S1-04 the plan's medium on him with a readable careless face (about 250 to 300 px face); H5 and S5-10
   one bowed-head drawing (H5 needs Sourabh's yes, hook); S1-01 starts on the calendar crop as planned. Remove the cheek
   blush on S3-05 and S4-04.
8. **Payoff, not rerun (edit + build) [plan].** In S5 keep release, fall and clang from the hook, trim S5-06 to 1.0 s,
   and end on the new bowed S5-10 drawing (with the night kitchen, a picture the hook did not show).
9. **Continuity breaks (drawing) [build].** Long sleeve on his forearm in S7-03 and S7-11; plate by his left elbow in
   S5-14; DETAILS pose for him in S4-03; right hand on the door and bag on the left shoulder in S2-01/S2-02; phone by her
   hand in S6-02 and the wake glow in S6-03; one game image; own indigo voice note card.
10. **S4-01 wallpaper and the S6 reveal [plan].** If any lock screen shows before S6 (fix 4), it uses the plain
    wallpaper, so the S6 photo is a first sight as the script intends.

Who does what: drawing = 2, 4, 5, 6, 7, 9; build = 2, 4, 8, 10; sound = 1 (re-conform), 3; edit = 1, 8. The known items
(night kitchen, H1 eyeline, H2, S3-01 arm, S1 smiles, placeholders, lip flap on H1/S1-06/S5-16 and therefore S5-02,
S4-01 on her phone) still stand and come first where they touch the same cuts.

---

## 6. Every emotional beat: is the posted frame stronger?

Pairs built frame by frame (posted beside ours) at the times listed. Sizes are not the issue (see the note at the top);
the copy instructions are about pose, eyeline, expression, light and what shares the frame.

| Beat | Ours | Posted | Stronger | What to copy for ours |
|---|---|---|---|---|
| Hook: her call | 1.4 H1 | 1.3 | Posted (light) | Night: pendant lamp, dusk window, warm lamplight on her face (known fix) |
| Hook: her face stops | 3.6 H2 | 3.6 | **Posted** | Her face stays turned to the arch, smile drops, mouth stopped slightly open, brows a little up; no turn away (known) |
| Hook: frozen after the clang | 10.2 H5 | 10.0 | **Posted** | Head bowed down, arms hanging, the dark window in front of her; our framing can stay [hook] |
| S1: twirl | 21.4 S1-03 | 21.5 | **Posted** | Eyes left and down on him, the shy pleased smile; keep our OTS composition, change only the eyes |
| S1: his "theek lag rahi ho" | 24.0 S1-04 | 24.8 | **Posted** | His face front-on to the camera: half-lidded, eyes on the phone in both hands, earbud, flat mouth |
| S1: odd face | 27.6 S1-05 | 27.5 | Ours | Keep |
| S1: "mandir tak le..." | 29.0 S1-06 | 29.3 | Posted (slightly) | Her hopeful look clearly on him while she lifts the purse; ours may keep the two-shot |
| S1: falter / decides | 33.2, 34.5 S1-08 | 30.9, 32.0 | Ours | Keep (2.3 s) |
| S2: last look at him | 39.2 S2-02 | (Ask Maps) | n/a | Fix the eyeline (fault 9) |
| S3: "Lo beta" | 54.4 S3-02 | 48.5 | **Posted** | A step or two into the room, box held out toward him, open happy smile, bag on her shoulder |
| S3: "baad mein" | 59.0 S3-03 | 53.3 | Posted (slightly) | His careless face toward camera while he waves her off; our OTS staging is good, his face is small and side-on |
| S3: hurt hold | 64.7 S3-05 | 55.6 | Ours (face) | Keep, no blush, 3.0 s |
| S4: smile at the wishes | 73.2 S4-02 | 60.2 | Ours | Keep |
| S4: wishes vs son | 77.0 S4-03 | 62.5 | **Posted** | Her phone large at lower left with the three wishes readable, him laughing at the window behind, the screen going dark in the same shot |
| S4: hurt alone | 81.2 S4-04 | (none) | Ours | Keep, no blush, 2.5 s |
| S4: box and gajra, evening | 87.0 S4-05 | 66.5 | Equal | Keep, 4.0 s |
| S5: the call | 93.8 S5-02 | 69.2 | Posted (light) | Night kitchen (known) |
| S5: his shout | 98.0 S5-04 | 74.5 | Ours | Keep |
| S5: after the scold | 109.5 S5-10 | 79.8 | **Posted** (light, music) | Night kitchen with the dark window in front of her, cool grade, and the sad cue under it (fix 3); our bowed pose is right |
| S5: "Khaana rakh diya" | 129.7 S5-16 | 86.5 | **Posted** | Eyes open on him, tired kind half-smile that does not quite smile, hand on the door frame |
| S6: face with the phone | 140.2 S6-03 | 94.8 | Ours | Keep (add the wake glow) |
| S6: the photo | 144.2 S6-04 | 97.0 | **Posted** | The phone in frame with the whole photo and the crayon card, clock inside |
| S6: her thumb | 148.7 S6-05 | 100.0 | **Posted** | Thumb on his cheek, the card's lettering visible under it, phone at a natural size in her hand |
| S6: after | 154.2 S6-06 | 102.2 | Ours | Keep, 3.5 s |
| S7: his shock | 172.0 S7-04 | 107.2 | **Posted** | Eyes wide, mouth slightly open, hands pulling the headphones down, ELIMINATED behind him unnoticed |
| S7: the cover lifted | 190.4 S7-11 | 115.3 | Equal (ours richer) | Keep, bare forearm |
| S7: head in hands | 198.7 S7-13 | 118.0 | Ours (face) | Keep |
| S8: the end | 210.7 S8-03 | 124.5 | Equal | Keep; eyes on her door |

Posted clearly stronger at 11 beats (bold) and slightly at 4; ours stronger at 9; equal at 3. Our wins are her close
faces and his angry and guilty faces; the posted reel wins wherever one frame holds the two of them, or her and the
object, in a readable relation (her eyes on him in the twirl, the wishes vs the son, the card under her thumb, his
freeze). Copy those compositions and keep our close faces: that combination is what beats the posted reel.

---

## What is genuinely good (do not break it)

- Mummy's close faces: S1-05 odd face, S1-08 decision, S3-05 hurt, S4-02 smile, S4-04 hurt, S6-03 and S6-06 soft
  sadness. All stronger than the posted ones and on model.
- His angry face (S5-04), the head in hands (S7-13), the full thali (S7-11), the night hall with the box and gajra still
  on the table (S8-02, S8-04).
- Real-life details: no ornaments in the kitchen and in bed, ornaments on when she goes out, barefoot indoors, the closed
  white box with the red string everywhere, her pink saree on the chair in her room at night, clock 11:05.
- The earbud close-up carrying "mujhe mandir tak le..." from inside his ear (S1-07) is a better idea than the posted one.
- Sound: loudness on target, no broken silences, the temple bell carrying over the cut.
