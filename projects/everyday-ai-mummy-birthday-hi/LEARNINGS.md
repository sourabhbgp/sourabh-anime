# Reel four learnings (pending: fold into the reel skill when part 2 is posted)

Sourabh, 2026-10-03: everything learned across the sessions on this reel (part 1 and part 2) is kept here and folded
into `.claude/skills/reel/` and the docs only when both parts are done, then the branch is merged. Each session adds
its own dated section; nothing is deleted until it has been folded in.

Already in the skill: the session twelve lessons (commit 7102203, from `POSTMORTEM.md` and `docs/research/sad-*`), and
the one full-size anatomy line in step 9 (session thirteen).

## Session thirteen, 2026-10-03 (part 1 version B, Instagram post)

- **Hooks bolted on after the cut did not work.** Three hook openings for part 1 (his scold as a flash-forward; wishes
  then the scold; an evening-kitchen set with her hurt face) were rejected (Sourabh 6/10; strict reviewers 6.5 and
  7.0; a lenient reviewer had said 8.8). Plan the hook in the SCRIPT for part 2, and show him the opening early.
- **Art faults hide in contact sheets.** Beta's near headphone cup sat behind a bare ear ("two ears") through the art
  agent and four reviews, and is live on YouTube. Crop every face and hand at full size (ears, fingers, phone grip:
  screen toward the holder, never toward us, tears). Prompt "near cup ON his ear", not "headphones half on". The
  reel skill already got this one line this session (step 9).
- **Reviewer 8.5 is necessary, not sufficient**: I look at key frames myself before he sees anything.
- **Do not flip-flop on scope**: I cancelled art to save time and he wanted quality ("do not compromise").
- **Filler**: viewers read a long AI-chat scene as filler; keep the AI use short and on the story (S2 went 21 s -> 14 s).
- Caption entry on Instagram web: insert each paragraph with execCommand('insertText') and press Enter twice between
  them (one insertText with newlines drops the line breaks and glues "#AIjugaadMusic").
- **Pinned comments:** none on story reels (Instagram or YouTube) unless Sourabh asks; pins are for links and info.
  The skill's step 13 still says "post and pin the comment question": change it at fold time.
- **Version B build** (how a second cut of a finished reel was made without touching version A): `video-v9b/PLAN.md`.
- **Posting time:** Instagram web has no hourly views; the "most active times" chart looks like Pacific time (my
  inference). Sourabh: timing matters little while we experiment (`docs/analytics.md`, Reading 2).

## Session fourteen and later (part 2)

(add here)

### 2026-10-05 (session fifteen): part 1 results, part 2 script start
- Held objects face the HOLDER (Sourabh, 2026-10-06, S4): the card and photo were drawn facing the camera, so he looked
  at their backs; the art model does this by default, like the phone-screen fault. Prompt "the drawing faces HIM, we
  see the plain back"; checker agents must check every held card, photo and phone for which way it faces. Show the
  front only in a separate insert.
- Process (Sourabh, 2026-10-05): one level of agents only, I orchestrate and check every output myself; after every
  review show him the video, score and issues and fix only what he agrees; the viral part 1 did not pass 8.5.
- Part 1 v C at about 48 h: 2.3M views, 181.6k likes (7.9%), 30.5k shares (1.3%), 11.4k saves, 2,244 comments, 5,314
  follows; account 309 -> 5,188 followers (`docs/analytics.md` Reading 3). The sad story got likes and follows; reel
  three's comedy got shares.
