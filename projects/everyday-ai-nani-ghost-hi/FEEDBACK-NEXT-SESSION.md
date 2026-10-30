# Sourabh's feedback for the next session (given 2026-10-29, on full-v3c). DO NOT work on these until he says.

1. **DONE (Bachcho, approved; media/voice/s11/NOTES.md).** **CTA word "Beta":** Nani's "Beta... share karo. Comment karo... aur follow karo." Our audience is mostly female;
   "beta" reads as speaking to a boy. Find a word/phrasing that every viewer (girls, women) feels is spoken to them.
   (Options to bring: "Bachcho...", "Suno...", "Tum bhi...", her name for grandchildren, or no address word.)
2. **Background MUSIC (not just sound):** hardly any music in many places. Music adds depth: audition MANY tracks,
   try what works, at multiple places across the reel (background sound is fine as it is).
3. **The transition to Nani's village (S4) and back** feels unnecessary, random and very off. Rework how we go there
   and come back (or whether we go at all).
4. **Lip sync** is off in many places: check and fix every talking shot.
5. More notes coming from him: some frames to improve, some dialogue to improve ("many things in my mind").

Context: latest render out/full-v3d.mp4 (or full-v3c.mp4). He decides all trims himself (no trimming on my own).
6. Open from the last build (full-v3d): 0.5 s of digital silence before Nani's CTA line (audio fix); full-v3d not yet QA'd end to end.
7. **Grandson's lines in S8/S9 (2026-10-29 next session):** he only says "Mummy...? ...Mummy..." and "Nani...?" (bare
   name calls, about a second each). Sourabh does not like it: work on what Beta says there.
8. **S8 door line (Sourabh, this session):** "Kaun...?" instead of "Mummy...? ...Mummy...". Takes kaun-a/b/c
   (media/voice/s8/takes), S8 audio `mix_s8_v5.py` (KAUN=kaun-b|kaun-c), compare `out/kaun/index.html`. Waiting for
   his pick; then the lip sync of that shot (with issue 4). PICKED: B kaun-c ("Kaun...? ... Kaun...?"): out/s8-audio-v5-kaun-c.wav, spliced at global 97.134 x0.888 in out/kaun/full-audio-v3-kaun-c.wav.
   S9 "Nani...? Nani...?": Sourabh KEEPS it as is (decided this session). Item 7 closed.
9. **Issue 3 decision (Sourabh):** KEEP S4 (it tells a new viewer: Nani is dead, her bag was there, it moved, the diya
   lit itself); make the way in and out smooth. Preview `hook-test/v11/trans_s4_preview.py` -> `out/s4-trans/index.html`:
   push into the window light + 0.8 s dissolve to the sunlit wall; push into the diya + 1.2 s fade through black into S5;
   S4's far crickets 1.2 s under S5's start. APPROVED (Sourabh: "new one looks better"). Final render: keep the diya centred in the last push (it drifts right in the preview).

## Notes on full-v4 (Sourabh, 2026-10-29 21:25)
10. Reduce the pause before "follow karo" further.
11. After he wakes up at the end (after fainting): no background music.
12. S8 door (01:38): the hand gripping the door lever: wrong physics; also the other door shot (lever hand). Fix the art.
13. S6 call (phone at ear): a few frames are wrong (the picture shifts between frames / wrong mouth); check the whole scene.
He asked why QA missed these: hands were never zoomed at full size on these shots; registration shifts were not checked.
