import { useEffect, useState } from 'react';
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { api } from '@/lib/api.js';

/** Every projects/<p>/<b>/konte.json not added yet. */
export function AddBoardDialog({ open, onClose, onAdded }) {
  const [list, setList] = useState(null);
  const [err, setErr] = useState('');
  useEffect(() => {
    if (!open) return;
    setList(null);
    api.boards().then((r) => setList(r.candidates), (e) => setErr(e.message));
  }, [open]);
  return (
    <Dialog open={open} onOpenChange={(o) => !o && onClose()}>
      <DialogContent className="sm:max-w-xl">
        <DialogHeader>
          <DialogTitle>Add a board</DialogTitle>
          <DialogDescription>Folders with a konte.json that Studio does not watch yet.</DialogDescription>
        </DialogHeader>
        <div className="grid max-h-[50vh] gap-1 overflow-auto">
          {err && <p className="text-sm text-danger">{err}</p>}
          {list === null && !err && <p className="text-sm text-muted-foreground">Looking</p>}
          {list?.length === 0 && <p className="text-sm text-muted-foreground">No other board found.</p>}
          {list?.map((p) => (
            <button
              key={p}
              className="rounded-md px-3 py-2 text-left font-mono text-sm hover:bg-chip"
              onClick={() =>
                api.addBoard(p).then(
                  (r) => onAdded(r.id),
                  (e) => setErr(e.message),
                )
              }
            >
              {p}
            </button>
          ))}
        </div>
      </DialogContent>
    </Dialog>
  );
}

// docs/plans/studio-keys.md
const KEYS = [
  ['J or Down, Right', 'Next frame'],
  ['K or Up, Left', 'Previous frame'],
  ['N', 'Next frame that needs approval'],
  ['Home  End', 'First, last frame'],
  ['A', 'Approve, then go to the next that needs approval'],
  ['R', 'Reject: type the reason, Enter. 1 to 9 pick a recent reason'],
  ['U or Cmd Z', 'Undo the last verdict'],
  ['X or Space', 'Select the focused frame'],
  ['C', 'Select every panel of the focused cut'],
  ['Shift J  K, Shift arrows', 'Extend the selection'],
  ['Shift click', 'Select a range'],
  ['Cmd A', 'Select all in view'],
  ['Esc', 'Clear the selection, close'],
  ['Enter', 'Open the detail view'],
  ['V', 'Flip old and new (detail view)'],
  ['1  2  3  4', 'Needs my approval, Approved, Rejected, All'],
  ['.', 'Take in frames that arrived since'],
  ['S', 'Send rejects to agents'],
  ['?', 'This list'],
];

export function HelpDialog({ open, onClose }) {
  return (
    <Dialog open={open} onOpenChange={(o) => !o && onClose()}>
      <DialogContent className="sm:max-w-md">
        <DialogHeader>
          <DialogTitle>Keys</DialogTitle>
        </DialogHeader>
        <dl className="m-0 grid grid-cols-[auto_1fr] gap-x-6 gap-y-1.5 text-sm">
          {KEYS.map(([k, d]) => (
            <div key={k} className="contents">
              <dt className="font-mono text-muted-foreground">{k}</dt>
              <dd className="m-0">{d}</dd>
            </div>
          ))}
        </dl>
      </DialogContent>
    </Dialog>
  );
}

/** The story konte.json points at, as plain text. */
export function StoryDialog({ text, onClose }) {
  return (
    <Dialog open={text != null} onOpenChange={(o) => !o && onClose()}>
      <DialogContent className="sm:max-w-2xl">
        <DialogHeader>
          <DialogTitle>Story</DialogTitle>
        </DialogHeader>
        <div className="max-h-[70vh] overflow-auto text-sm leading-relaxed whitespace-pre-wrap">{text}</div>
      </DialogContent>
    </Dialog>
  );
}
