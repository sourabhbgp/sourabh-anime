# Sourabh's notes on S6S7 v2 (2026-11-17, 19:44-19:48)

1. S6-01 walk (0-2 s): legs wrong (drawn poses, no left-right alternation). He wants a real walk AND him opening the
   gate, with the video model on H100 (fast) only. -> worker vmwalk (ANIM-BRIEF-S6-WALK-VIDEO.md).
2. S7-01 kitchen ~0:10: Mother's LEFT hand missing in a frame.
3. S7-01 ~0:11 (ladle tap plate S7-01b): Mother's head bent/tilted sideways: wrong. Keep her head upright and proper
   (as in S7-01a) the whole shot.
4. S7-01 ~0:11-0:12: his hand swaps: he reaches/picks with one hand, then the potato is in the other hand for the
   bite. One hand from reach to bite.
5. The whole reach > tap > bite "looks off": make it smooth.
6. S7-03a ~0:15 (head on shoulder wide): both have their eyes CLOSED (laughing crescents in the board frame itself).
   "Do not close the eyes." Eyes OPEN, still laughing/happy. Check S7-02a/b and S7-03x too.
7. S7-02 close-up (~0:13, both laughing, potato in his hand): Mother's head tilted here too. DECISION: the whole
   kitchen part (Scene 7, both together) gets a NEW SEQUENCE drawn from scratch, from the approved character and place
   refs, NOT from the current S7 frames ("do not use the wrong reference; many frames are off").

APPROVED 19:58: S6-01 video-model walk + gate, seed 777 (moves/walk/, hook.install(B, only=['walk'])).

APPROVED 20:02: Scene 7 new sequence sheet anim/S6-S7/kitchen/S7-seq.png. Fix in full frames: ladle touches his wrist (p2); p6 wide matches p5 (head on his shoulder); one pot throughout (no pressure-cooker swap); S7-03x eyes open + pose = p6.

8. (20:00) Sequence panel 3 (bite): Mother's hand left the ladle (ladle stands alone in the kadhai, her right arm down). Her RIGHT hand must keep holding the ladle (back to stirring after the tap) in the bite frame and every frame after the tap; never a ladle with no hand.

9. (20:01) Sequence panel 5 (head on shoulder): her RIGHT arm (next to him) goes down and her hand vanishes, as if inside the stone counter. Both her hands must be visible and on top of surfaces: right hand resting on the counter top beside his knee (or holding his forearm), left hand on the counter edge. No hand sinking into or hidden behind the counter.

