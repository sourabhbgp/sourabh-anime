# Chrome image server (worker brief): make the queued images in ChatGPT in Chrome

You are a worker agent (art). Never call the advisor; if stuck, write it and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Load the skills `anthropic-skills:chrome-browser` (or
`claude-in-chrome`), `ui-testing`, `reel-art`. Why: the Codex image route is rate-limited (429, see
`projects/reel13-story-copy/DEBUG-IMAGES.md`); Sourabh asked to use ChatGPT in Chrome like before.

## Browser
Use the agents' Chrome "personal chrome m5" (deviceId 40d98b5d-08dd-4109-a29a-d04033bd0850; `list_connected_browsers`
then `select_browser`), ChatGPT Pro account. Another Claude session may use the same Chrome: touch only tabs you open
(your own tab group). Never touch his tabs. Close every ChatGPT tab you opened when its images are downloaded.
Up to 3 tabs in parallel (separate chats), one chat per shot folder so faces and rooms stay continuous across that
shot's images (seed the chat with the shot's plate and refs once, then ask image by image in the same chat). If a chat
slows or drifts after about 15 images, start a fresh seeded chat.

## The queue
Drawing agents put image jobs into `projects/reel13-story-copy/imgqueue/` as `<agent>-<name>.json`, the same job
format as `scripts/codex_image.py` (`id`, `prompt`, `refs` (file paths, the first is usually the plate to edit),
`aspect`, `out`). For each job file not yet done: upload the refs in order, send the prompt word for word, download
the image, save it EXACTLY at `out` (PNG; the drawers paste a region from it, so keep the full frame and aspect),
then write `<job>.done` next to the json (one line: the chat URL and time). On a refusal or a clearly wrong image,
retry once in the same chat with the same prompt, then write `<job>.fail` with the reason. Work oldest first;
jobs named `p1-*` (part 1) go before everything else. Record each chat URL per shot in `imgqueue/CHATS.md`.
Pace: about 1 image a minute per tab is fine; if ChatGPT shows any rate or usage limit message, stop and write
`imgqueue/LIMIT.txt` with the message and time.

Keep running: when the queue is empty, check again every 2 minutes; stop when the orchestrator writes
`imgqueue/STOP`. Report counts in `imgqueue/STATUS.md` (done, failed, average seconds per image) every 10 images.
