import { useEffect, useState } from 'react';
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { Textarea } from '@/components/ui/textarea';
import { Kbd } from '@/components/ui/kbd';
import { api } from '@/lib/api.js';

/** One reason for one or many frames. The fixer reads it as written. */
export function RejectDialog({ frames, onCancel, onReject }) {
  const [reason, setReason] = useState('');
  useEffect(() => setReason(''), [frames]);
  const open = !!frames?.length;
  const submit = () => reason.trim() && onReject(reason.trim());
  return (
    <Dialog open={open} onOpenChange={(o) => !o && onCancel()}>
      <DialogContent showCloseButton={false} className="sm:max-w-lg" onKeyDown={(e) => e.stopPropagation()}>
        <DialogHeader>
          <DialogTitle>
            Reject {frames?.length} {frames?.length === 1 ? 'frame' : 'frames'}
          </DialogTitle>
          <DialogDescription className="truncate">{frames?.join(', ')}</DialogDescription>
        </DialogHeader>
        <label className="grid gap-2 text-sm">
          What is wrong? (the fixer reads this as written)
          <Textarea
            autoFocus
            value={reason}
            onChange={(e) => setReason(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                submit();
              }
            }}
            placeholder="her eyes look right; must look left at him"
            rows={3}
          />
        </label>
        <DialogFooter>
          <Button variant="outline" onClick={onCancel}>
            Cancel <Kbd>Esc</Kbd>
          </Button>
          <Button variant="destructive" disabled={!reason.trim()} onClick={submit}>
            Reject <Kbd className="border-0 bg-white/20 text-white">Enter</Kbd>
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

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

const KEYS = [
  ['J  K  or arrows', 'Move'],
  ['X', 'Select'],
  ['Shift + click, Shift + arrows', 'Select a range'],
  ['Cmd A', 'Select all in view'],
  ['A', 'Approve'],
  ['R', 'Reject (type the reason, Enter)'],
  ['Enter or Space', 'Open the detail view'],
  ['V', 'Flip old and new (detail view)'],
  ['1  2  3  4', 'Needs my approval, Approved, Rejected, All'],
  ['.', 'Refresh the filter'],
  ['U', 'Undo the last verdict'],
  ['S', 'Send rejects to agents'],
  ['Esc', 'Clear the selection, close'],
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
