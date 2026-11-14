# Brief: YouTube thumbnail options for film 02 (Fable, creative lead)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. You are the creative lead on the single most
important click asset of this film.

## The film
`projects/film-02-mummy-birthday/copy/render/film02-copy-final.mp4` (16:9, 2:20, Hindi). A son (the yellow-eyed lead)
forgets his Mummy's birthday: she dresses up and asks him to take her to the temple, he does not look up from his
phone, she goes alone, brings his favourite kaju katli, wishes come from everyone except him, he scolds her at night
over the kheer she made, she lies awake hurt; at night he finds out (a voice note), sees the cold kheer, regret.
Story beats in `projects/everyday-ai-mummy-birthday-hi/script-roman.txt`; frames (all approved) in
`copy/new/w/*.png`; characters in `projects/film-02-mummy-birthday/chars/` (Mummy face `mummy-face-D2.png`, sheets
`mummy-sheet-E/-evening-d/-night-d.png`, expression cells `expr-cells/`, lead `lead-sheet-C.png`). The Instagram
part 1 had 5.9M views. Audience leans female 18 to 34, Hindi, non-technical (daughters and sons who see their own
mother). Sourabh's ask: "emotion and curiosity, a few words in big, a face with emotion, something simple".

## Do
1. Think first (write `copy/thumb/CONCEPTS.md`): what makes this audience click on YouTube for a family-emotion
   anime (one strong face reading one feeling at small size, a question or gap the title and thumbnail open, high
   contrast, 3 elements max). Do a short web check on what top Hindi emotional/family story thumbnails do (only if
   useful; cite links). Then 6 DIFFERENT concepts (different face, angle, words, curiosity gap), e.g. her hurt face
   close + the forgotten date, her alone with the kheer at night, the son's regret vs her smile, the phone with no
   wish from him, etc. Each: the picture in one line, the 2 to 4 words (Hinglish, Latin letters, no em-dashes), why
   it makes someone click, and a matching title idea.
2. Make all 6 at 1280x720: the picture with `python3 scripts/codex_image.py` (16:9, at most 4 jobs at once; refs =
   the character sheets/expression cells and approved frames for set and look; faces big, about 35 to 50 % of the
   frame height, eyes readable at 200 px wide; no text drawn by the image model; Mummy about 38 to 40, never girlish,
   no tears in this film unless a concept truly needs a held-back wet eye: say so), then the words composited in code
   (bold display font, free/OFL, huge: readable when the thumbnail is 168 px wide; stroke or shadow for contrast;
   keep the bottom-right 20 % clear for YouTube's timestamp). Outputs: `copy/thumb/T1.png` ... `T6.png`.
3. Check each at real YouTube sizes (1280, 320 and 168 px wide) on a contact sheet `copy/thumb/sizes.png`; fix any
   whose face or words do not read at 168 px.
4. Show them on Sourabh's live page: write `copy/new/jobs-thumb.json` in the same format as `copy/new/jobs-w1.json`
   with one entry per thumbnail: {"id": "thumb-T1", "refs": ["projects/everyday-ai-mummy-birthday-hi/cover/cover.png"],
   "out": "projects/film-02-mummy-birthday/copy/thumb/T1.png", "prompt": "<the concept + words + title in one line>"},
   and write `copy/new/check/thumb-T<n>.txt` = "PASS" plus your one-line pitch for each, so he gets approve buttons.
   (The live page server is `copy/live/live.py`; add "jobs-thumb.json" to its job-file list and restart it:
   `pkill -f copy/live/live.py; python3 projects/film-02-mummy-birthday/copy/live/live.py &` from the repo root.)
5. Reply with the 6 pitches (one line each) and your top 2 picks with why. Do not use the advisor tool.
