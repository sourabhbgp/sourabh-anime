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

/** cols = clamp(floor((W - 48 + 12) / (minW + 12)), 2, 8); minW 280 landscape, 150 portrait (studio-ux.md 3). W = content width. */
export function useColumns(aspect, navW = 0) {
  const minW = aspect[0] >= aspect[1] ? 280 : 150;
  const calc = () => Math.max(2, Math.min(8, Math.floor((document.documentElement.clientWidth - navW - 2 * PAD + GAP) / (minW + GAP))));
  const [cols, setCols] = useState(calc);
  useEffect(() => {
    const on = () => setCols(calc());
    on(); // the board's aspect arrived (or changed), or the drawer opened or closed: recount now
    window.addEventListener('resize', on);
    return () => window.removeEventListener('resize', on);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [minW, navW]);
  return cols;
}

const REF_GAP = 12; // between refs of one row
const LABEL = 24; // "Characters", "Places"
const GROUP_GAP = 20;
const WAITS = 24; // the "Waits for" line under a gated scene's title

/**
 * The size of one ref (studio-cast-places-ux.md 4): every ref gets the same picture area, in its own shape.
 * a = width / height; usable = content width - 48.
 */
export function refSize(a, usable) {
  const two = usable >= 1132;
  const W2 = Math.min(720, two ? Math.floor((usable - REF_GAP) / 2) : usable);
  let w = Math.round(W2 * Math.sqrt(a / (16 / 9)));
  let h = Math.round(w / a);
  if (h > 560) {
    h = 560;
    w = Math.round(560 * a);
  }
  if (w > usable) {
    w = Math.floor(usable);
    h = Math.round(w / a);
  }
  return { w, h };
}

/**
 * The whole board's geometry, the way CSS grid would place it (row flow, never dense): cuts left to right,
 * a cut never broken across rows, a scene line where a scene starts. Every height follows from the column
 * count and the aspect, so rows that are not rendered still have their exact place.
 * A refs cut ("Characters and places") is laid out as its own section: Characters, then Places, each ref in its
 * own shape (shapeOf). A gated scene gets a "Waits for" line under its title; a collapsed one ({gate: true}) is
 * only that.
 */
export function layoutBoard(rows, cols, aspect, W, { gates = null, shapeOf = null } = {}) {
  const colW = (W - 2 * PAD - GAP * (cols - 1)) / cols;
  const a = aspect[0] / aspect[1];
  const items = [];
  const where = new Map(); // frame -> {item, c, k} or {item, ref}
  let y = TOP_PAD;
  let row = null;
  let used = 0;
  const close = () => {
    if (!row) return;
    y = row.top + row.height + ROW_GAP;
    row = null;
  };
  rows.forEach((cut, i) => {
    if (i === 0 || rows[i - 1].scene !== cut.scene || !!rows[i - 1].refs !== !!cut.refs) {
      close();
      const base = i === 0 ? SCENE - 40 : SCENE;
      const gate = !cut.refs && gates?.[cut.sceneKey];
      const gated = !!gate && !gate.open;
      const h = base + (gated ? WAITS : 0);
      items.push({ type: 'scene', top: y, height: h, base, name: cut.refs ? 'Step 1: Characters and places' : cut.scene, sceneKey: cut.sceneKey, gated, collapsed: !!cut.gate, key: `scene-${cut.id}` });
      y += h;
    }
    if (cut.gate) return; // a collapsed gated scene: its line only
    if (cut.refs) {
      layoutRefs(cut);
      return;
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

  function layoutRefs(cut) {
    const usable = W - 2 * PAD;
    const groups = [
      ['Characters', cut.panels.filter((p) => p.kind !== 'place')],
      ['Places', cut.panels.filter((p) => p.kind === 'place')],
    ].filter(([, list]) => list.length);
    groups.forEach(([label, list], gi) => {
      if (gi > 0) y += GROUP_GAP;
      items.push({ type: 'label', top: y, height: LABEL, name: label, key: `label-${cut.id}-${label}` });
      y += LABEL;
      let r = null;
      let x = 0;
      for (const p of list) {
        const [sw, sh] = shapeOf ? shapeOf(p) : [16, 9];
        const { w, h } = refSize(sw / sh, usable);
        if (!r || x + w > usable + 0.5) {
          if (r) y = r.top + r.height + ROW_GAP;
          r = { type: 'refs', top: y, height: 0, refs: [], key: `refs-${cut.id}-${p.n}` };
          items.push(r);
          x = 0;
        }
        const box = { x: PAD + x, w, h, p, cut };
        r.refs.push(box);
        r.height = Math.max(r.height, CUT_LINE + h + UNDER);
        if (p.frame && !where.has(p.frame)) where.set(p.frame, { item: r, ref: box });
        x += w + REF_GAP;
      }
      y = r.top + r.height;
    });
    y += ROW_GAP;
  }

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
export function Board({ rows, cols, aspect, filter, snap, apiRef, gates, shapeOf, shapesKey, waitLine }) {
  const mainRef = useRef(null);
  const [W, setW] = useState(() => document.documentElement.clientWidth);
  useLayoutEffect(() => {
    const ro = new ResizeObserver(() => setW(mainRef.current?.clientWidth || document.documentElement.clientWidth));
    if (mainRef.current) ro.observe(mainRef.current);
    return () => ro.disconnect();
  }, []);
  // shapesKey changes when a ref's picture lands in another shape: that ref's row reflows once.
  // eslint-disable-next-line react-hooks/exhaustive-deps
  const lay = useMemo(() => layoutBoard(rows, cols, aspect, W, { gates, shapeOf }), [rows, cols, aspect, W, gates, shapesKey]);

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
        if (w.ref) {
          const top = base + w.item.top + CUT_LINE;
          return { left: w.ref.x, top, width: w.ref.w, height: w.ref.h, cutTop: base + w.item.top, cutBottom: top + w.ref.h + UNDER };
        }
        const r = Math.floor(w.k / w.c.inner);
        const col = w.k % w.c.inner;
        const top = base + w.item.top + CUT_LINE + r * (w.c.picH + UNDER + INNER_ROW);
        return { left: w.c.x + col * (w.c.picW + INNER), top, width: w.c.picW, height: w.c.picH, cutTop: base + w.item.top, cutBottom: base + w.item.top + w.c.h };
      },
      /** Page top of a scene's line (a collapsed gated scene has no frame to focus). */
      sceneTop(key) {
        const it = lay.items.find((x) => x.type === 'scene' && x.sceneKey === key);
        const el = mainRef.current;
        return it && el ? el.getBoundingClientRect().top + window.scrollY + it.top : null;
      },
    }),
    [lay],
  );

  return (
    <>
      <main ref={mainRef} data-view="board" data-cuts-total={rows.filter((c) => !c.gate).length} data-slots-total={lay.where.size} className="relative" style={{ height: lay.height }}>
        {lay.items.slice(range[0], range[1]).map((it) =>
          it.type === 'scene' ? (
            <div key={it.key} className="absolute" style={{ top: it.top, height: it.height, left: PAD, right: PAD }} data-scene-line={it.sceneKey} data-gated={it.gated ? (it.collapsed ? 'collapsed' : '1') : '0'}>
              <h2 className={`m-0 flex items-end text-[14px] font-semibold ${it.gated ? 'text-muted-foreground' : ''}`} style={{ height: it.base - 12 }}>
                {it.name}
              </h2>
              {it.gated && waitLine?.(it.sceneKey)}
            </div>
          ) : it.type === 'label' ? (
            <div key={it.key} className="absolute flex items-center text-[12px] text-muted-foreground" style={{ top: it.top, height: it.height, left: PAD }} data-ref-group={it.name}>
              {it.name}
            </div>
          ) : it.type === 'refs' ? (
            <RefRow key={it.key} item={it} filter={filter} snap={snap} />
          ) : (
            <Row key={it.key} item={it} filter={filter} snap={snap} />
          ),
        )}
      </main>
      <Unplaced cols={cols} />
    </>
  );
}

/** One row of refs: each ref is its name, the scenes it is used in, then its picture in its own shape. */
const RefRow = memo(function RefRow({ item, filter, snap }) {
  return item.refs.map((b) => (
    <section key={b.p.n} data-ref-row={b.p.frame || ''} className="absolute min-w-0" style={{ top: item.top, left: b.x, width: b.w }}>
      <div className="mb-1.5 flex h-5 min-w-0 items-baseline gap-2.5 overflow-hidden whitespace-nowrap">
        <span className="truncate text-[15px] font-semibold">{b.p.name || b.p.frame}</span>
        <span className="shrink-0 text-[13px] text-muted-foreground">{usedIn(b.p)}</span>
      </div>
      <Slot frame={b.p.frame} panel={b.p} cutId={b.cut.id} filter={filter} inSnap={!snap || snap.has(b.p.frame)} width={b.w} aspect={[b.w, b.h]} full refSlot />
    </section>
  ));
});

/** "every scene", "Scene 1", "Scenes 1, 2" (scene keys S1, S2; other names as written). */
export function usedIn(p) {
  const list = p.scenes || [];
  if (!list.length) return 'every scene';
  const nums = list.map((x) => String(x).match(/^s(\d+)$/i)?.[1] || x);
  return `${nums.length === 1 ? 'Scene' : 'Scenes'} ${nums.join(', ')}`;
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
