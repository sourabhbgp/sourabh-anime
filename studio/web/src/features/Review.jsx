import { useContext, useEffect, useRef, useState } from 'react';
import { cn } from '@/lib/utils';
import { DEBUG, getFrame, useFocusId, useFrame, useG } from '@/lib/store.js';
import { fullUrl, thumbUrl } from '@/lib/api.js';
import { Button } from '@/components/ui/button';
import { BoardCtx, Slot } from './Slot.jsx';
import { Picture } from './Picture.jsx';
import { cutWords, oldVersionOf } from './states.js';
import { usedIn } from './Board.jsx';

const TOP = 40;
const CUT_LINE = 36;
const CAPTION = 64;
const STATUS = 32;
const PAD = 16;
const SHEET = 336;
const GAP = 12;
const UNDER = 20;

function useWindow() {
  const [s, set] = useState({ w: window.innerWidth, h: window.innerHeight });
  useEffect(() => {
    const on = () => set({ w: window.innerWidth, h: window.innerHeight });
    window.addEventListener('resize', on);
    return () => window.removeEventListener('resize', on);
  }, []);
  return s;
}

/**
 * The fit rule (studio-ux.md 5): try every column count; the picture width is the smaller of the width split into
 * that many columns and the width that lets every row (picture + its 20 px line) fit the height; take the widest.
 */
export function fit(n, aspect, W, H) {
  const a = aspect[0] / aspect[1];
  let best = { cols: 1, w: 0 };
  for (let c = 1; c <= Math.max(1, n); c++) {
    const rows = Math.ceil(n / c);
    const byW = (W - (c - 1) * GAP) / c;
    const byH = ((H - (rows - 1) * GAP) / rows - UNDER) * a;
    const w = Math.floor(Math.min(byW, byH));
    if (w > best.w) best = { cols: c, w };
  }
  return best;
}

export function stageBox(win, sheet, navW = 0) {
  return { W: win.w - navW - 2 * PAD - (sheet ? SHEET : 0), H: win.h - TOP - CUT_LINE - CAPTION - STATUS - 2 * PAD };
}

/** One cut fills the window, pictures as big as fit, nothing scrolls. Replaces the board area only. */
export function Review({ cut: shownCut, rows, sheet, end, onEndAction, navW = 0, shapeOf }) {
  const ctx = useContext(BoardCtx);
  const win = useWindow();
  const focusId = useFocusId();
  // A ref is its own decision: Review shows the focused ref alone, in its own shape.
  const refPanel = shownCut?.refs ? shownCut.panels.find((p) => p.frame === focusId) || shownCut.panels[0] : null;
  const cut = refPanel ? { ...shownCut, panels: [refPanel] } : shownCut;
  const aspect = refPanel && shapeOf ? shapeOf(refPanel) : ctx.aspect;
  usePreloadNeighbours(shownCut, rows, ctx.boardId, refPanel?.frame);
  const { W, H } = stageBox(win, sheet, navW);
  const n = cut?.panels.length || 0;
  const { cols, w } = fit(n, aspect, W, H);
  if (end) {
    return (
      <main data-view="review" data-end="1" className="grid place-items-center" style={{ height: win.h - TOP - STATUS, paddingRight: sheet ? SHEET : 0 }}>
        <div className="text-center text-[15px]">
          <p className="m-0">{end.text}</p>
          {end.action && (
            <Button className="mt-4" onClick={onEndAction}>
              {end.action}
            </Button>
          )}
        </div>
      </main>
    );
  }
  if (!cut) return null;
  const { said, action } = cutWords(cut);
  return (
    <main data-view="review" data-review-cut={cut.id} className="flex flex-col" style={{ height: win.h - TOP - STATUS, paddingRight: sheet ? SHEET : 0 }}>
      {refPanel ? (
        <div className="flex h-9 shrink-0 items-baseline gap-3 overflow-hidden px-4 pt-2 whitespace-nowrap" data-review-ref={refPanel.frame || ''}>
          <span key={refPanel.frame} className="flash-id text-[18px] font-semibold">
            {refPanel.name || refPanel.frame}
          </span>
          <span className="truncate text-[14px] text-muted-foreground">{`${refPanel.kind === 'place' ? 'Place' : 'Character'}, ${usedIn(refPanel)}`}</span>
        </div>
      ) : (
        <div className="flex h-9 shrink-0 items-baseline gap-3 overflow-hidden px-4 pt-2 whitespace-nowrap">
          <span key={cut.id} className="flash-id text-[18px] font-semibold tabular">
            {cut.id}
          </span>
          <span className="truncate text-[14px] text-muted-foreground">
            {said && <span className="text-foreground">{said} </span>}
            {action}
          </span>
        </div>
      )}
      <div key={refPanel ? refPanel.frame : cut.id} className="cross-fade flex min-h-0 flex-1 items-center justify-center p-4" data-stage>
        <div className="grid justify-center" style={{ gridTemplateColumns: `repeat(${cols}, ${w}px)`, gap: GAP }}>
          {cut.panels.map((p) => (
            <Slot key={p.n} frame={p.frame} panel={p} cutId={cut.id} mode="review" number={n > 1 ? p.n : null} width={w} aspect={refPanel ? aspect : null} refSlot={!!refPanel} />
          ))}
        </div>
      </div>
      <Caption cut={cut} aspect={aspect} />
    </main>
  );
}

