# POSTED 2026-12-22 as a TRIAL about 10:10 IST (film-r6, cover push-A). Next steps: top of `docs/STATE.md`. Media: `media.py pull projects/reel16-kitne-aaye`. Everything below is history.

# UPDATE 2026-12-22, 00:42, eighth session (wins over everything below). START HERE on "resume"
**His word: show him NOTHING in the middle; the next thing he sees is the full film, picture and sound.** The orchestrator accepts pictures and scenes until then. All decisions: end of `DECISIONS-S6-S8.md`.
| Part | State | File |
|---|---|---|
| Hook, the push | DONE, accepted | `video/hook-push/hook-push-v1-alone.mp4` |
| Scene 3, scene 6 bed | DONE | `video/s3r3/`, `video/s6bed-r3/` |
| Scene 4 | pictures accepted, `s4-build` renders (`BUILD-S4-R5-BRIEF.md`) | `video/s4r5/REPORT.md` |
| Scene 5 with the push | sound and pictures accepted, `s5-build` renders (`BUILD-S5-R3-BRIEF.md`) | `video/s5r3/S5-r4.mp4` (r3 plus two small changes) |
| Whole film r4 | `film-join` prepares and waits (`JOIN-FILM-R4-BRIEF.md`) | `video/film/REPORT-r4.md` |
| **Film r5** | **APPROVED by him** ("looks okay"); rated 7.75 blind, 7.4 visual, 7.0 sound | `video/film/film-r5.mp4` |
| **Film r6** | **FINAL MASTER, his word 2026-12-22** ("this is final"). Use unchanged. Next: cover, caption (helpline 14416 in it; call it once before), trial post, then media push and cleanup | `video/film/film-r6.mp4` |
| (done on r4) | technical check and blind viewers AT THE SAME TIME (`QA-FILM-TECH-R4-BRIEF.md`, `QA-FILM-BLIND-R4-BRIEF.md`), fix what is a must, then OPEN the film for him | `qa/TECH-FILM-R4.md`, `qa/blind-film-r4/RESULT.md` |
`scripts/codex_image.py` is repaired (Codex refused calls because of "read no files").

