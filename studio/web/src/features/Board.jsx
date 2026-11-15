import { memo, useEffect, useImperativeHandle, useLayoutEffect, useMemo, useRef, useState } from 'react';
import { allFrames, useG } from '@/lib/store.js';
import { NO_VIRTUAL } from '@/lib/lazy.js';
import { Slot } from './Slot.jsx';
import { cutWords } from './states.js';

const PAD = 24; // page padding
const GAP = 12; // between columns
const INNER = 4; // between the pictures of one cut
const INNER_ROW = 8; // when a cut wraps inside its row
const ROW_GAP = 28;
const CUT_LINE = 26; // 20 px line + 6 px
const UNDER = 24; // strip + line under every picture
const SCENE = 64; // a scene line, 40 px above it
const TOP_PAD = 16;

/** cols = clamp(floor((W - 48 + 12) / (minW + 12)), 2, 8); minW 280 landscape, 150 portrait (studio-ux.md 3). */
export function useColumns(aspect) {
  const minW = aspect[0] >= aspect[1] ? 280 : 150;
  const calc = () => Math.max(2, Math.min(8, Math.floor((document.documentElement.clientWidth - 2 * PAD + GAP) / (minW + GAP))));
  const [cols, setCols] = useState(calc);
  useEffect(() => {
    const on = () => setCols(calc());
    on(); // the board's aspect arrived (or changed): recount now
    window.addEventListener('resize', on);
    return () => window.removeEventListener('resize', on);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [minW]);
  return cols;
}

/**
 * The whole board's geometry, the way CSS grid would place it (row flow, never dense): cuts left to right,
 * a cut never broken across rows, a scene line where a scene starts. Every height follows from the column
 * count and the aspect, so rows that are not rendered still have their exact place.
 */
export function layoutBoard(rows, cols, aspect, W) {
  const colW = (W - 2 * PAD - GAP * (cols - 1)) / cols;
  const a = aspect[0] / aspect[1];
  const items = [];
  const where = new Map(); // frame -> {item, cut, p}
  let y = TOP_PAD;
  let row = null;
  let used = 0;
  const close = () => {
    if (!row) return;
    y = row.top + row.height + ROW_GAP;
    row = null;
  };
  rows.forEach((cut, i) => {
    if (i === 0 || rows[i - 1].scene !== cut.scene) {
      close();
      const h = i === 0 ? SCENE - 40 : SCENE;
      items.push({ type: 'scene', top: y, height: h, name: cut.scene, key: `scene-${cut.id}` });
      y += h;
    }
    const n = cut.panels.length;
    const span = Math.max(1, Math.min(n, cols));
    const inner = Math.max(1, Math.min(n, cols));
    const innerRows = n ? Math.ceil(n / inner) : 0;
    if (!row || used + span > cols) {
      close();
      row = { type: 'cuts', top: y, height: 0, cuts: [], key: `row-${cut.id}` };
      items.push(row);
      used = 0;
    }
    const w = colW * span + GAP * (span - 1);
    const picW = (w - INNER * (inner - 1)) / inner;
    const picH = picW / a;
    const h = CUT_LINE + (innerRows ? innerRows * (picH + UNDER) + (innerRows - 1) * INNER_ROW : 0);
    const c = { cut, x: PAD + used * (colW + GAP), w, h, inner, picW, picH };
    row.cuts.push(c);
    row.height = Math.max(row.height, h);
    cut.panels.forEach((p, k) => p.frame && !where.has(p.frame) && where.set(p.frame, { item: row, c, k }));
    used += span;
  });
  close();
  return { items, where, height: y, colW };
}

/** Index of the first item whose bottom is below `y` (items are in top order). */
function firstBelow(items, y) {
  let lo = 0;
  let hi = items.length;
  while (lo < hi) {
    const m = (lo + hi) >> 1;
    if (items[m].top + items[m].height < y) lo = m + 1;
    else hi = m;
  }
  return lo;
}

/**
 * The contact sheet. Only the rows in view plus about two screens above and below are rendered; every other
 * row keeps its exact place, so scrolling, arrivals and focus moves never shift anything.
 */
export function Board({ rows, cols, aspect, filter, snap, apiRef }) {
  const mainRef = useRef(null);
  const [W, setW] = useState(() => document.documentElement.clientWidth);
  useLayoutEffect(() => {
    const ro = new ResizeObserver(() => setW(mainRef.current?.clientWidth || document.documentElement.clientWidth));
    if (mainRef.current) ro.observe(mainRef.current);
    return () => ro.disconnect();
  }, []);
  const lay = useMemo(() => layoutBoard(rows, cols, aspect, W), [rows, cols, aspect, W]);

  const [range, setRange] = useState([0, 0]);
  const compute = () => {
    const el = mainRef.current;
    if (!el) return;
    if (NO_VIRTUAL) return setRange([0, lay.items.length]);
    const top = el.getBoundingClientRect().top; // main's top in the viewport
    const vh = window.innerHeight;
    const from = firstBelow(lay.items, -top - 2 * vh);
    let to = from;
    while (to < lay.items.length && lay.items[to].top < -top + vh + 2 * vh) to++;
    setRange((r) => (r[0] === from && r[1] === to ? r : [from, to]));
  };
  useLayoutEffect(compute, [lay]);
  useEffect(() => {
    let raf = 0;
    const on = () => {
      if (!raf) raf = requestAnimationFrame(() => ((raf = 0), compute()));
    };
    window.addEventListener('scroll', on, { passive: true });
    window.addEventListener('resize', on);
    return () => {
      window.removeEventListener('scroll', on);
      window.removeEventListener('resize', on);
      cancelAnimationFrame(raf);
    };
  });

  // For focus moves, Up and Down and Go to cut: the place of any frame, rendered or not (page coordinates).
  useImperativeHandle(
    apiRef,
    () => ({
      boxOf(id) {
        const w = lay.where.get(id);
        const el = mainRef.current;
        if (!w || !el) return null;
        const base = el.getBoundingClientRect().top + window.scrollY;
        const r = Math.floor(w.k / w.c.inner);
        const col = w.k % w.c.inner;
        const top = base + w.item.top + CUT_LINE + r * (w.c.picH + UNDER + INNER_ROW);
        return { left: w.c.x + col * (w.c.picW + INNER), top, width: w.c.picW, height: w.c.picH, cutTop: base + w.item.top, cutBottom: base + w.item.top + w.c.h };
      },
    }),
    [lay],
  );

  return (
    <>
      <main ref={mainRef} data-view="board" data-cuts-total={rows.length} data-slots-total={lay.where.size} className="relative" style={{ height: lay.height }}>
        {lay.items.slice(range[0], range[1]).map((it) =>
          it.type === 'scene' ? (
            <h2 key={it.key} className="absolute m-0 flex items-end text-[14px] font-semibold" style={{ top: it.top, height: it.height - 12, left: PAD }}>
              {it.name}
            </h2>
          ) : (
            <Row key={it.key} item={it} filter={filter} snap={snap} />
          ),
        )}
      </main>
      <Unplaced cols={cols} />
    </>
  );
}

const Row = memo(function Row({ item, filter, snap }) {
  return item.cuts.map((c) => <CutBlock key={c.cut.id} c={c} top={item.top} filter={filter} snap={snap} />);
});

const CutBlock = memo(function CutBlock({ c, top, filter, snap }) {
  const { cut, inner } = c;
  const { said, action } = cutWords(cut);
  return (
    <section id={`cut-${cut.id}`} data-cut-row={cut.id} className="absolute min-w-0" style={{ top, left: c.x, width: c.w, height: c.h }}>
      <div className="mb-1.5 flex h-5 min-w-0 items-baseline gap-2.5 overflow-hidden whitespace-nowrap">
        <span className="text-[15px] font-semibold tabular">{cut.id}</span>
        <span className="truncate text-[13px] text-muted-foreground">
          {said && <span className="text-foreground">{said} </span>}
          {action}
        </span>
      </div>
      {cut.panels.length > 0 && (
        <div className="grid" style={{ gridTemplateColumns: `repeat(${inner}, ${c.picW}px)`, columnGap: INNER, rowGap: INNER_ROW }}>
          {cut.panels.map((p) => (
            <Slot key={p.n} frame={p.frame} panel={p} cutId={cut.id} filter={filter} inSnap={!snap || snap.has(p.frame)} />
          ))}
        </div>
      )}
    </section>
  );
});

/** Pictures in the board's folders that no panel names: one muted line, the grid on demand. */
function Unplaced({ cols }) {
  const n = useG((g) => g.counts?.unplaced || 0);
  const [open, setOpen] = useState(false);
  if (!n) return null;
  const list = open ? [...allFrames().values()].filter((s) => !s.slotted && s.v) : [];
  return (
    <div className="px-6 pt-2 pb-8">
      <p className="m-0 text-[13px] text-muted-foreground">
        {n === 1 ? '1 picture is' : `${n} pictures are`} not on the sheet{' '}
        <button className="ml-3 text-foreground underline-offset-2 hover:underline" onClick={() => setOpen((o) => !o)}>
          {open ? 'Hide' : 'Show'}
        </button>
      </p>
      {open && (
        <div className="mt-3 grid gap-3" style={{ gridTemplateColumns: `repeat(${cols}, minmax(0, 1fr))` }}>
          {list.map((s) => (
            <Slot key={s.id} frame={s.id} panel={{ n: '' }} cutId="" />
          ))}
        </div>
      )}
    </div>
  );
}
