import { createContext, memo, useContext, useEffect, useRef, useState } from 'react';
import { Check } from 'lucide-react';
import { cn } from '@/lib/utils';
import { DEBUG, useFocused, useFrame, useG, useSelected } from '@/lib/store.js';
import { fullUrl, thumbUrl } from '@/lib/api.js';
import { Overlay, Picture } from './Picture.jsx';
import { whenNear } from '@/lib/lazy.js';
import { look, matches } from './states.js';

// Stable for the life of a board: never changes on a frame event, so slots do not re-render from it.
export const BoardCtx = createContext(null);


/**
 * One picture slot: the picture in its reserved box, then a fixed-height line under it (strip and words).
 * mode "board": thumbnail, 24 px under it. mode "review": full PNG, number, 20 px under it.
 */
export const Slot = memo(function Slot({ frame, panel, cutId, filter = 'all', inSnap = true, mode = 'board', number = null, width = null, height = null, aspect = null, full = false, refSlot = false }) {
  const ctx = useContext(BoardCtx);
  const s = useFrame(frame);
  const selected = useSelected(frame);
  const focused = useFocused(frame);
  // Page-wide switches, picked so a slot re-renders only when its own answer changes.
  const flipped = useG((g) => !!frame && g.flipped === frame);
  const marks = useG((g) => g.marks);
  const anySelected = useG((g) => (g.selCount || 0) > 0);
  const [failed, setFailed] = useState(false);
  const [fresh, setFresh] = useState(false);
  const lastV = useRef(s?.v || 0);
  // Lazy: the board thumbnail is fetched only when the box comes within about a screen of the view.
  const boxRef = useRef(null);
  const [near, setNear] = useState(mode === 'review');
  useEffect(() => (near ? undefined : whenNear(boxRef.current, () => setNear(true))), [near]);
  if (DEBUG && frame) window.__studio.renders[frame] = (window.__studio.renders[frame] || 0) + 1;

  // Arrival: a 1 px indigo outline for 1.5 s when a picture lands (first or redraw).
  useEffect(() => {
    if (!s?.v || s.v === lastV.current) return undefined;
    lastV.current = s.v;
    setFresh(true);
    const t = setTimeout(() => setFresh(false), 1500);
    return () => clearTimeout(t);
  }, [s?.v]);

  // A ref has its own shape (aspect prop); a scene slot has the board's.
  const ar = aspect || ctx.aspect;
  const ratio = `${ar[0]} / ${ar[1]}`;
  const lk = look(s);
  const dimmed = (filter !== 'all' && (!inSnap || !matches(filter, s))) || lk.dim;
  const oldV = flipped ? s?.redrawn?.v || s?.changed?.v || (s?.v > 1 ? s.v - 1 : null) : null;
  const showV = oldV || s?.v;
  const src = !frame || !s?.v || !near ? null : mode === 'review' || full ? fullUrl(ctx.boardId, frame, showV) : thumbUrl(ctx.boardId, frame, showV);
  const lineH = mode === 'review' ? 20 : 24;

  return (
    <figure
      className="group/slot m-0 min-w-0"
      style={width ? { width } : undefined}
      data-frame={frame || ''}
      data-cut={cutId}
      data-status={s?.v ? s.status : 'todo'}
      data-look={lk.key}
      data-dim={dimmed ? '1' : '0'}
      data-flipped={flipped ? '1' : '0'}
      data-selected={selected ? '1' : '0'}
    >
      <div
        ref={boxRef}
        role={frame ? 'button' : undefined}
        tabIndex={-1}
        aria-label={frame || 'no picture named'}
        data-box={frame || undefined}
        onClick={frame ? (e) => ctx.actions.click(frame, e) : undefined}
        onDoubleClick={frame ? () => ctx.actions.open(frame) : undefined}
        className={cn(
          'relative rounded-[4px] transition-opacity',
          !frame ? 'border border-dotted border-white/25' : !s?.v ? 'border border-dashed border-white/22 bg-transparent' : 'bg-card',
          dimmed && (lk.dim ? 'opacity-40' : 'opacity-45'),
          focused && 'outline-2 outline-offset-3 outline-foreground',
          flipped && 'outline-2 outline-offset-3 outline-danger',
          fresh && !focused && !flipped && 'outline-1 outline-offset-1 outline-primary',
        )}
        style={{ aspectRatio: ratio }}
      >
        {src && <Picture src={src} frame={frame} v={showV} onFail={setFailed} />}
        {src && <span className="pointer-events-none absolute inset-0 rounded-[4px] shadow-[inset_0_0_0_1px_rgb(255_255_255/0.08)]" />}
        {marks && !refSlot && <Overlay panel={panel} />}
        {flipped && <span className="absolute top-1.5 left-1.5 rounded bg-danger px-1.5 py-0.5 text-[11px] font-medium text-white">v{oldV}, old</span>}
        {selected && (
          <>
            <span className="pointer-events-none absolute inset-0 rounded-[4px] bg-primary/12 shadow-[inset_0_0_0_2px_var(--primary)]" />
            <span className="absolute top-1.5 left-1.5 grid size-[18px] place-items-center rounded-[4px] bg-primary text-primary-foreground" onClick={(e) => ctx.actions.check(frame, e)}>
              <Check className="size-3.5" strokeWidth={3} />
            </span>
          </>
        )}
        {frame && !!s?.v && !selected && !flipped && (
          <span
            role="checkbox"
            aria-checked="false"
            aria-label={`Select ${frame}`}
            onClick={(e) => ctx.actions.check(frame, e)}
            className={cn('absolute top-1.5 left-1.5 size-[18px] rounded-[4px] border-2 border-white/70 bg-black/30', anySelected ? 'block' : 'hidden group-hover/slot:block')}
          />
        )}
      </div>
      <Under mode={mode} number={number} lk={lk} frame={frame} failed={failed} h={lineH} />
    </figure>
  );
});

/** Fixed height under every picture, reserved even when empty: a verdict never changes a height. */
function Under({ mode, number, lk, frame, failed, h }) {
  const strip = lk.strip && (
    <span key={lk.key} className={cn('strip-wipe block h-[3px] min-w-0 flex-1 rounded-full', lk.dashed ? 'strip-dashed' : lk.strip.startsWith('text-') ? 'bg-current' : lk.strip, lk.strip.startsWith('text-') && lk.strip)} />
  );
  const line = !frame ? 'no picture named' : failed ? 'could not load, retrying' : lk.line;
  if (mode === 'review') {
    return (
      <div className="flex items-center gap-2" style={{ height: h }}>
        {number != null && <span className="w-4 text-[12px] text-muted-foreground tabular">{number}</span>}
        {strip || <span className="flex-1" />}
        {lk.vLabel && <span className="text-[11px] font-medium text-primary tabular">{lk.vLabel}</span>}
      </div>
    );
  }
  return (
    <div className="grid" style={{ height: h, gridTemplateRows: '10px 14px' }}>
      <div className="flex items-end gap-1.5 pb-px">
        {strip || <span className="flex-1" />}
        {lk.vLabel && <span className="text-[10px] leading-none font-medium text-primary tabular">{lk.vLabel}</span>}
      </div>
      <div className={cn('truncate text-[12px] leading-[14px]', failed ? 'text-warning' : lk.lineTone || 'text-muted-foreground')} title={line}>
        {line}
      </div>
    </div>
  );
}
