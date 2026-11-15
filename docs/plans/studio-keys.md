# Keyboard review: Sourabh's top priority (2026-11-15)

He will approve hundreds of frames. The keyboard flow matters more than any other part of phase 3. Every review
action must work without the mouse, and the page must always show which frame has focus.

Focus and moving
- One frame always has focus (clear ring). J or Down/Right = next frame, K or Up/Left = previous (in the current
  filter's order). N = jump to the next frame that needs approval. Home/End = first/last. Focus scrolls into view
  smoothly, keeping the whole cut row visible.

Judging (auto-advance)
- A = approve the focused frame (or every selected frame, if any are selected) and move focus to the next frame
  that needs approval. One undo toast.
- R = reject: a small reason box opens next to the frame, already focused. Enter saves and moves to the next frame
  needing approval; Shift+Enter = new line; Esc cancels. Keys 1 to 9 inside the empty box pick one of the last 9
  reasons used on this board (shown as a list in the box), so a repeated reason is two keys.
- U or Cmd+Z = undo the last verdict (focus goes back to that frame).

Selecting
- X or Space = toggle select on the focused frame. Shift+J/K (or Shift+arrows) = extend the selection.
  Shift+click = range. Cmd+A = select all in view. Esc = clear the selection (or close any open box).
- With a selection, A and R act on all of it (R = one shared reason). The bottom bar shows "7 selected" and the keys.

Views
- Enter = open the big detail view of the focused frame (old and new versions side by side); inside it the same
  A, R, J, K, N, U keys work, V flips old and new, Esc closes.
- 1 Needs my approval, 2 Approved, 3 Rejected, 4 All (not while the reason box is open). . = take in frames that
  arrived since the filter was opened. S = send rejects. ? = the key sheet.

Show the keys
- A slim bar at the bottom always shows the main keys (A approve, R reject, J/K move, X select, Enter open, ? all).
- Test: a full pass over 50 frames by keyboard only, about 1 second per approval, and a reject with a repeated reason in
  two keys. Write the timing in BUILD-REPORT.md.
