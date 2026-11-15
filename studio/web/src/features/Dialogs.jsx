import { useEffect, useMemo, useState } from 'react';
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle } from '@/components/ui/dialog';
import { Kbd } from '@/components/ui/kbd';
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
      <DialogContent className="rounded-lg sm:max-w-xl">
        <DialogHeader>
          <DialogTitle className="text-base">Add a board</DialogTitle>
          <DialogDescription>Folders with a konte.json that Studio does not watch yet.</DialogDescription>
        </DialogHeader>
        <div className="grid max-h-[50vh] gap-1 overflow-auto">
          {err && <p className="text-sm text-danger">{err}</p>}
          {list === null && !err && <p className="text-sm text-muted-foreground">Looking</p>}
          {list?.length === 0 && <p className="text-sm text-muted-foreground">No other board found.</p>}
          {list?.map((p) => (
            <button
              key={p}
              className="rounded px-3 py-2 text-left text-sm hover:bg-chip"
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

// The only list of keys (docs/plans/studio-ux.md 8).
const KEYS = [
  [
    'Move',
    [
      ['J  K, Right  Left', 'Next, previous frame'],
      ['Down  Up', 'Board: the picture below, above. Review: next, previous cut'],
      ['N', 'Next frame to review (wraps)'],
      ['Home  End', 'First, last frame'],
      ['G or Cmd K', 'Go to cut'],
    ],
  ],
  [
    'Judge',
    [
      ['A', 'Approve (the selection if any), then the next to review'],
      ['Shift A', 'Approve every frame of the cut that needs review, then the next cut'],
      ['R', 'Reject: type the reason, Enter. 1 to 9 pick a recent reason'],
      ['U or Cmd Z', 'Undo the last verdict'],
      ['S', 'Send rejects to agents'],
      ['H', 'Hold drawing (type why, Enter); again releases'],
    ],
  ],
  [
    'Select',
    [
      ['X', 'Select the focused frame'],
      ['C', 'Select every picture of the cut'],
      ['Shift J  K, Shift arrows', 'Extend the selection'],
      ['Shift click, Cmd click', 'Range, one more'],
      ['Cmd A', 'Select all in view'],
      ['Esc', 'Close a box, leave look closer, clear the selection, leave Review'],
    ],
  ],
  [
    'See more',
    [
      ['Enter', 'Review the cut'],
      ['Space', 'Look closer'],
      ['V', 'Flip old and new in place'],
      ['T', 'Cut text'],
      ['O', 'Camera marks'],
      ['=  or +,  -', 'Bigger, smaller pictures on the Board (1 to 8 columns)'],
      ['1  2  3  4', 'To review, Approved, Rejected, All'],
      ['.', 'Take in frames that arrived since'],
      ['?', 'This sheet'],
    ],
  ],
];

export function KeysDialog({ open, onClose }) {
  return (
    <Dialog open={open} onOpenChange={(o) => !o && onClose()}>
      <DialogContent className="rounded-lg sm:max-w-2xl" data-keys-sheet>
        <DialogHeader>
          <DialogTitle className="text-base">Keys</DialogTitle>
        </DialogHeader>
        <div className="grid grid-cols-2 gap-x-8 gap-y-4 text-[13px]">
          {KEYS.map(([group, rows]) => (
            <section key={group}>
              <h4 className="m-0 mb-1.5 text-[12px] font-normal text-muted-foreground">{group}</h4>
              <dl className="m-0 grid grid-cols-[auto_1fr] gap-x-4 gap-y-1">
                {rows.map(([k, d]) => (
                  <div key={k} className="contents">
                    <dt className="whitespace-nowrap">
                      <Kbd>{k}</Kbd>
                    </dt>
                    <dd className="m-0">{d}</dd>
                  </div>
                ))}
              </dl>
            </section>
          ))}
        </div>
      </DialogContent>
    </Dialog>
  );
}

/** G: one field; empty lists the scenes, "12" or "s1-12" lists matching cuts. Enter goes there. */
export function GoToDialog({ open, cuts, onClose, onGo }) {
  const [q, setQ] = useState('');
  const [i, setI] = useState(0);
  useEffect(() => {
    if (open) {
      setQ('');
      setI(0);
    }
  }, [open]);
  const items = useMemo(() => {
    const t = q.trim().toLowerCase();
    if (!t) {
      const out = [];
      for (const c of cuts) if (!out.length || out[out.length - 1].label !== c.scene) out.push({ id: c.id, label: c.scene, sub: `from ${c.id}` });
      return out.slice(0, 8);
    }
    return cuts
      .filter((c) => c.id.toLowerCase().includes(t) || c.id.toLowerCase().replace(/^s\d+-0*/, '') === t.replace(/^0+/, ''))
      .slice(0, 8)
      .map((c) => ({ id: c.id, label: c.id, sub: c.action.slice(0, 70) }));
  }, [q, cuts]);
  return (
    <Dialog open={open} onOpenChange={(o) => !o && onClose()}>
      <DialogContent showCloseButton={false} className="top-[20%] w-[420px] translate-y-0 gap-2 rounded-lg p-3 sm:max-w-[420px]" data-goto>
        <DialogTitle className="sr-only">Go to cut</DialogTitle>
        <input
          autoFocus
          value={q}
          onChange={(e) => (setQ(e.target.value), setI(0))}
          onKeyDown={(e) => {
            if (e.key === 'ArrowDown') (e.preventDefault(), setI((x) => Math.min(items.length - 1, x + 1)));
            else if (e.key === 'ArrowUp') (e.preventDefault(), setI((x) => Math.max(0, x - 1)));
            else if (e.key === 'Enter' && items[i]) (e.preventDefault(), onGo(items[i].id));
          }}
          placeholder="Cut, for example 12 or S1-12"
          className="h-9 w-full rounded border bg-background px-3 text-sm outline-none"
        />
        <div className="grid">
          {items.map((it, n) => (
            <button key={it.id + it.label} onClick={() => onGo(it.id)} className={`flex gap-3 rounded px-2 py-1.5 text-left text-[13px] ${n === i ? 'bg-chip' : ''}`}>
              <span className="font-medium">{it.label}</span>
              <span className="truncate text-muted-foreground">{it.sub}</span>
            </button>
          ))}
        </div>
      </DialogContent>
    </Dialog>
  );
}

/** The story konte.json points at, as plain text. */
export function StoryDialog({ text, onClose }) {
  return (
    <Dialog open={text != null} onOpenChange={(o) => !o && onClose()}>
      <DialogContent className="rounded-lg sm:max-w-2xl">
        <DialogHeader>
          <DialogTitle className="text-base">Story</DialogTitle>
        </DialogHeader>
        <div className="max-h-[70vh] overflow-auto text-sm leading-relaxed whitespace-pre-wrap">{text}</div>
      </DialogContent>
    </Dialog>
  );
}
