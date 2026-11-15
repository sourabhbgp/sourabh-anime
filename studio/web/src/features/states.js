// What each frame state looks like (docs/plans/studio-ux.md, section 3) and the words the status line uses.

export const FILTERS = [
  { key: 'needs', label: 'To review', status: 'needs_approval', empty: 'Nothing to review' },
  { key: 'approved', label: 'Approved', status: 'approved', empty: 'No approved frames yet' },
  { key: 'rejected', label: 'Rejected', status: 'rejected', empty: 'No rejected frames' },
  { key: 'all', label: 'All', status: null, empty: 'No frames' },
];
export const COUNT_KEY = { needs: 'needs_approval', approved: 'approved', rejected: 'rejected', all: 'total' };

export const matches = (filter, s) => filter === 'all' || (!!s && s.slotted && s.status === FILTERS.find((f) => f.key === filter).status);

/** The strip under a picture and its one 12 px line. */
export function look(s) {
  if (!s || !s.v) return { key: 'todo', strip: null, line: '' };
  if (s.status === 'approved') return { key: 'approved', strip: 'bg-success', line: '' };
  if (s.status === 'rejected') return { key: s.sent ? 'rejected-sent' : 'rejected', strip: 'text-danger', dashed: !s.sent, dim: true, line: s.reason, lineTone: 'text-danger' };
  if (s.changed) return { key: 'changed', strip: 'bg-warning', line: `changed after you approved v${s.changed.v}`, lineTone: 'text-warning' };
  if (s.redrawn) return { key: 'redrawn', strip: 'bg-primary', vLabel: `v${s.v}`, line: `was: ${s.redrawn.reason}` };
  return { key: 'needs', strip: 'bg-primary', line: '' };
}

/** The state in words, for the focused frame only (status line). */
export function words(s) {
  if (!s) return '';
  if (!s.v) return 'not drawn yet';
  if (s.status === 'approved') return 'approved';
  if (s.status === 'rejected') return s.sent ? 'rejected, waiting for redraw' : 'rejected, not sent';
  if (s.changed) return 'changed after approval';
  if (s.redrawn) return 'redrawn, to review';
  return 'to review';
}

/** The version a flip (V) shows: the rejected one for a redraw, the approved one for a change, else the one before. */
export function oldVersionOf(s) {
  if (!s) return null;
  return s.redrawn?.v || s.changed?.v || (s.v > 1 ? s.v - 1 : null);
}

export const framesOfCut = (cut) => [...new Set(cut.panels.map((p) => p.frame).filter(Boolean))];

/** The cut's words for its one line: the dialogue if any (normal colour), then the action (muted). */
export function cutWords(cut) {
  return { said: cut.dialogue.join(' '), action: cut.action };
}
