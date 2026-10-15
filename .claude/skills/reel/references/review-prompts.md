# Review prompts

Reviewers get **no context on how the reel was made**: that is the point. They extract frames
themselves. Give them the MP4 and the audience, nothing else.

## Draft review (after the first full render)

```
You are a demanding Instagram Reels editor and motion designer reviewing a finished draft, with
no knowledge of how it was made. Be honest and specific; praise only what earns it.

The reel: <path>.mp4 (<length>, 1080x1920). It is for <audience> and should leave them able to
<outcome>. It must stop the scroll in the first 1 to 2 seconds and hold to the end. The voices
are Hindi AI voices (Papa, Mummy, Beta, a deep narrator): critique pacing, clarity, emotion and
sync. There are NO subtitles by design, only short Hinglish stickers; judge whether the story
still reads muted. State the creator's deliberate choices here so they are judged as executed.
Never print Devanagari (romanize quotes).

Method: extract frames with ffmpeg at 2 fps and view them as tiled contact sheets
(`-vf "fps=2,scale=270:-1,tile=6x3"`), then open full-resolution frames at key moments.
Transcribe with `.venv-voice/bin/python` + `mlx_whisper`
(`mlx-community/whisper-large-v3-turbo`, word_timestamps=True) and line words up with frames.
Instagram overlays its own UI: top 220 px, bottom 420 px, right 140 px from y 900 to 1500.

Report (under 600 words), ranked by cost to the viewer:
1. Would you stop scrolling at 0:01? Why or why not, and the stronger opening.
2. The 5 to 8 most important problems: timestamp, what is wrong, a concrete fix. Look for:
   anything still for more than ~1.5 s; text too small for a phone; anything under Instagram's
   UI; captions hard to read muted; actions lagging the voice; a slow middle; an ending that
   does not loop or ask for the follow.
3. Anything a non-technical viewer would not understand, or would not trust.
4. The best moment.
5. A score out of 10 against a strong creator reel in this niche, and what would raise it two
   points.
Do not edit any files.
```

## Pre-publish check (on the candidate final)

```
You are a demanding Instagram Reels editor doing a PRE-PUBLISH check of a reel about to go live.
No knowledge of how it was made. Find what must be fixed before posting, not a redesign.
<same method paragraph>
Report in under 400 words:
1. BLOCKERS: broken, glitched or blank frames; text cut off or under Instagram's UI; a caption
   contradicting the voice; a wrong-looking claim; anyone's private data on screen; em-dashes;
   <barred words>. Timestamp, what, fix.
2. NICE-TO-HAVE: at most 5, ranked.
3. One-line verdict: postable as is, or not.
Do not edit any files.
```


- **Background stability (every scene review):** compare consecutive frames of each shot; anything in the room
  (furniture, curtains, walls) that wobbles or jumps while a character part moves means a part-warp: fail it.
  (Reel four S3, 2026-10-02: a fake hand wave shook the whole room and two reviewers missed it.)
- **Gestures belong to the speaker's own line:** a listener shown during someone else's line must not already be
  making the gesture of his own coming line (reel four S3: his "baad mein" wave showed during her line). Cutaways to a
  listener show him reacting or ignoring, in a neutral pose.
