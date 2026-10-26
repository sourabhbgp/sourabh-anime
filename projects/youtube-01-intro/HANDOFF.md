# YouTube intro: handoff (paused 2026-10-26)

## Resume here (2026-10-27)

- The intro is an INTRODUCTION, funny and entertaining, for old and new viewers; not a story, and after the opening no
  references to the Instagram reels. The comments-section plan is dropped (Sourabh 2026-10-27).
- Opening board: `board-opening/` (open `out/sheet.html`; rounds in `CHANGES.md`). About 70% done.
- Next scene (planned, not written): "Main hoon kaun?" He starts a serious self-intro, the family cuts in with
  everyday-home roast lines (no reel callbacks), he gives up: "Main Sourabh hoon. Normal ladka. Bas thoda zyada
  famous." Then: recasting audition (why the face changed), what the channel makes (new mini-gags, AI angle), promise,
  subscribe with the old Sourabh as stunt double. Open for Sourabh: who is in the roast, off-limit jokes.
- Fix later in the opening: O16 to O20b end on "Chalo, ab tumhari baari" into a comment section that no longer exists.

Branch `youtube/01-intro` (from `main`), worked in its own worktree `~/Desktop/sourabh-anime-youtube` so it can run
next to other sessions. Paused by Sourabh before any art was made. Resume here.

## Read first

1. `OUTLINE.md`: goals and shape (his decisions are marked).
2. `SCENE-01.md`: the opening, shot by shot (picture, sound, lines).
3. `COMMENTS.md`: the real comment themes and top lines from reel four part 1 and 2.
4. `docs/research/youtube-intro-benchmark-riwikiwi.md`: the video that inspired the format.

## Decided by Sourabh

- First YouTube video = the intro of Sourabh (the new lead), 16:9, storytime in first person. The birthday film comes later.
- It answers the comments of the **Mummy birthday reel only** (reel four part 1 and 2). Reel six (Nani) gets its own
  comment video only if viewers ask for it: the intro ends by asking "Nani wali reel ke comments ka bhi karun?"
- **He picks every comment and tells how Sourabh reacts.** Claude does not pick them (random ones only in prototypes).
- Sourabh is the hero, not a victim (he rejected the "running from an angry comment mob" opening).
- Opening = **the frame break**: starts inside a vertical 9:16 reel (old Sourabh, the real part 1 scold, comments
  raining, the frame cracks), the frame tears open sideways to 16:9, the new Sourabh stands on the rooftop at dusk.
- Thumbnail: both Sourabhs (old greyed with angry bubbles, new in colour), "WHO IS SOURABH?", the views number.
- Views claim (checked live): about 2.88 crore views in 27 days since the first reel (2026-09-28); "2.5 crore+ in
  under a month" is true. Birthday part 1 alone is 4.7M.
- Pace: slow, one piece at a time. Do not plan or decide the whole video at once; only the part he is on.

## Next step (what he asked for when he paused)

A rough **visual prototype of scene 1 with open models only** (no fine detail; random comments allowed) to see how
the open models handle a 16:9 scene. Plan found so far:
- Old Sourabh: the real part 1 clip, `../everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4` (the posted
  version), Mummy's kheer line and the scold at about 1:08 to 1:17. Exact start and end not yet measured (whisper is not
  installed in `.venv-parler`; mlx whisper models are cached in `~/.cache/huggingface`).
- New art, all local (mflux on the Mac): rooftop dusk background with Z-Image-Turbo
  (`mflux-generate-z-image-turbo -m OsaurusAI/Z-Image-Turbo-mflux-8bit`); the new Sourabh in it with FLUX.2-klein
  edit (`mflux-generate-flux2-edit -m mflux-community/flux2-klein-4b-mflux-q8 --base-model flux2-klein-4b`,
  reference `brand/characters/lead/full/MASTER.png` plus the background). Eye-colour prompt trick and other klein
  lessons: `lab/expression-test/README.md` on branch `character/main-character-development`.
  LoRA v2 is NOT on this Mac (only `lora/v1`); its backup is on HF `sourabhbgp1994/sourabh-anime-characters`.
- Compositing (reel frame, bubbles, cracks, tear, freeze, title): HyperFrames or a Python frame renderer.
- New Sourabh's lines: no voice yet (his own recording or clone is open); captions are fine in the prototype.

## Open questions for him

- Which comments pop in scene 1, and his reaction to each comment later.
- Rooftop or his room for the new Sourabh.
- Is Sourabh 19 now, or telling it later?
- His own recorded voice (recommended for storytime) or the ElevenLabs clone.
- Mummy reading the comments over his shoulder (his idea list), and where it goes.

## Worktree notes

- Local-only media is linked from the main folder (not copied): `brand/characters/lead`, `lab/expression-test`,
  `lab/open-image`, `lab/anime-video`, `lab/lead-voice`, `lab/walk-test`, `.env`, `.env.instagram`, `.venv-voice`.
  Git ignores these links in this worktree only (`core.excludesFile` set per worktree).
- Comments: re-pull any time (read-only): `python3 scripts/ig_insights.py comments DeCEQO_u4qh` (part 1),
  `DeO4Y9MNYS-` (part 2). Raw JSON is not kept in git (other people's usernames in replies).
- Benchmark video: `yt-dlp "https://www.youtube.com/watch?v=bwaJFjHNQOE"` (re-download to look at frames again).