# UPDATE 2026-12-22, 00:05, end of the seventh session 
**In short:** the old hook is out; the film gets a new hook (the push), a new middle in the Mummy scene, "entrance" three times, and the push also in scene 5. Words and most sounds are approved by him. The pictures and videos were being made by agents when the session closed. Every decision in order: the "seventh session" entries at the end of `DECISIONS-S6-S8.md` (the last ones win).
## 1. First thing: look at the four agents (herdr workspace w7, they go on without the orchestrator)
`herdr agent list`. An agent that shows "done" may still have an image job waiting (limit: 90 image calls an hour, all agents together). Finished = its report file exists.
| Agent | Makes | Finished when | Then |
|---|---|---|---|
| `hook-art` | S0-push-2p (push picture with the plate standing still) | `board/FRAMES-HOOK-PUSH-FINAL.md` has "# r5p" | `push-build` needs it; close the pane |
| `push-build` | hook as video | `video/hook-push/REPORT.md` | look at the strip, then OPEN `hook-push-v1.mp4` for him: the first thing he waits for |
| `s4-art` | at most 7 new faces, Mummy scene | `board/FRAMES-S4-KUCHNAHI.md`, row `board/preview/s4-kuchnahi.png` | hands and faces checked by a fresh viewer, then show him the row |
| `s36-build` | DONE, agent closed | `video/s3r3/REPORT.md` | ready for the join, nobody has watched it with sound |
| scene 5 | plan APPROVED by Sourabh 2026-12-22. `s5-art` draws 5 pictures (`ART-S5-PUSH-BRIEF.md`), `s5-sound` mixes (`AUDIO-S5-PUSH-BRIEF.md`) | `board/FRAMES-S5-PUSH.md`; `sound/s5-r4/REPORT.md` | open the sound for him, show the row, then build |
If an agent is gone: its brief (table 2) starts it again; drafts are in `board/work-hook-push/`, `board/work-s4k/`, `video/hook-push/work/`.
## 2. State
| Part | His word | File | Brief |
|---|---|---|---|
| Words of the whole film | approved | `DECISIONS-S6-S8.md` | `script/script-v16.txt` is NOT written yet |
| Hook "the push": pictures | approved in chat (1, 2, 5 posted in Studio; 2c, 4, 6 are small repairs I accepted, still "to review" there) | `board/frames/S0-push-*`, row `board/preview/hook-push-final-r5.png` | `BUILD-HOOK-PUSH-BRIEF.md` |
| Hook sound, 5.1 s, then "100 din pehle" from film second 4.60 | approved by ear | `sound/hook-push/hook-push-r7*.wav`, `cues-r7.json` | |
| Scene 2 | unchanged ("Aur, taiyaari kaisi chal rahi hai?") | as in film-r3 | |
| Scene 3, "agar entrance mein fail ho gaya toh?" (14.20 s, +0.60) | words approved, mix not heard by him | `sound/s3-r3/` | `BUILD-S3-S6-R3-BRIEF.md` |
| Scene 4, he stops himself (23.20 s, +6.37) | sound LOCKED by ear | `sound/s4-r8/` | `ART-S4-KUCHNAHI-BRIEF.md` (CHANGE block wins), table `board/S4-KUCHNAHI-TABLE.md` |
| Scene 5, push + bat | push in scene 5 told to him, no objection; plan open | present scene `video/s5r2/`; its music must be rebuilt with `sound/s4-r8/stems/music-for-s5.wav`, room bed 6.37 s later | `DIRECTOR-S5-PUSH-BRIEF.md` |
| Scene 6 bed, "Entrance hi toh hai. Subah baat karta hoon." | words approved, mix not heard | `sound/s6-r6/` (also a natural end of the last piano note) | `BUILD-S3-S6-R3-BRIEF.md` |
| The ending (door, shock, knees) | approved last session, untouched | `video/film/film-r3.mp4` | |
## 3. Order of work left
1. Hook video to him. 2. Mummy pictures to him, then build scene 4. 3. Scene 5: plan to him, pictures (at most 5), sound, build. 4. Join the whole film (about 2:18 plus what scene 5 adds), without the old hook, no frame of its phone. 5. `script-v16.txt`. 6. Technical check and fresh blind viewers on the whole film. 7. He watches it all. 8. Then only when he opens it: cover, caption, posting as a trial (call 14416 once before; ask once more about the counsellor read). His Claude Doc of the script is still on v8.
One render at a time (16 GB RAM).
## 4. How he works, learned today
- OPEN every sound, picture and video on his screen myself (QuickTime, Preview): "You've never opened it." A link is not enough. Copies for his ear: `sound/for-sourabh/`.
- The hook must hurt (his words: hard, hurt, painful), not amuse. Rejected: falling ball, door, alarm, funny cricket.
- Force of the push: "not too much". He is angry, frustrated, depressed, not violent. My first strong version looked "like he's trying to kill".
- A hand he sees as wrong is wrong: two agents and I had passed it. Fresh checkers look at every hand enlarged before he sees a picture. Rough sheets of six have bad hands: say so.
- Mummy never cuts him off; the fight is inside him.
- Caption: no claim that most suicides come from entrance exams. NCRB 2024: 14,488 students, about 40 a day, all causes.
- An agent at a permission question: never answer for him; it stops by itself after 2 minutes, then tell the agent another way. Briefs must say "no rm".
- Before naming an output file in a brief, check that the name is free.

