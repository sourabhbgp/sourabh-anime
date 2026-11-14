# Brief: find the composition / camera-angle research from Do Thaliyan

Read only. Do not switch branches, do not check out anything, do not edit files except your report.

Sourabh says: on the Do Thaliyan film (branch `film/01-do-thaliyan`) he gave some REAL reference images or films for
composition and camera angle, and asked for research around them. Find everything written about that.

Search, in order:
1. The branch: `git log --stat film/01-do-thaliyan` (all commits not on main: `git log main..film/01-do-thaliyan`),
   `git grep -i -E "composition|camera angle|framing|shot size|reference|refs|lens|eye level|rule of thirds|cinematograph" film/01-do-thaliyan -- '*.md'`
   and `git show film/01-do-thaliyan:<path>` to read hits. Look especially at projects/film-01-do-thaliyan/director/,
   board/, prod/lib/METHOD.md, docs/research/, .claude/skills/ diffs (`git diff main...film/01-do-thaliyan -- .claude/skills`).
2. Untracked files on disk: `projects/film-01-do-thaliyan/` in this folder (it may exist untracked), any `refs`,
   `references`, `research` folders there; `docs/research/` here.
3. `~/Desktop/ai-filmmaker/` (Sourabh's filmmaking learning project): notes on composition and camera angles.
4. Claude memory folder `~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/` for related notes.

Write `projects/film-02-mummy-birthday/director/SEARCH-thaliyan-composition.md`: for each find, the exact path (and
branch or disk), what it is (research doc, reference images, rule list, skill section), a 2 to 4 line summary of the
useful rules, and whether it is already on main. End with a short list: "worth bringing to main" vs "film-specific".
Under 100 lines. No em-dashes. Reply only DONE when written.
