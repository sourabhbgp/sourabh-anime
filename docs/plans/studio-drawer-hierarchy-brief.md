# Builder brief: drawer hierarchy (Sourabh 2026-11-16)

Worktree `~/Desktop/sourabh-anime-studio`, branch `tool/studio`. Never touch `~/Desktop/sourabh-anime` (live Studio on
4747). Test on fixtures, port 4848+. Follow the `ui-testing` skill. Read `studio/web/src/features/Nav.jsx` and
`docs/plans/studio-cast-places-ux.md` sections 3 and 11.

His words, looking at the drawer with two boards (main "Thoda Waqt" and "Thoda Waqt: character options", whose cuts
have scene names "Lead build options", "Girl options", "Gate options"): "section and sub section is not clearly
defined". In the screenshot "Boards" is a small muted label, the board rows are indented text, then "Scenes" is a
plain row at the same weight as the board rows, and the scene rows are indented again; nothing tells which is a
heading, which is a clickable row and which belongs under which.

Make the hierarchy obvious at a glance, in both themes:
1. Section headings (Boards, and the numbered pipeline steps when shown as group titles) look like headings: 11 px
   uppercase muted with letter spacing, more space above, never clickable-looking. A step that is clickable (step 1
   Characters and places) is a row, not a heading.
2. Rows (boards, steps, scenes) share one row style; nested rows (scenes under "Scenes"/step 2, or under a board) sit
   under their parent with a thin vertical guide line on the left (tree style, like the community project sidebar
   sub-menus), smaller indent, and the parent row shows a chevron to collapse/expand them.
3. The current board's row is clearly active (accent fill + a 2 px left bar), separate from the focused-section row
   highlight inside the board (lighter).
4. Long names: the board name may wrap to two lines instead of an ellipsis, or show a shorter name: a board titled
   "<Project>: <rest>" shows only "<rest>" (capitalised) in the drawer when the project name is already the header.
5. A board with no refs still shows its scenes under a "Scenes" parent row with the same nesting.
Screenshots (dark and light, 1440, two boards, one with refs one without) in `docs/plans/cast-places/shots/drawer-*`,
looked at by you. Update tests that check the drawer. No em-dashes. Commit on tool/studio, do not push or merge.
Reply with one line when done.
