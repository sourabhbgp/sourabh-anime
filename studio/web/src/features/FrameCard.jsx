import { createContext, memo, useContext } from 'react';
import { Check, Maximize2 } from 'lucide-react';
import { cn } from '@/lib/utils';
import { DEBUG, useFocused, useFrame, useSelected } from '@/lib/store.js';
import { thumbUrl } from '@/lib/api.js';
import { Overlay, Picture } from './Picture.jsx';

// Stable for the life of a board: never changes on a frame event, so cards do not re-render from it.
export const BoardCtx = createContext(null);

export const STATUS = {
  todo: { label: 'To draw', dot: 'bg-muted-foreground/40' },
  needs_approval: { label: 'Needs approval', dot: 'bg-primary' },
  approved: { label: 'Approved', dot: 'bg-success' },
  rejected: { label: 'Rejected', dot: 'bg-danger' },
};

export const FILTERS = [
  { key: 'needs', label: 'Needs my approval', status: 'needs_approval' },
  { key: 'approved', label: 'Approved', status: 'approved' },
  { key: 'rejected', label: 'Rejected', status: 'rejected' },
  { key: 'all', label: 'All', status: null },
];
export const matches = (filter, s) => filter === 'all' || (!!s && s.slotted && s.status === FILTERS.find((f) => f.key === filter).status);

export function statusLine(s) {
  if (!s) return 'No slot';
  if (s.status === 'rejected') return s.sent ? 'Rejected, waiting for redraw' : 'Rejected, not sent yet';
  if (s.status === 'needs_approval' && s.changed) return 'Changed after approval';
  if (s.status === 'needs_approval' && s.redrawn) return 'Needs approval, redrawn';
  return STATUS[s.status].label;
}

/** One picture slot of a cut. Listens to its own frame id only. */
export const FrameCard = memo(function FrameCard({ frame, panel, cutId, filter, inSnap }) {
  const ctx = useContext(BoardCtx);
  const s = useFrame(frame);
  const selected = useSelected(frame);
  const focused = useFocused(frame);
  if (DEBUG && frame) window.__studio.renders[frame] = (window.__studio.renders[frame] || 0) + 1;

  const aspect = `${ctx.aspect[0]} / ${ctx.aspect[1]}`;
  if (!frame) {
    return (
      <figure className="m-0 min-w-0">
        <div className="grid place-items-center rounded-md border-2 border-dashed text-sm text-muted-foreground" style={{ aspectRatio: aspect }}>
          No slot
        </div>
        <Note n={panel.n} note={panel.note} />
        <Status top={<span className="text-muted-foreground">No picture named in konte.json</span>} />
      </figure>
    );
  }

  const st = s?.status || 'todo';
  // In a filtered view the cut's other pictures and the frames already judged stay in place, dimmed.
  const dimmed = filter !== 'all' && (!inSnap || !matches(filter, s));
  const tag = s?.changed ? 'CHANGED AFTER APPROVAL' : s?.redrawn && st === 'needs_approval' ? 'REDRAWN' : null;
  const reasonLine =
    st === 'rejected' ? `"${s.reason}"` : s?.redrawn && st === 'needs_approval' ? `was: "${s.redrawn.reason}"` : s?.changed ? `Approved v${s.changed.v} is kept` : '';

  return (
    <figure className={cn('m-0 min-w-0 transition-opacity', dimmed && 'opacity-35')} data-frame={frame} data-cut={cutId} data-status={st}>
      <div
        role="button"
        tabIndex={-1}
        aria-label={`${frame}, ${statusLine(s)}`}
        onClick={(e) => ctx.actions.click(frame, e)}
        onDoubleClick={() => ctx.actions.open(frame)}
        className={cn(
          'group relative scroll-mt-[200px] overflow-hidden rounded-md',
          st === 'todo' ? 'border-2 border-dashed bg-transparent' : 'bg-mat',
          focused && 'outline-3 outline-offset-2 outline-primary',
          selected && 'ring-4 ring-primary/50 ring-inset',
        )}
        style={{ aspectRatio: aspect }}
        data-box={frame}
      >
        {st === 'todo' ? (
          <span className="absolute inset-0 grid place-items-center text-sm text-muted-foreground">to draw</span>
        ) : (
          <Picture src={thumbUrl(ctx.boardId, frame, s.v)} frame={frame} v={s.v} className={st === 'rejected' ? 'opacity-45' : ''} />
        )}
        <Overlay panel={panel} />
        {st === 'approved' && (
          <span className="absolute top-2 right-2 grid size-6 place-items-center rounded-full bg-success text-white shadow">
            <Check className="size-4" />
          </span>
        )}
        {s?.changed && <span className="absolute inset-x-0 top-0 h-1 bg-warning" />}
        {s?.v ? (
          <button
            type="button"
            onClick={(e) => (e.stopPropagation(), ctx.actions.open(frame))}
            className="absolute right-2 bottom-2 flex items-center gap-1 rounded-md bg-black/70 px-2 py-1 text-xs font-medium text-white opacity-80 hover:opacity-100"
            aria-label={`Open ${frame}`}
          >
            <Maximize2 className="size-3" /> Open
          </button>
        ) : null}
      </div>
      <Note n={panel.n} note={panel.note} />
      <Status
        top={
          <>
            <input
              type="checkbox"
              aria-label={`Select ${frame}`}
              checked={selected}
              disabled={!s?.v}
              onChange={() => {}}
              onClick={(e) => ctx.actions.check(frame, e)}
              className="size-3.5 accent-[var(--primary)]"
            />
            <span className="font-semibold">{frame}</span>
            <span className="w-8 shrink-0 text-muted-foreground tabular">{s?.v ? `v${s.v}` : ''}</span>
            <span className="flex min-w-0 items-center gap-1.5 truncate">
              <span className={cn('size-2 shrink-0 rounded-full', s?.changed ? 'bg-warning' : STATUS[st].dot)} />
              <span className="truncate">{statusLine(s)}</span>
            </span>
            {tag && <span className={cn('rounded px-1.5 text-[10px] font-semibold tracking-wide', s.changed ? 'bg-warning-soft text-warning' : 'bg-accent text-accent-foreground')}>{tag}</span>}
          </>
        }
        reason={reasonLine}
        reasonTone={st === 'rejected' ? 'text-danger' : 'text-muted-foreground'}
      />
    </figure>
  );
});

/** The panel's number and its note from konte.json (fixed text: it never changes height later). */
function Note({ n, note }) {
  return (
    <div className="mt-2 flex gap-2 text-[13px] leading-[19px] text-muted-foreground">
      <span className="grid size-5 shrink-0 place-items-center rounded-full bg-foreground text-[11px] font-semibold text-background">{n}</span>
      <span className="min-w-0">{note}</span>
    </div>
  );
}

/** Two fixed lines: a card never changes height when its status changes (zero layout shift). */
function Status({ top, reason = '', reasonTone = '' }) {
  return (
    <div className="mt-1 grid h-[42px] grid-rows-2 text-[13px] leading-[21px]">
      <div className="flex min-w-0 items-center gap-2 truncate">{top}</div>
      <div className={cn('truncate', reasonTone)} title={reason}>
        {reason}
      </div>
    </div>
  );
}
