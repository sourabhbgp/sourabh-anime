# Reel nine: READ THIS FIRST (2026-11-06 evening)
**Draft 10 passed final QA** (`out/draft-10.mp4`, 29.6 s; post file `out/draft-10-phone.mp4`; QA `QA-D10-REPORT.md`). Audio v19 approved (n6 "Aur... aapka shubh naam?", e3 ending). Reaction R3-b approved. Cover `cover/cover.png` OK by him ("Maaf kijiye, aap kaun?"), caption `publish.md`. Papa head K6 (K4 realistic face and K5 flat face rejected). Build `video/build_v10.py`.
**Posted:** live on Instagram 2026-11-06, by him from his phone. YouTube Short uploaded Private 2026-11-07, https://youtube.com/shorts/mBB5-90bZno, he publishes. Tilt smear left as is. **Next:** his OK on the delete list, media.py push and free, learnings into skills, merge to main.
**WhatsApp link:** chat Myself in the agents Chrome tab; `scripts/wa_watch.sh <n>` is free and reads the tab title (W<n>), an injected page watcher counts messages; my messages start with [Claude]. Page reload loses the watcher. Full API run needs Chrome's "Allow JavaScript from Apple Events", his call.

---

# Reel nine "Anjaan aadmi": READ THIS FIRST (2026-11-06, Sourabh closed the session)

Workspace `/Users/sourabh/Desktop/sourabh-anime-reel09`, branch `reel/09-anjaan-aadmi`. Do NOT work in the main folder: it holds reel eight.
Heavy media is local and untracked in this worktree (art, voices, renders). Nothing is on HF yet.

## How to work (his instructions)
- **Claude API for most tasks**: `.venv-parler/bin/python scripts/claude_agent.py <brief.md> <report.md> <max_usd>` (bash agent) and `scripts/claude_review.py <brief> <out> <files>` (sees images; env EFFORT, MAXTOK). Run from the worktree. Background jobs.
- **Images only: independent Sonnet agents (Agent tool, model sonnet) in ChatGPT in Chrome**, browser "personal chrome m5" (deviceId 40d98b5d-08dd-4109-a29a-d04033bd0850), ChatGPT Pro, no image cap. One fresh chat each. They took about 2 minutes a frame.
- **No Codex for images.** He said it is not doing the right job.
- Discuss before acting on a new direction. Do not start the next step without his OK. He said "wait" twice when I ran ahead.
- Keep Claude Code context small.

## Where it stands
Best film: `out/draft-6.mp4` (26.77 s, -14.0 LUFS, 0 black or flash frames). Rebuild: from the project folder, `../../.venv-parler/bin/python video/build_v3.py` (about 3 min; `--still <t>`, `--frames a:b`). Timings are tables at the top of the script.
Audio base: `out/audio-v15.wav`, mix `media/mix/mix_v15.py`, beats `media/voice/v15/beats/`. Music, his pick: "The Other Side of the Door" then "Sneaky Adventure" (Kevin MacLeod, CC BY: caption credit needed). Sounds: `media/sfx/v2/`, CC0, sources in `media/sfx/CREDITS.md`.
Plan: `board/DIRECTOR-V2.md` (Director 1) with notes at its end. Art: `media/art/v3/`, `ART-MAP.md`; mouths in `media/art/v3/mouths/`.

## NEXT, in order: his feedback, one by one
1. **Papa's first line changes.** Replace "Aap... kitne din rukenge?" with **"Aapka shubh naam?"** Reason: "kitne din rukenge" did not add up; the joke is that they do not recognise him, so he asks his own son's name. Deadpan, polite.
2. **Papa's ending changes, his exact pick:** "Aapke ghar mein bhi koi aise bhaisaab hain... jo raat bhar jaagte hain, din bhar sote hain? Unhe share kijiye. Aur aaye hain toh... follow karke hi jaiyega." This also tells viewers the son sleeps all day. Film goes to about 31 to 32 s; he accepted that.
   Record both with ElevenLabs (PAPA in cast.json, `scripts/eleven_dialogue.py`), several takes, then remix from mix_v15.py and shift later cues. Show him the audio before any picture work. He picks by ear.
3. **Reaction shot after Mummy's line is wrong and must be redone.** R-a is a full-screen chest-up face, "like a passport size photo", and it looks cut off from the story. It must look like part of the scene: Mummy has just spoken and the son is looking AT HER with this flat dead-stare expression, in the room, not facing the camera. A framing where both exist in one story space, for example over Mummy's shoulder or a wider shot of him looking at her. Keep the dead-stare mood he picked. He stays silent, no "ha ha" (dropped), but with small life: blink, slight lip movement. Half-frame rule applies.
4. Rebuild with new audio and the new reaction shot, on the API.
5. Papa in shots 15 to 17 (K-v3, K2-v2) only partly matches: heavier moustache and glasses, weak smile, shirt more purple. Redraw with a Sonnet Chrome agent if he wants, with fresh chat and words plus F-v1 crop.
6. One QA pass at the end, then his watch. Then cover, caption (`publish.md`, music credit last line), then YouTube steps. Posting is his action.

## Final script as agreed
Mummy: Suniye... ghar mein koi anjaan aadmi ghoom raha hai.
Papa: Kaun hai?
Son: (yawn) Mummy... main hoon.
Mummy: Arre! Maaf kijiyega bhaisaab! Din mein... kabhi dekha nahi na.
(Son looking at her, flat dead stare, silent, blinks)
Papa: Aapka shubh naam?
Son: (sigh) Kya Papa...
(Paper up, snap. Paper lowers, Papa looks at the viewer.)
Papa: Aapke ghar mein bhi koi aise bhaisaab hain... jo raat bhar jaagte hain, din bhar sote hain? Unhe share kijiye. Aur aaye hain toh... follow karke hi jaiyega.
(Paper up, snap.)

## Decisions already made, do not reopen
- Story at night, 9 PM. Son = yellow-eyed hero: phase 2 face, 19, 5'8", navy ringer tee, mustard collar and cuffs, black shorts, white flip-flops. Papa 5'5", Mummy 5'2". Mummy looks about 35, a clear adult.
- Bright room master G-v2.png. Dark opening then lights on at the yawn. Shot 2 is the silhouette with shorts (C-v7, copied over C-v6.png).
- No stickers, no pop-ups, no overlays. Hard cuts, locked camera in the bright half. Only "no gap before bhaisaab" pause rules below.
- Mummy's line: new take `media/voice/v15/t2.wav` at 1.12x. No pause before "bhaisaab". His note: earlier speed was fine, so no extra 1.15x.
- The director's "house always lit" rewrite was rejected: story stays.
- "Ha ha" tried in many ways, then removed. Expression only.

## Learnings
- A pause written as "..." in the script is performed by the voice: cutting silence cannot remove it. Rewrite the text and re-record.
- Max effort on the API used all tokens thinking and wrote nothing, twice at 128k, once at 64k ($6.55 lost). Effort xhigh with MAXTOK=128000 worked ($1.64).
- Bright, big, clear comic faces beat dark rich art for comedy. Characters drawn into one room master stay consistent.
- Skipping critic, expression and rough-board steps made the first frames flat.
- Reference images in the same chat stop improving: fresh chat, words, no faulty image.
- A reaction shot must show who the character is reacting to.
- API credit used so far on this reel: about $34 (expires 2026-11-10).
