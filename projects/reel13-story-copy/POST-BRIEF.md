# Reel 13 "Poora": final file, caption, stage the post in Instagram (worker brief)

You are a worker agent. Never call the advisor; if stuck, write it and stop. No em-dashes anywhere.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Load the skills `reel` (its caption, cover and posting
steps), `insta-upload` (posting rules and checks), `reel-script` (caption tone), `anthropic-skills:chrome-browser`
(or `claude-in-chrome`), `ui-testing`.

**NEVER press Share / Post / Publish.** Nothing posts itself: Sourabh presses Share. Stop at the final screen with
everything filled in and tell him. Do not post comments, do not follow anyone, do not change account settings.

1. **Final file:** from the approved `projects/reel13-story-copy/media/view/FULL-v5.mp4` (do not re-render picture)
   make `media/final/poora-final.mp4`: H.264 high, yuv420p, 1080x1920, 30 fps, AAC 48 kHz, loudness normalised to
   the reel target in the sound-mix skill (about -14 LUFS integrated, true peak at most -1 dBTP), faststart. Verify
   length (129.5 s), loudness and that it plays. Cover: `projects/reel13-story-copy/cover/cover-C.png` (approved).
2. **Caption:** read `cover-caption.html` / the cover agent's notes, `docs/analytics.md` (what captions worked),
   reel 10's lesson (never tell the ending: do NOT reveal that Maa is going blind). Write ONE caption: short plain
   Hinglish (Latin), a line that makes people stop and comment, 3 to 6 hashtags, and the music credit as the LAST
   line: "Music: "At Rest" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0" (check the exact credit
   format the reel skill uses). Save it in `projects/reel13-story-copy/CAPTION.md` and show it in your reply.
3. **Stage in Instagram (Chrome):** use Sourabh's Chrome that is logged in to Instagram as @sourabh.anime (check the
   connected browsers; confirm the logged-in account in the page before uploading; if it is not @sourabh.anime,
   stop and say so). Open a NEW tab: instagram.com, Create, Post/Reel, upload `media/final/poora-final.mp4`, crop
   ORIGINAL 9:16 (not square), set the cover with "select from computer" to cover-C.png (if the web uploader cannot
   take a cover image, choose the frame closest to it and say so), next, paste the caption exactly, leave location,
   collaborators and music empty, and stop on the final share screen. Take a screenshot of that screen to
   `projects/reel13-story-copy/media/final/staged.png`.
Reply with: the caption text, the file's loudness and length, and "staged, waiting for your Share".