10. (20:10) P4 + P5 close-ups: the utensils/stove/kadhai/saucepan are too SMALL next to the characters and the kitchen looks stretched (a doll-house wide room pasted behind big people). Cause: the close-ups were drawn from the WIDE kitchen ref, so the whole room came along at wide scale. Wrong reference = wrong image. Fix: close-ups are the SAME set seen closer: build each from a crop of its approved wide (P4 from P3's set, P5 from P6), stove on the same counter right beside him, kadhai about as wide as his torso, shelves/window cut by the frame.

11. (20:13) P6 wide: a hand is a little off/tilted (the right hand; her right hand on his forearm reads twisted). Redraw P6 with natural hands; P5 is then built from the NEW P6's crop.

12. (20:17) New P4: her left hand goes INTO the cabinet (where utensils are kept) instead of resting on the counter top. 'Why do they keep making the same mistake. Fix all the physics in one shot; improve the prompt.' -> kitchen/PHYSICS-BLOCK.md in every prompt + per-frame self-check.

13. (20:18) P4, P5, P6 (third round) ALL WRONG. Sourabh: close the art agent, start a different art agent with fresh image sessions; do not continue the same session. kitchen67 closed; rejected frames moved to kitchen/rejected/ (never to be used as refs).

APPROVED 20:19: P1, P2, P3 FINAL (good; use them as the continuity masters for P4-P6).

APPROVED 20:4x: ALL kitchen frames final: P1-P6 + S7-03x-v2 (kart2's P4-P6). Use them.

14. (20:55) Kitchen motion compare: 'Frames are not aligned. Work on it.' Seen on the drawing sheet: the picture jumps in scale/position when P1 > P2 > P3 (the three plates are drawn with slightly different framing: counter height, character size), and the model crop box (bottom edge ~y1364) leaves seams across his legs/cabinets. Fix: register P2 and P3 to P1's camera FIRST, then run the model full frame (no crop seams), then faces from the aligned plates.

15. (21:00) Sourabh: the RAW model clip was better; the compositing (face pastes, room swap, crop box) is what made it off. -> use the model output as is, full frame, minimal touch.

16. (21:05) Sourabh: use the Scene 3 chai-handover video method (hands-only crop, faces untouched, one fixed mask, colour/residual landing on the plates) for the kitchen.

17. (21:2x) Sourabh: go with the DIRECTOR's plan, option A (anim/S6-S7/DIRECTOR-ENDING.md): short laughs (him 0.95 s, her 1.1 s, quieter), lean 13.3, hold, slow pull-away from 14.2 with dissolves P5>P6>window, cadence 19.19, end 20.99. Audio first for his approval.

18. (21:15) Kitchen video-model motion REJECTED: 'didn't work; lip sync off, video vibrating too much. Use in-between frames; the motion does not need to be too fluid. Video model does not work here.' -> drawn in-betweens between P1 > P2 > P3, held drawings.

19. (21:2x) Sourabh: shorter ending = director part 2 option A (anim/S6-S7/DIRECTOR-SHORTER.md): tail 4.3 s, P6 dropped, P5 > window X, music one-bar splice 182.06>184.47 at t 14.84, cadence 16.78, end 17.98 (-3.01 s). Audio first.

APPROVED 21:3x: Scene 6+7 audio v4 (audio/S6-S7/S6S7-v4-short.wav, timing-v4.json): short laughs, one-bar splice, cadence 16.78, end 17.98.

20. (21:4x) Sourabh: the v4 audio is better, BUT the background music does not sound like it is ending. It must sound like a proper ending.

APPROVED 21:4x: S5-04 eyes open (anim/S5/eyes.html) - render S5 v3.

21. (21:27) Kitchen in-betweens REJECTED: the counter/cabinet he sits on bends and 'comes out', the environment shakes. Cause: each key/in-between brings its own redrawn counter, legs and room. Fix in parallel: (a) klock = lock everything that should not move to P1's pixels (room, counter, cabinets, his legs, her body below the shoulder), only his arm/upper body and her ladle arm change; (b) kgrid = switch method (memory switch-approach-key-frame-sequence): P1 as the one key frame, the whole move drawn as ONE grid image of the locked camera, then the same lock mask.

APPROVED 21:3x: music ending E1 (true final C chord on the house wide 16.82, end 19.40); mix_s67.py END_V=E1.

22. (21:4x) Scene 5: (a) second laugh: lead + middle friend not laughing, only one laughs; (b) SPATIAL SOUND: when the friend speaks, his voice sounds like it comes from the background / somewhere else: each voice must come from where that person is on screen (level, closeness, pan); (c) check lip sync, laughs, mouths merged cleanly, frame by frame.

23. (21:45) Grid method also rejected. Sourabh: find a COMPLETELY different approach; maybe the video model again in a different way; ask Fable 5.2 for the approach.

24. (21:5x) Lock approach (kitchen/lock/, preview made from its frames) REJECTED: 'environment got moved'. Root: the mask around his upper body/arms is large (332k px); inside it each drawing brings its own wall tiles/stove/kadhai, so the background around him shifts even though outside the mask is P1 (diff 0).

25. (22:0x) GIF approach is the best so far: refine it. (a) lip sync is off in places (both GIF and video tries): fix lip sync FIRST, frame by frame; (b) in the GIF version the boy's shoulder shakes too much while he grabs; in the video version the shoulder moves right: combine: GIF approach + the video's shoulder/upper-body motion; (c) few frames need improving.

26. (22:03) Kitchen gif2: his face has a merging issue (zoom on the face): the lower face around the mouth/chin looks like a soft patch (blurred/smudged skin and line vs the sharp rest of the face). Check every face frame zoomed and fix.

APPROVED 22:2x: merged Scenes 1-5 (anim/JOIN/thoda-waqt-S1-S5.mp4: S1 v11, S2 v13, S3 v5d, S4 v4, S5 v5).

APPROVED 22:2x: kitchen = GIF v2 (anim/S6-S7/kitchen/gif2/, kitchen-gif2-preview.mp4: lip sync + face merge fixed). 'Merge and go ahead.' Shoulder/body variants dropped for now.

QA B7 (S1 fists vs open hands): Sourabh 22:3x 'it's fine' - SKIP.

27. (23:10) S6S7 v3 notes (more coming):
  a. S6-02 feet at the door (~2.5-4.0 s): held ~2 s for an instant action: cut to about 0.5-1 s.
  b. S6-01 walk + gate: end the shot as he reaches the gate with the gate only a LITTLE open (~2 s point), not the full gate opening.
  c. The full-gate-open part (~3 s): cut it (about 1 s more saved).
  -> both trims shorten the scene by ~2+ s: the approved E1 audio must be re-cut (music splice) to fit: audio first for his OK.
  d. S6-04 (hall, ~7.3-8.4 s, his smile after Mother's reply): expression looks a little EVIL (sly half-smirk, narrowed eyes, side glance): redo as a warm, open, boyish smile with soft open eyes (features only, head locked).
  e. Blinks: add an eye-close (blink) only where it is natural (at a cut or a change, memory cut-inside-blink), at most 2-3 in the whole last scene, only if needed; none is fine.

28. (23:38) v4 walk REJECTED: 'why did you make the walk faster? Everything was fine before.' Keep the walk exactly as approved (v3 speed and start), only END the shot on the frame where his hand TOUCHES the gate (gate still closed, his screenshot at ~1 s of v4); never show the gate opening or him going through. Do this first.

29. (23:5x) Sourabh confirms all 4 QA fixes; #1 (S6-04b > c jump) is 'very off': the c frame is also much BIGGER (scale jump). Fix all, #1 first.

APPROVED 00:0x (2026-11-18): Scenes 6+7 v5 (S6S7-v5.mp4, audio S6S7-v7-E1walk.wav).

30. (00:11) OPTIONAL polish (film can go out without it): kitchen reach/bite: his SHOULDER still moves too much; current is acceptable. Parallel independent agent: steady the shoulder, smoother arm motion. v5 stays the approved version.

31. (00:3x) Sourabh: DROP the YouTube version for now; focus on Instagram and Facebook only.

APPROVED 00:5x: kitchen shoulder2 (anim/S6-S7/kitchen/shoulder2/: steadier shoulder, ladle on his wrist). Merge into the film.

32. (01:4x) APPROVED: Scene 1 > Scene 2 cut moves 36.433 > 37.000 (+0.567 s at 30 fps / +0.542 s at 24 fps) so the cut lands on the song's tonic (audio/edits-s1s2/AUDIO-QA.md); Edits tail K3-K6 + Kadhal Rojave shift; plus the two cry dips under the S1 song (Fixes 2) to match the approved balance.

33. (02:06) APPROVED: the cry dip (S1S2-edits-export-v2). STILL: 'the scene does not feel extended, the music still does not end properly' at the S1 > S2 cut (his frame ~0:35 the crying close-up).

34. (02:1x) Scene 2 lean v15 (Fable, anim/S2/lean-smooth/) REJECTED: 'new one is worse, leave old one'. Keep S2 v14.

35. (02:27) Sourabh's idea for the S1 song ending: the clip ends where the song's own section ends; REPEAT the last 'wave' (the final ~1 s phrase / loop that ends Scene 1) ONCE more at a LOWER volume, so it echoes and settles, ending properly.

36. (02:4x) Sourabh clarifies the echo: the LOOP he means is ~3 s, at reel ~0:34/0:35 to 0:37 (the last musical loop before the S1 > S2 cut). Repeat that whole loop ONCE at a low volume: half of it on Scene 1 (his crying face), half slow-fading into the start of Scene 2.

37. (03:0x) Version E better, but the transition between the loop and its repeat is not smooth: 'some middle chord between the loops is missing'.

38. (03:2x) E2: 'I feel a little pause between the two loops': audio QA to check and fix (gap between the end of the original + middle chord and the repeat's first strike).

APPROVED 03:2x: Scene 1 girl's footsteps fix (anim/S1/steps/: S1-motion-v14-steps.mp4 + -30fps, build_steps_v14.py) = new Scene 1 base. Must be merged with the S1 ending/hold from the music work (loop/E versions: the master cut S1 end).

APPROVED 03:4x: Scene 1 song ending = E3 (audio/edits-s1s2/end-E3.mp4; LOOP.md end: loop repeat, middle chord, no pause; cut S1 > S2 at 40.30 (30 fps, frame 1209); Kadhal shifted; cry dips; silent lead clip before Kadhal Rojave (Edits 45 ms burst bug)).

39. (05:0x) Final QA round (anim/JOIN/QA-ROUND-FINAL.md): Sourabh: none of the items visible or worth fixing; posts as is.