# UPDATE 2026-12-21, end of the sixth session (wins over everything below). START HERE on "resume"
**The whole film is built: `video/film/film-r3.mp4`, 2:10.2, hook to the last picture** (r3 = r2 with the fall in 7 frames; opened for him at the end of the session, no word on r3 yet; on r2: "Everything looks very better now"). Script as built: `script/script-v15.txt`. Decisions in order: `DECISIONS-S6-S8.md`.
## Next session, WITH him, in his words: "work on few more things, like improvement on the hook, what to do for the hook, because the hook is not making any sense", then "all the fine tunings, improvement, everything"
1. **The hook first.** Ready on paper: `director/HOOK-OPTIONS.md` (A keep, B "3 mahine pehle", C start on the 82, D another morning at the same door) and the blind test `qa/hook-test/RESULT.md`. The hard fact: "100 din pehle" is false by the film's own count (Papa: "Sau din hi toh hain" to the entrance, and the boy dies before it), so whose result comes? B did not cure the confusion (5 of 8 stumble); C had no date trouble and the same scores; D joins best with the end and starts weakest. **New since that paper:** the end now has "Ek over, mere saath?", the knees, black and white and the theme of scene 1, so D and C may be stronger and the hook less needed; think again before showing options. He judged the hook himself: start from his reason.
2. **Fine tuning, his notes first.** Known weak spots: `qa/TECH-FILM-R2.md` (first two: the pull back at 2:02 is too fast and needs about 0.7 s more silence before the knees; the last piano note fades unnaturally, `build_s6_r5.py` line 55), `video/film/REPORT-r2.md`, `-r3.md`, `qa/blind-film-r1/RESULT.md` (7.75 of 10 on r1, before the new door line and the last picture; the drag is 0:31 to 0:50). **The 51 sheet is NOT held longer: he said no, never again.**
3. New blind viewers on the film with the new ending: not done.
4. Then the parked work: cover and caption drafts in `cover/` (my pick A, caption 1 with 14416), only when he opens it. Call 14416 once before posting. The counsellor read: told, not decided, ask once more before posting.
5. His Claude Doc of the script is still on v8: bring it to v15 when the hook is settled.
## Files of the ending
| Part | Film time | File |
|---|---|---|
| Hook to scene 5 | 0 to 96.20 | `video/join/hook-to-s5-r3.mp4` |
| 6, the bat | 96.20 | `video/s6bed-r2/S6-1-r2.mp4` |
| The door, "Ek over, mere saath?" | 106.20 | `video/s6door-r5/S6-3-r5.mp4` |
| His face | 112.00 | `video/s6face-r3/S6-4a-r3.mp4` |
| The ball | 116.00 | `video/s6floor/S6-5-r3.mp4` |
| The last face | 118.60 | `video/s6last/S6-4b-r3.mp4` |
| Black and white, the knees | 121.20 | `video/s6end/S6-6-r2.mp4` |
| Sound of the end | from 96.20 | `sound/s6/s6-r5.wav`, `cues-s6-r5.json`; whole film `video/film/film-r2.wav` (-14.2 LUFS) |
Other takes ready: `papa-exam-3` (slower "Exam hi toh hai. Subah baat karta hoon."), `papa-over-3` (shyer door line).
Studio: his yes in chat covered the first five shock faces only; the stills of scenes 6 and the end stand on "to review" there although he has okayed the film.
All agents closed at the end of the session.

