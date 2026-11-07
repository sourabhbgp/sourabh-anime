The cover is done: `cover/cover.html`, `cover/cover.png` (1080x1920) and `cover/cover.jpg` (428 KB, under 2 MB).

**Art: `media/art/v3/I-v2.png`** (Mummy's namaste, the son behind her, moon in the window), full-bleed with the room visible.
- **Choice:** The high-effort Claude review of all four candidates agreed with your first choice. It's the only frame where the joke reads with no context: a mother greeting her own son in pyjamas like a guest.
- **Rejected:** H-v2 is just Mummy looking shocked, G-v2 is just the son looking confused, and R3-b is a close-up of the son alone. None of them shows the "stranger" situation.
- **Layout:** Neither character takes up more than about half the frame, and there's no crop that fills the screen with a face. A light warm-brown gradient at the top keeps the text readable. There's nothing over the bottom of the frame, so the namaste stays bright.

**Line: "Maaf kijiye, aap kaun?"** It's set in Baloo 2 ExtraBold (not cursive) on two lines: "Maaf kijiye," in white and "aap kaun?" in yellow, with a dark outline.
- **Why:** It's Mummy's own voice and matches the namaste on screen. Speaking that formally to her own son *is* the joke, and it makes a viewer ask why she doesn't know him. "Ghar mein anjaan aadmi!" explains the joke instead of playing it, and "Ye kaun hai?" is generic.
- **Rules:** It's 4 words, Latin Hinglish, with no em-dash and no stickers. It echoes a line from the middle of the film, not the ending.
- **No repeats:** I checked every earlier cover file and every `publish.md` in both repos, plus `docs/analytics.md`. Two earlier covers end in "kaun ...?" ("Aaj khana kaun banayega?", "Jaldi thanda kaun karega?"), but no line is repeated.
- **Fit:** The text sits at y 296 to 617 and x 102 to 982. That's inside the safe zone and inside the centre 3:4 grid crop (y 240 to 1680). The Claude review was given the full cover, the grid crop at 360x480 and a true-size phone grid row (about 129 px tiles). It confirmed the title reads at all three sizes, the font loaded correctly, both faces and the namaste hands are clear, and nothing is clipped.

**Review score: 7.5/10.** Its one weak point: at grid size the son's face is only about 15 to 20 px, so his expression barely reads. The real fix would be new art with a bigger, baffled son, which this brief rules out. Zooming in on the existing frame would cut into the room and soften the art, so I left the framing as it is.

**Cost: about $0.09** for the two review calls ($0.06 choosing the art, $0.03 checking the finished cover).

I worked only in `cover/` and used my own headless Chrome instance, so your Chrome tabs weren't touched. Besides the cover files, `cover/` also holds the two review briefs, the two reviews (`art-review.md`, `check-review.md`) and the three size-check images (`check-*.png`).

My `git status` check was blocked. Instead I searched for any file changed since I started: the only two outside `cover/` are the runner's report logs (`COVER-REPORT.md.log`, `QA-D9-REPORT.md.log`), which I didn't write. I also couldn't remove the temporary Chrome profile at `/tmp/cover09-chrome`.