# Brief: ASSEMBLER, Scene 1 wave 1 film (0 to 73.5 s, picture + sound)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do
not commit, do not switch branches). Do NOT call the advisor tool. Do NOT start other agents. No em-dashes. Load the
`reel-qa` skill for the final check.

Sourabh wants to SEE wave 1 complete with full sound before wave 2: every night shot from S1-01 to the end of the
black (S1-25), joined on the LOCKED timeline `director/PRODUCTION-S1.md` section 1 (New start column, section 0 for
transitions: hard cuts by default; 12 f dissolves into S1-14, S1-15, S1-21; S1-23/24 fades to black over its last
12 f; the black S1-25 runs to 73.5 s). Clips: `render/cuts/<cut>.mp4` (22 cuts) and the approved pilot
`render/pilot-s1-06.mp4` for S1-06. S1-07 does not exist (removed). Sound: `media/sound/s1/s1-mix-v3.wav` (132.2 s on the
same timeline): take 0 to 73.5 s, with a 1 s fade out at the end only.

Build `video/s1-prod/assemble.py` (ffmpeg is fine: each clip trimmed or padded to its exact frame count, dissolves with
xfade, 24 fps, 1920x1080, H.264 high quality, AAC 256k) so it can be re-run when a clip is replaced. Output
`render/s1-wave1.mp4`. Some cuts may still be in a fix round: build with what is in render/cuts now; when the main
session tells you a cut changed, re-run.

Check before you say done (reel-qa): every cut starts on its New start frame (list cut, plan start, measured start), no
black except the planned fade and S1-25, no frozen stretch, no jump in brightness at a cut beyond the plan, loudness of
the excerpt, 8 key hits against picture (door, plate 1 and 2, far bark and her eyes, near bark, bolt, hand on the rim,
the black). Write `video/s1-prod/ASSEMBLY-NOTES.md` (short). Print `ASSEMBLY DONE` with the path.