# UPDATE 2026-12-21, end of the fifth session (wins over everything below). START HERE on "resume"
**The film now ENDS at the boy's door in the morning, on Papa's shock, then black.** Script `script/script-v14.txt`; every decision of the day, in order, the last ones win: `DECISIONS-S6-S8.md`. Film about 2:05.
## State
| Part | State | File |
|---|---|---|
| Hook to scene 5 | built, 96.20 s; the head of scene 4 is 0.67 s shorter than the version he okayed (he has not played this one) | `video/join/hook-to-s5-r3.mp4`, join `join-r3.sh` |
| Scene 6 words | his own, approved: "Yeh kisne utaara?" / "Usne khud de diya." / "Khud?" / "Main baat karta hoon. Exam hi toh hai." / "So gaya. Subah." | script v14 |
| Scene 6 sheets | `S6-papa`, `S6-mummy-sister`, `S6-places` approved in chat and in Studio | `board/frames/` |
| Scene 6 and morning stills (36) | DRAWN, in Studio "to review"; I saw only the small sheets, no fresh checker yet. Weak spots are listed first in the reports | `board/preview/s6a-sheet.png`, `s6b-sheet.png`; `board/FRAMES-S6-1.md`, `board/FRAMES-S6-2.md` |
| The last scene | plan accepted by me: four pictures, 12.7 s + 1 s black. **He does not fall, only the ball falls. Sourabh was told, his yes is OPEN** (he once asked for a fall; variant F is in the plan) | `director/PLAN-DOOR.md` |
| Sound of the ending | `shock-A` chosen by me on his word ("choose wisely"): no voice after his line, only the ball. MIXED, 28.10 s, nobody has heard it: play `film-end-listen.wav` (cut at 20.00). Doubt: the sleeping breath at 4.82 after "Khud?" may seem to be Papa's: take it out if so. Join with `join_s6.py`, not a plain join | `sound/s6/s6-r1.wav`, `REPORT-MIX.md`, `cues-s6.json` |
| Blind tests (AI readers, text only) | ending at the door with a "Beta" cry: 8 of 8 say he took his own life (70 to 96 %), 9/10. The SHOCK version without a cry is NOT tested | `qa/cause-test-v11` to `-v15` |
## Next session, in this order
1. Look at the scene 6 stills (small copies), one fresh continuity check, then his yes in Studio.
2. **`ART-DOOR-REFS-BRIEF.md`: Papa's shock faces.** The gate of the whole ending: strangers must say loss or horror, not surprise. His yes, then the stills of S6-4 and S6-5.
3. His ear on the mixed ending; build scene 6 and the door (one heavy render at a time); join; technical and blind QA; then the full video.
4. **Then the talk he wants with the whole film in front of him: "I think the hook is going irrelevant now."** For that talk: the hook (the result nobody opens, the sister in his sweater, the ball in Papa's still fist) is the only thing that says he is dead, and blind readers found it by themselves at the end ("that is why nobody picks up the result"); but it no longer comes back, and its line "Papa... bhaiya ka result aa gaya" is never answered. Decide with the film playing, not on paper. "100 din pehle" depends on it too.
5. Open, small: Mummy's "Result aaya, beta?" (scene 4): about half of all readers ask which result. A ready option in the mix: "Paper ka result aaya, beta?" `sound/s4/s4-r5-option.wav`. He did not answer; the locked line stays.
All agents are closed. Servers that may still run: Studio (:4747), listening pages (:8770, :8771).
## Never again on the table unless he raises it
Photo and garland, crying family, "Bhaiya... ek over?", the "40" card, helpline card in the film (say once at posting: helpline 14416 in the CAPTION). **Hanging leg or its shadow: refused twice, also as a small part** (teen viewers, copying; Instagram bans it even as a drawing).
## His principle of the ending
"Crying is just a release of the emotion. I want a complete shock." No release: the tension is highest on the last frame.
## Rules learned today
- When he asks what a line means, the line has failed. - Do not ask him to judge the sound of a scene that lives from the picture: show both together. - The herdr waiter must wait for the report FILE; an artist looks "done" while images run (`waitart` idea: 12 min idle before waking). - A permission question inside an agent: never answer it for the user; let it time out and tell the agent another way.

# UPDATE 2026-12-21, end of the fourth session (wins over everything below). START HERE on "resume"
**Hook to scene 5 is done and he said "everything looks okay until now": `video/join/hook-to-s5-r2.mp4`, 96.87 s** (= `s2r3d` + `video/s3r2/S3-r2.mp4` + `video/s4r3/S4-r3.mp4` + `video/s5r2/S5-r2.mp4`, joined by `video/join/join.sh`). Sound locked: `s3-r2`, `s4-r3`, `s5-r3`. All 250 pictures approved in Studio. Script `script/script-v10.txt`.
## Next session, in his words: "we will decide what we can cut off and what to keep", then the ending
1. **Cut or keep, WITH him (discussion first, nothing is cut before his yes).** Now 1:37; the rest on paper (scene 6 24 s, morning 5, photo 4, scene 8 24, cards 8) makes about 2:42; our sad hits run 2:02 to 2:30, average watch about 58 s. He refused dropping whole scenes 3 to 5, so bring moments, not scenes. Where the two blind viewers would scroll (`qa/blind-s5r1/`): 0:24 to 0:30 (Papa's back, "kisi ko dena mat"), 0:40 to 0:43 (second morning, empty sofa), 1:02 to 1:07 (he stands and asks Mummy), a little 1:00 to 1:02.
2. **The ending, scene 6 on, WITH him** (parked by him until now). Plans on paper: script v10 scenes 6 to 8; ideas `script/CAUSE-IDEAS-R2.md`, `qa/cause-test/`; open: the sister's thumbs up inside the hug. SAFETY block binds. **Put scenes 6 to 8 through his two new rules before showing them:** Mummy's "Aaj kuch kehna bhi chahta tha" explains; scene 8 has many actions.
## Open points
- Extra picture offered, he did not answer and then said all is okay: his hand on the bat on the almirah, 89.6 to 91.4, under "Aapne bola tha", no extra time. Both blind viewers missed how the bat arrives (scores 7.5 and 8). Ask once in the cut-or-keep talk.
- Technical check of the version before (`qa/TECH-S5R1.md`: FIX); its A and B faults were fixed after it, checked by the builders and on still frames only. Nobody but him has played r2 in real time. Run a fresh technical check on the finished film.
- His Claude Doc (https://claude.ai/artifact/TBFLZtb3hvN8Zvj9gmDpFB) is still on v8: bring it to v10 when the ending is decided. Loudness is -15.7 LUFS: to about -14 only on the finished film.
## His rules from today (also in memory)
Nobody says what he feels. Few things happen, each is held: when he wants more feeling, take actions out. Nobody is seen coming, sitting down or leaving. The name "Sourabh" once (scene 3). An emotion turn needs a way out that is heard and seen.
All agents are closed. Studio runs in pane "Studio server (:4747)"; the listen page server on port 8770 may still run.

# UPDATE 2026-12-21, 14:30, third session (wins over everything below). START HERE on "resume"
**Waiting for Sourabh: (1) his yes on 13 sheets in Studio, (2) his notes on the sound page.** `S3-lead-states` is already approved. He said he has "few feedback" to give: take ALL of it first.
| Part | State | File |
|---|---|---|
| Script | v8 (51/100 as a glance, morning door); his Claude Doc in step | `script/script-v8.txt`, `script/V8-REPORT.md` |
| Plans | scene 3 = R3 (13.6 s); 4 and 5 = R2; **`DECISIONS-S3-S5.md` wins over all plans** | `director/` |
| 14 sheets | drawn, checked by me, in Studio (names "Scene N: ..."); weak spots in the reports | `board/REFS-S3.md`, `-S4`, `-S5` |
| Sound 3, 4, 5 | mixed, NOT heard by him yet; "Aa jayega" uses the calm take, take D is lighter | `sound/s3/REPORT.md`, page http://127.0.0.1:8770/listen.html (`python3 scripts/serve_listen.py projects/reel16-kitne-aaye/sound/s3 8770`) |
**Next, on his yes:** post the verdicts in Studio (memory `chat-approvals-into-studio`), then three artists on `ART-S3-S5-FRAMES-BRIEF.md` (herdr agents `r16-art3`, `-art4`, `-art5` are open and know their scene; `r16-sound` is open for sound notes). Then a fresh continuity checker over the stills of all three scenes, his yes, then builds one at a time.
Images: up to 6 at once, 90 starts an hour for all agents (115 only for the refs batch); full again about 15:20.
Open question to him: the sister's thumbs up inside the hug (scene 8), asked, not answered.
**Keep the orchestrator's context small:** a checker agent looks at full-size pictures and writes a short verdict; I open only small copies (800 px or less). Do not read whole plans: agents read them.

# UPDATE 2026-12-21, end of the second session (wins over everything below). START HERE on "resume"
**Next session = scenes 3, 4 and 5 IN PARALLEL, frames and everything (Sourabh's plan).** He said yes to all three scenes ("everything looks okay"):
- **The 51: SETTLED, it stays** (Sourabh: "if it is the mark then it's fine, you can keep it"). He had read it as days, so make it plainly marks: "51/100" on the same kind of sheet as the 82, a glance and not a 1.0 s hold. First small job: `PLAN-S3-R2.md` S3-1 and `CAST-S3-R2.md` get this.
- **Why he hides it (he asked; keep this for acting and faces):** not fear of a scolding. At 82 Papa joked "baaki eighteen kahan gaye?"; at 51 he does not want to break their happiness and their trust ("Tum kar loge"). He does try to tell, twice, sideways: "agar nahi hua toh?" and the breath on Mummy's shoulder.
## State
| Part | State | File |
|---|---|---|
| Hook, scenes 1, 2 | LOCKED, no queue, QA or fix unless he asks | `video/s2r3d/hook-s1-s2-r3d.mp4`, 48.87 s |
| Script | v7 (Papa's breakdown in scene 8); words of scenes 3 to 5 unchanged | `script/script-v7.txt` |
| Scenes 3, 4, 5 plans | round 2, told to him in plain words, OK; 14.0 / 17.5 / 16.0 s | `director/PLAN-S3-R2.md`, `-S4-R2`, `-S5-R2`, `CAST-*-R2.md`; decisions `DIRECTOR-S3-S5-REVISE.md` |
| Changes to SEE lines he was told | shawl slips and Papa lifts it back; scene 4 at dusk; tonight's full plate on his desk in scene 5 | not yet in the script: goes into v8 |
| Ending | shown ONLY by the surroundings: no words, no text, no new people, almost no extra time; it may stay open. The morning door stays (Papa happy, ball, "Beta... subah ho gayi", palm on the door, silent cut to the photo; never opens) | ideas `script/CAUSE-IDEAS-R2.md`, blind test `qa/cause-test/` |
| Ending, asked, NOT answered | the sister's thumbs up to Mummy inside the hug (0 s): my pick | ask again when v8 is shown |
| Reel length | about 2:40 | |
## Order of work next session
1. The "51/100" edit in the scene 3 plan. 2. `script/script-v8.txt`: the SEE changes above, the morning door, the thumb if yes (writer agent); keep his Claude Doc in step (https://claude.ai/artifact/TBFLZtb3hvN8Zvj9gmDpFB). It is still on v6.
3. **`S3-lead-states` FIRST, alone** (his face and body a little worse in 3, 4, 5): all three scenes build on it. Then the other 13 sheets, three art agents at once, one per scene (S3: room, desk top, Papa night, lead at desk; S4: hall dusk, Mummy, lead, lean, knitting; S5: grip, sister night, lead poses, places night). S5's room view C waits for `S3-room`. His yes in Studio before any frame.
4. Sound at the same time as the refs (voices for 3 scenes, his ear). 5. Stills per scene in parallel, a fresh continuity check of the stills of all three together. 6. Builds: ONE heavy render at a time (16 GB RAM). 7. Join, QA, then him.
## Rules learned today
- "Nothing is fixed ... our main goal is to create the good video": reopen approved things only by proposing it to him first.
- No breath, shoulder or sway made by stretching a still, however small (he saw 1 %). The boy gets visibly worse in every scene AND hides it: name the cover and the slip in each plan.
- Several directors in parallel need one shared sheet of his state and one list of props before they start: this time they contradicted each other (plate, book, lamp, sides).
- Agents: Claude with `--permission-mode bypassPermissions` and advisor off; Codex with `-c check_for_update_on_startup=false` (its Herdr hook is trusted now). One tab per scene, every pane labelled. A watcher that wakes on the FIRST blocked agent. A brief sent to a working agent is queued: `ctrl+enter` sends it at once.
- All agents were closed at the end of this session. Studio server runs in pane "Studio server (:4747)".

# UPDATE 2026-12-21 (wins over everything below). START HERE on "resume"
- **Script now: `script/script-v6.txt`** + ONE approved change not yet written into a file: **scene 8 Papa breaks down** (approved by Sourabh 2026-12-21, "looks okay"): after "Papa... thoda sa kha lo", Papa lifts a piece of roti, it does not go in, his hand shakes, he covers his face and breaks (silent, shaking tears, breath catching, no words); the sister puts both arms round him; Mummy at the photo presses her saree end to her mouth; then the last picture as before. No sorry, no kaash, the act never shown. First job next session: write `script/script-v7.txt` (v6 + this).
- **Full script for him to read: his Claude Doc "Kitne aaye? Full script" https://claude.ai/artifact/TBFLZtb3hvN8Zvj9gmDpFB** (scenes with English meaning, version and ending history). Keep it in step with the script.
- **Scene 2 (round 3b, "three days that cannot be one", 19.05 s):** text, 5 refs, sound (`sound/s2r3b/s2-r3b.wav`) and all 22 stills APPROVED. **Video BUILT 2026-12-21: `video/s2r3b/hook-s1-s2-r3b.mp4` (48.87 s; scene 2 from 29.80), builder's weak spots in `video/s2r3b/REPORT.md`** (Papa turns in one step at 14.77, thumb-down jumps at 16.33/16.50, Papa see-through at the frame edge 15.07-15.25, faint doubling in 2 dissolves, plate a bit big). Opened for Sourabh; he has NOT given notes yet. **All agents were CLOSED at session end; if a report below is missing, start that check again: tech QA `s2tech4` -> `qa/TECH-S2R3B.md`; blind judges `s2bl4-opus`, `s2bl4-fable`, `s2bl4-codex` -> `qa/blind-s2r3b/BLIND-*.md` (packet `qa/blind-s2r3b/packet/`; builder `s2build4` made it).** On resume: read those reports, show him the video + scores, wait for ALL his notes, then one fix round. Close all those panes. History: `DECISIONS-S2.md`. The v5 scene 2 (one locked frame, melts) was rejected by him as "confusing, looks repeated".
- **OPEN, discuss first next session (Sourabh 2026-12-21):** "people do not know that he died by suicide or by a car accident or a disease": the viewer must understand it was suicide. Decide WITH him before scenes 6 to 8 are planned. Bounds: never the act, method, means or body (SAFETY, WHO, Instagram). Ways to make the cause clear without the method, for the talk: the last night is his room door with the lamp off and a 'Subah' that never comes (already there, may be too soft); scene 7/8 picture cues; one spoken line by family or a neighbour (say the word, never the how); the closing card naming it ("ek bachcha... har ghante"), or a pinned caption line. Also judge: Instagram reach for suicide content (NOTES-v3.md point 12) and a counsellor read.
- **His plan for the next session: parallel scene development, 2 to 3 scenes at once (scenes 3, 4, 5 first)**: director plan per scene (plan critique Opus + Codex), refs to Studio, sound, stills, build. Mind 16 GB RAM: one heavy render at a time.
- Lessons this session: a dissolve on a locked frame reads as "the same moment repeated"; change the picture (angle, light, place) to show time. Herdr agent status can be `done` (not only `idle`): wait loops must accept both. Internet drops stop agents: re-prompt them to continue.

# UPDATE 2026-12-16 ~20:30 (wins over everything below)
- **Scene 1 now: `video/s1r7/hook-plus-s1-r7b.mp4`, 29.80 s, technical check PASS. APPROVED by Sourabh 2026-12-18 ("everything looks fine"): LOCKED, never redraw it.** Blind score of the version before it (r6): 6.8 / 6.8, gate is above 7.5; r7b has not been scored blind. Nobody has heard the mix by ear.
  His notes and the rounds: `NOTES-S1-R4.md`, `FIXES-S1-R6.md`, `FIXES-S1-R7.md`; checks in `qa/`. Way in = table glide, 2.8 s. Bat exchange redrawn. 07 is a closer angle, Papa lowers his arm.
- **Music decided:** Schubert, Andantino D959, Paul Pitman, public domain, one theme for the whole reel (`sound/music/`). Level: no note from him yet.
- **Scene 2 (OPEN, START HERE on "resume"): three texts rejected by him: the chai sniffing ("not relatable"), the boy bringing chai, and on 2026-12-18 "Main jaag rahi hoon!" ("I don't think I like this script", no reason yet).** First ask him in one short question what was wrong with it, then a new director round + blind vote. See (`DECISIONS-S2.md`, last entries; ideas `script/S2-IDEAS.md`). It also replaces the chai in scene 8, so `script-v4.txt` must be changed after his yes. Nothing is drawn or recorded before that.
- **2026-12-18 later: his reason for the third rejection = "Not my exam memory" (he picked my option). New idea round R2 running: `DIRECTOR-S2-IDEAS-R2-BRIEF.md`, output `script/S2-IDEAS-R2.md`; he picks from the top 2 or 3.**
- **2026-12-18 later still: his NEW DIRECTION (wins): the viewer sees through the boy's eyes and feels the pressure build, scene by scene, along a researched behaviour pattern. Research then a ladder for the whole reel; see `DECISIONS-S2.md` last entry.**
- He wants independent agents for every task and fix, technical and blind QA, and only then him.

# Reel 16 "Kitne aaye?": handoff, 2026-12-16 (end of session 1)

## Start here
1. **Sourabh will give ALL his feedback on scene 1** (he said so; he has not said yes to it). The video he is judging: `video/s1r2/hook-plus-s1-r4.mp4` (29.6 s = hook + scene 1; scene alone: `s1-r4.mp4`). Wait for all his notes, then fix in one round.
2. **In parallel start scene 2** (his words: "we can parallelly also start on the next scene").
He works scene by scene: only the art, voices and sound that the scene needs.

## What is decided
| Thing | State | File |
|---|---|---|
| Script v4 (about 1:53 before scene 1 grew by 10 s) | approved; Papa's line is now "Sau din hi toh hain." (he asked) | `script/script-v4.txt`: words and the binding SAFETY block; fuller picture notes in `script-v3.txt` (ignore its shawls and white clothes) |
| Hook, 0.00 to 4.00 | approved 2026-12-15, final | `video/hook/hook-r1.mp4`. Only its black card was replaced, because he disliked it |
| The son | OUR LEAD, voice Chinku (`BETA`). Never a new boy | ref `S1-lead` (navy tee with mustard, jeans) |
| Sister's voice | Mithi, `CHHOTI` in `brand/voice/cast.json` | |
| Scene 1 refs (8) | approved in Studio | `board/frames/S1-*` |
| Scene 1 sound | approved ("go with your suggestion") | `sound/s1/hook-plus-s1-r3.wav`; report R2 + R3 |
| Scene 1 plan | his notes are in it | `director/PLAN-S1-R2.md`, then `FIXES-S1-R2.md` (wins) |
| Scene 1 pictures | Only `S1-05h-A` (low camera, hands and face) got his yes; I later took the soft Papa out of it and told him. The other stills were shown and he named no fault, but he never said yes: Studio still lists them "to review" | |
| Scene 1 video | WAITING for his notes | r4 above |

## What I know is weak in r4 (do not wait to be told)
- Nobody has played it in real time with sound. The second continuity check was made on r2; its faults were fixed in r3 and r4 and checked only by the builder and me on still strips (`qa/CONTINUITY-1.md`, `-2.md`).
- 17.90: the bat goes from lying to upright inside the cut. 18.1: Papa's open hand shows only 0.23 s, then one step to the closed hand.
- 14.2: the small smile "for them" may read as only sad on a phone. Dissolves left at 4.0, 22.1 and 25.5; straight cuts everywhere else.
- Do not reuse `sound/s1/s1-r1.wav` or the round 1 room stem: a faint siren is in it.

## His notes so far on scene 1 (the taste to keep for every scene)
Sadness carries forward, the face does not change much; holds and emotion over speed; transitions cinematic, no black card; "Sau din" in Hindi; a hiding line = acts as if nothing happened but is definitely sad; real depth between
people, not on one plane; physically possible places (he asked how the boy climbed the almirah); no cut-off head, no default front camera; every handover of an object must be seen; run a proper continuity QA.

## How a scene is made now (worked best here)
1. Director (Fable, herdr pane) writes plan + cast for ONE scene with holds and one feeling line. 2. Tell him the scene in plain words. 3. Refs, then stills in Studio (Opus). 4. Sound first to his ear. 5. **Continuity check of the stills by a fresh
agent BEFORE the animation**; brief `QA-CONTINUITY-S1-BRIEF.md` can be copied. 6. Two builders, then join. 7. Fresh check of the joined video, fix, my own look at strips, then him.
Briefs to copy: `DIRECTOR-S1-R2-`, `ART-S1-R2-`, `AUDIO-S1-R2-`, `BUILD-S1-R2-BRIEF.md`. Codex image edits: use `video/s1/workA/img.py` (the main script tells Codex to read no files, so it refuses edits); one image run per board at a time.
herdr agent names: lowercase letters, digits, - and _ only. Report files, not "idle", tell when an agent is done.

## Scene 2, next
Script: Mummy smells the chai and does not drink it: "Sirf soongh rahi hoon! Tumhare result tak chai band, mannat hai." Funny and sweet on top, one more weight on him; blind readers called this the place where they might scroll, so it must be short and
alive. It starts after scene 1's last piano note (28.70, may ring over). His face starts from where scene 1 left it: no full joy. The cup comes back in scene 8 ("ab toh chai pi lo", the cup goes down full), so its look is fixed now. Mummy's approved
evening look is `S1-mummy-evening`; voice `MUMMY` (Kahani). First job: the scene 2 director.

## Still open for Sourabh
- Counsellor reading the script: he asked why it is needed (2026-12-16). I told him: recommended, not required; one 10-minute read before the heavy scenes are recorded; a school or college counsellor is enough; without one we go on
  with the SAFETY rules and I am extra strict on the last three scenes. He has not decided. It blocks nothing now. Ask once more before the heavy scenes (from scene 6), not earlier.
- Call 14416 once before the final render; the number also goes in the caption.
- Recommended: post as a trial reel first. Instagram may not recommend a reel about suicide, even a careful one. Posting is his action.
- Nothing of this reel's media is on HF yet (it goes there when the reel is live); it exists only on this Mac, about 2 GB.