- Comments as script input for part 2: viewers hate Saurabh (the creator's own name), ask for sorry, a hug and the
  kheer fed back to her, reject gifts and delivery ("Blinkit ka ad hai?"); the top comment (5.4k) reads son preference
  into the son-only wallpaper; nobody mentioned the AI (Ask Maps). All of it goes into the writer brief
  (`projects/everyday-ai-mummy-birthday-2-hi/WRITER-BRIEF.md`).
- Sourabh (2026-10-05): part 2 goes step by step like part 1, he confirms each step, scene design one scene at a time
  ("we can't compromise"). This replaces the fast-path plan in STATE item 0.
- Instagram comments can be read in full from the logged-in page with the web API (`/api/v1/media/<id>/comments/`,
  min_id paging, 0.7 s apart, in a background async loop); get the text out by writing it into the page and using
  get_page_text (the JS tool output caps near 1k characters; CSP blocks localhost POSTs; clipboard is denied).

### 2026-10-03 (session fourteen): hook research
- Viral emotional shorts open on a CHARACTER line with the conflict at 0 to 1 s; none on a narrator, an object or a
  flash-forward (`docs/research/emotional-shorts-openings.md`). Our calendar plus calm narrator opening is the opposite.
- Critic scores swing (one gave its own fix 9.0, two blind critics 7.0 and 7.3 on the same idea): always score blind,
  with two critics, and never let a critic score its own fix. Options and scores: `HOOK-OPTIONS.md`.
- Process: part 1 took two days because scenes were built one or two at a time with art in batches (one Chrome),
  plus late hook rework. Reel three's path (one storyboard, art up front, all scene agents at once) took under an hour.
  Part 2 tries the fast path first (Sourabh, 2026-10-03). Agents start from zero each time: role agents with their own
  lessons files are the fix to consider at fold time.
- Hook C (Sourabh's idea, 2026-10-03): call cut off by his shout, spoon drops in slow motion, silence, slow rewind, 1 s
  pause, then the narrator. He wanted MORE silence and slower motion than my first cut ("little rushed").
- Hook C shipped (2026-10-03, DeCEQO_u4qh). What made it pass where three hooks failed: HIS idea, built as a scene of
  its own (new close-up art: hand, spoon, floor), anger first, a physical beat (the spoon) instead of a face, real
  silence, slow motion, then a rewind. He reviews the hook ALONE before it is joined to the reel.
- No music in a hook: silence and one clang carry it (Sourabh agreed). Music enters with the story after the rewind.
- AI label stays ON for every reel: Meta requires it for realistic-sounding AI audio (our ElevenLabs voices), even
  though cartoon visuals alone would not need it.
- Fine polish he does not want: when he says the hook works, small fixes (face size, 0.4 s) are not worth a rebuild.

### 2026-10-06 (session sixteen): S7, the card scene
- Emotional face-to-face lines are hesitant and choked, never whispered (Sourabh rejected "near whisper" on "Happy
  birthday... Mummy"); whisper only when the story needs quiet.
- Research-backed scripting worked: two research agents (craft, ad case studies), three writers with different angles,
  two blind critics, my merge. He approved it in one pass.
- A reviewer gave v2 8/10 while Sourabh called it rubbish: the review checked single frames, not GEOGRAPHY across cuts
  (after the handover they jumped apart: close insert, then her back at the door and him far away). Reviewers and I must
  check where every character stands and who holds what across every cut, and that a noticed thing gets its own beat
  (she notices the hidden card before asking about it), and that a gift gets a reply before it is opened.
- Builder mixes need a listen-level check against the plan: v1's piano was at -84 dB (inaudible) where the plan said -20.

## 2026-10-06, session seventeen (part 2 S7 v3)
- Her reply to "Happy birthday... Mummy" is "Thank you, thank you beta!" said BRIGHT (take F1). Sourabh rejected
  "Tumhein yaad tha?" (a mother never adds to a guilty son's guilt; he can only answer yes or no) and a soft sad
  "Thank you, beta" (a mother hides her sadness from her son; she says it happily to lift him).
- Continuity has to be checked as a table (who is where, distance, card in whose hands, which hand on the door) at
  every cut, from frames of the real render, before any review. v2 passed a reviewer at 8 with the card vanishing from
  her hands and him jumping between 3 m and arm's length. File: `video-p2/s7/CONTINUITY-CHECK.md`.
- Re-plan rule from it: once the characters come close, framings only get closer (two-shot, over-the-shoulder, POV),
  one screen side per character, and a step-up is shown as a cut on action into a side two-shot.
- Card rework (Sourabh, 2026-10-06 night): a callback prop must look EXACTLY like its first appearance (the lock-screen
  photo's card); the remake drifted (border, gift paper, ribbon, "HAPPY BIRTHDAY", "SOURABH 2-B" inside) and the payoff
  stopped connecting. Every prop needs a reason in the scene it is in: the ribbon only made sense in the ChatGPT tip, not
  at her door; opening a card that only repeats old text is dead time. Show the copying side by side (old and new).
- Rule change (Sourabh, 2026-10-06): AI answers in a reel can be written for the story as long as the FEATURE shown is
  real (ChatGPT voice mode with the live camera). Fold into CLAUDE.md "Everything shown is real" at the end of the reel.
- The emotional point of a callback photo is the FACE in it (his gap-tooth grin), not the prop in his hands.
- 2026-10-07: parallel work paid off: three scene builders at once (each touching only its own scene files) and one art
  agent driving 3 ChatGPT tabs. A cold open mid-conflict ("Bhaiya ne wish kiya ya nahi?" -> her lie -> him at the door)
  cut S1 from 43 s to 29.7 s; Sourabh still wants the hook and story start rethought. The song worked once the joke was
  on HIM (his drawing never improved), the words rhymed, it was recorded fast (school-band march), and his face changed
  on every line with quick angle cuts. Narrator at the end: keep it short and start it while the story still moves.

## 2026-10-07 (session eighteen, part 2 rework)
- Codex CLI (gpt-6-astra, ChatGPT Plus login) set up as a second brain: blind briefs in a scratchpad folder, Opus agent and Codex run independently, compared side by side.
- ChatGPT image generation runs in 2 to 3 tabs at once; builders scaffold with placeholders while art generates (Sourabh: everything parallel).
- Reviewer's main job after each scene: continuity across every cut (who holds the card, who is in which room, lid and lamp state). One break blocks the scene.
- Voice: a loud call to another room needed a throwaway context line before it in Text to Dialogue (take L); tags alone came out soft.
- Image generation rule (Sourabh): full panels 4 per grid; small items (emotions, mouths, inserts) 6 to 8 per image; fixes batched; count images before generating.
- Joins: never stream-copy scene renders made at different qualities (h264 level 4.0 vs 5.0): QuickTime froze on S1's last frame while audio ran on. join_full_v2.sh now re-encodes with -fps_mode passthrough (frame-exact). Check the join in QuickTime-like playback, not only ffmpeg frame grabs.
- 2026-10-08: card section rebuilt three times; the fixes that worked: speaker on screen, no repeated shots, a real pause
  before the comic turn, the emotional peak as a medium shot, one camera per beat (no distance jumps), props in one place.
- Art agents: compositing people locally and uploading broken panels as references cost hours and dozens of images; the
  reel-art skill now forbids both. Rate each section honestly before showing Sourabh.