/** Fetch and decode the full pictures of the cut before and after this one (and nothing else). */
function usePreloadNeighbours(cut, rows, boardId, refFrame) {
  const kept = useRef([]);
  useEffect(() => {
    if (!cut || !rows) return;
    const i = rows.findIndex((c) => c.id === cut.id);
    const urls = [];
    const add = (p) => {
      const s = p?.frame && getFrame(p.frame);
      if (s?.v) urls.push(fullUrl(boardId, p.frame, s.v));
    };
    if (cut.refs) {
      // each ref is its own stop: the next and previous ref (or the cut after the last ref)
      const k = cut.panels.findIndex((p) => p.frame === refFrame);
      add(cut.panels[k - 1]);
      if (k + 1 < cut.panels.length) add(cut.panels[k + 1]);
      else for (const p of rows[i + 1]?.panels || []) add(p);
    } else {
      for (const c of [rows[i - 1], rows[i + 1]]) {
        if (c?.refs) add(c.panels.at(-1));
        else for (const p of c?.panels || []) add(p);
      }
    }
    kept.current = urls.map((u) => {
      const im = new Image();
      im.src = u;
      im.decode().catch(() => {});
      return im;
    });
    if (DEBUG) window.__studio.preloaded = urls;
  }, [cut, rows, boardId, refFrame]);
}

/** Three fixed lines about the focused frame: why it came back first, then the panel note. */
function Caption({ cut, aspect }) {
  const ctx = useContext(BoardCtx);
  const id = useFocusId();
  const s = useFrame(id);
  const panel = cut.panels.find((p) => p.frame === id);
  const lines = [];
  let thumb = null;
  if (s?.status === 'rejected') lines.push(<span className="text-danger">{`Rejected v${s.v}: ${s.reason}`}</span>);
  else if (s?.redrawn) {
    lines.push(<span className="text-danger">{`Rejected v${s.redrawn.v}: ${s.redrawn.reason}`}</span>);
    const note = s.versions.find((x) => x.v === s.v)?.note;
    if (note) lines.push(<span>{`Fixer on v${s.v}: ${note}`}</span>);
    thumb = s.redrawn.v;
  } else if (s?.changed) {
    lines.push(<span className="text-warning">{`Changed after you approved v${s.changed.v}. v${s.changed.v} is kept`}</span>);
    thumb = s.changed.v;
  }
  if (panel?.note) lines.push(<span className="text-muted-foreground">{panel.note}</span>);
  const ar = (aspect || ctx.aspect)[0] / (aspect || ctx.aspect)[1];
  return (
    <div className="flex h-16 shrink-0 gap-3 px-4 text-[13px] leading-5" data-caption>
      {thumb && (
        <button
          className="shrink-0 overflow-hidden rounded-[4px] bg-card"
          style={{ height: 56, width: Math.round(56 * ar), position: 'relative' }}
          onClick={() => ctx.actions.flip(id)}
          title={`v${thumb}, old. Click or V flips it in place`}
        >
          <Picture src={thumbUrl(ctx.boardId, id, thumb)} frame={id} v={thumb} />
        </button>
      )}
      <div className="line-clamp-3 min-w-0">
        {lines.map((l, i) => (
          <div key={i} className={cn(i === lines.length - 1 ? 'line-clamp-3' : 'truncate')}>
            {l}
          </div>
        ))}
      </div>
    </div>
  );
}

/** Space: the focused picture alone, full PNG, fit to the window; only the status line stays. */
export function LookCloser({ id }) {
  const ctx = useContext(BoardCtx);
  const s = useFrame(id);
  const flipped = useG((g) => g.flipped === id);
  if (!s?.v) return null;
  const v = flipped ? oldVersionOf(s) || s.v : s.v;
  return (
    <div className="fixed inset-x-0 top-0 bottom-8 z-40 grid place-items-center bg-background p-3" data-look-closer={id}>
      <div className={cn('relative size-full', flipped && 'outline-2 outline-offset-3 outline-danger')}>
        <Picture src={fullUrl(ctx.boardId, id, v)} frame={id} v={v} />
      </div>
    </div>
  );
}
