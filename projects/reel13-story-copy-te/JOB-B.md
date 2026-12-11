# Job B: Telugu lip sync and the final file. Read COMMON.md first.

Skills: `reel-qa`, `reel-expression`. Memories: mouths-frame-by-frame, lip-sync-learnings, head-locked-features-only,
full-panels-not-face-patches, fix-only-the-shot, new-name-per-render. HI: `s1anim/`, `s2anim/`, `s3anim/`, `s456anim/`
(`build.py`, `shots/<id>/seq.json` + NOTES.md, timing json, hd plates), `motionfx.py`, `media/*/join*`, `HANDOFF.md`.

## Prepare (before READY)
1. Pull only what the talking shots need (`shots/`, `hd/`, board plates, posted mp4, plus what build.py reads).
2. List every shot where a speaker's mouth is on camera: frames in poora-final, the mouth drawings it has (closed / mid /
   open...), how seq.json times them, and any Hindi or Hinglish TEXT visible in the picture (the Share / Comment / Follow
   pills are English: keep).
3. Copy what you need to `TE/video/` and prove the baseline: re-render each talking shot UNCHANGED and diff against
   poora-final's frames (codec noise only). If one cannot be reproduced, say so and for that shot cut its mouths from
   poora-final's own frames instead; never rebuild by guessing.

## After `TE/audio/READY`
4. For every talking shot re-chart the mouth per frame from `te-voice.wav` + `beats.json` (word times): lips closed on
   m, b, p and in every pause over 0.12 s; mid for most vowels; open on aa / loud vowels; picture 0 to 1 frame ahead of
   sound; changes every 2 to 4 frames; mouth still when silent; emotional mouths keep their own set (the small breathy
   crying mouths, the bully's smirk). Same drawings, same head, same acting, blinks and hands: only mouth timing changes.
   A wide shot of crowd mouths stays. A missing shape: make it with `scripts/codex_image.py` in place on the locked head
   (whole mouth area, no old lip line left, no box edge).
5. Render only those shots, splice frame-exact into poora-final (tool: `projects/reel14-darwaza/video/shot_splice.py`;
   all frames outside the shots identical, verify), mux `audio/dub-te-v1.wav`.
   Output `TE/out/poora-te-v1.mp4` and a copy `~/Desktop/Poora Telugu v1.mp4`. 3885 frames, 129.5 s.
6. QA yourself at full size: for each talking shot a strip of EVERY frame's mouth over the voice level, saved in
   `TE/qa/mouths-<shot>.png`; LOOK at each; fix and repeat until no frame talks with closed lips over 2 frames, none moves
   in silence over 2 frames, no ghost lip, no seam. Then watch the joins (frames around each splice) for jumps, and check
   no black, frozen or flashing frames, loudness and audio lag 0.

`REPORT-B.md`, first 10 lines: file, per talking shot what changed and its worst remaining miss in frames, splice proof,
anything weak. Reply with only its path.
