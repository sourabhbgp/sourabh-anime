# Fix round 2, build: `build/reel17-v2.mp4`

You are a worker agent. Work alone: start no other agents, never call an advisor; if stuck, report and stop. Read `BUILD-BRIEF.md`, `BUILD-REPORT.md` (how to
rebuild), `WATERMARK-BRIEF.md`, `qa/QA-v1.md`, `qa/BLIND-v1.md`. Never overwrite v1. Audio locked and unchanged.
Do now:
1. **Watermark (issue 3):** keep its place on the empty wall; fade in over frames 84 to 90, out over 650 to 656; none on the film, so it never lies on Mummy. It must
   not touch the monitor's edge at any visible frame. Add this case to `brand/watermark/README.md` in one line.
2. **Mummy behind his smile (blind viewer: "a bit cold"):** she lies on the monitor while he grins, 4 to 10.6 s. When he pauses the film at 3.40, the player picture
   dims within half a second to dark with a clear play sign, like a player at rest, so nobody sees her lying there while he talks. The editor and timeline
   stay, small thumbnails of her on the floor swapped for calm Darwaza ones. At the end the film comes back when he turns to it. No flash.
3. **Blur in the push in (issue 5):** 16 samples or more, or a shorter shutter, 657 to 672.
4. **Camera at the end (issue 1):** its fast move starts about 4 frames later, so his head turn is seen; the last frame still fits the first exactly.
When `ART-FIX2-REPORT.md` says `ART2 done`: play all his drawings, including the turn back (the hold on frame 659 goes away), then render
`reel17-v2.mp4`, `reel17-v2-post.mp4` (6 Mbps), `reel17-v2-nowatermark.mp4`. Repeat every check of round 1, and look at each fixed place frame by frame.
`BUILD-V2-REPORT.md`: first 4 lines verdict, files, worst weakness, `BUILD2 done`; then each QA issue: fixed or not, with the frame. Commit nothing. No em-dashes.
