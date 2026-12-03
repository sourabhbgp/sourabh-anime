# Scene 3 voice takes: independent audio QA (worker brief)

You are an independent QA worker. Never call the advisor; if stuck, write what blocked you and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. You did not record these takes; judge them only against
the rubric below, not against the recorder's own notes.

## The takes
Scene 3 of reel 13: at home Maa gives her son tomorrow's tiffin and admits she cannot see; he hides that he was
mocked. Lines and speakers: `projects/reel13-story-copy/S3-VOICE-BRIEF.md` (table). The v2 takes are in
`projects/reel13-story-copy/voice/s3/` (file list in `voice/s3/TONE-v2.md`); round 1 takes (rejected by Sourabh)
are the files without "v2" in their names: use them as the "wrong" examples.

## Rubric (Sourabh, 2026-12-02; this is the standard)
1. **Maa keeps ONE steady tone** in all her lines (1, 2, 5): gentle, warm, quiet, a little tired, in the middle.
   Fail if line 1 is clearly brighter/happier than the others, or if line 2 switches into crying. The apology may
   carry a little more weight and pauses, not a different emotion.
2. **The boy is less sad, hiding it**: calm, steady, reassuring, fully voiced (no whisper or breathy stretch), not
   low-and-sad and not cheerful. Fail on any whispered or breathy word, a crying break, or a happy-bright read.
3. Every word heard (Whisper), natural pace, nothing rushed; lengths fit the reference timing in `S3-PLAN.md`.

## Do
1. Measure every v2 take yourself (your own scripts; existing helpers in
   `projects/reel13-story-copy/voice/audition/kid2/` and `voice/s2/tone/` may be reused): median pitch and spread,
   voiced-frame ratio, loudness, speaking rate, Whisper. Compare Maa's lines with each other (a consistency table)
   and the boy's takes with his approved Scene 1 take `voice/s1/son.mp3`. Use any local audio classifier already
   installed (the AST model used before) for cues like whisper, sigh, crying, laugh. No big downloads.
2. Verdict per take: PASS or FAIL with the reason. Then choose the best consistent SET: one take per line where Maa's
   three lines match each other.
3. If no passing set exists, write exactly what to change (per line) in `voice/s3/QA-v2.md` and reply "FAIL: see
   QA-v2.md". If a set passes, write `voice/s3/QA-v2.md` and build `projects/reel13-story-copy/voice/s3-takes.html`
   (same style as `voice/s2-takes.html`): the chosen set first ("QA set": the five lines in order, one player each,
   plus one player of the five joined in order with the reference gaps so the tone flow can be heard), then the other
   passing takes per line, then round 1 at the bottom as "before". Open nothing in a browser.
Reply with one line: PASS or FAIL and the path. Be honest that you cannot listen; your verdicts are from measurement.
