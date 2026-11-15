import { memo, useEffect, useState } from 'react';
import { allFrames, useG } from '@/lib/store.js';
import { Slot } from './Slot.jsx';
import { cutWords } from './states.js';

const PAD = 24;
const GAP = 12;

/** cols = clamp(floor((W - 48 + 12) / (minW + 12)), 2, 8); minW 280 landscape, 150 portrait (studio-ux.md 3). */
export function useColumns(aspect) {
  const minW = aspect[0] >= aspect[1] ? 280 : 150;
  const calc = () => Math.max(2, Math.min(8, Math.floor((window.innerWidth - 2 * PAD + GAP) / (minW + GAP))));
  const [cols, setCols] = useState(calc);
  useEffect(() => {
    const on = () => setCols(calc());
    window.addEventListener('resize', on);
    return () => window.removeEventListener('resize', on);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [minW]);
  return cols;
}

/**
 * The contact sheet: cuts flow left to right like words, each cut a joined strip of its pictures, never broken
 * across rows; time order, never dense. Every slot has its box from the start.
 */
export function Board({ rows, cols, filter, snap }) {
  return (
    <main data-view="board" className="grid px-6 pt-4 pb-8" style={{ gridTemplateColumns: `repeat(${cols}, minmax(0, 1fr))`, columnGap: GAP, rowGap: 28 }}>
      {rows.map((c, i) => (
        <CutBlock key={c.id} cut={c} cols={cols} filter={filter} snap={snap} sceneStart={i === 0 || rows[i - 1].scene !== c.scene} />
      ))}
      <Unplaced cols={cols} />
    </main>
  );
}

const CutBlock = memo(function CutBlock({ cut, cols, filter, snap, sceneStart }) {
  const n = cut.panels.length;
  const span = Math.max(1, Math.min(n, cols));
  const inner = Math.min(n, cols);
  const { said, action } = cutWords(cut);
  return (
    <>
      {sceneStart && <h2 className="col-span-full m-0 mt-6 text-[14px] font-semibold first:mt-0">{cut.scene}</h2>}
      <section id={`cut-${cut.id}`} data-cut-row={cut.id} className="min-w-0" style={{ gridColumn: `span ${span}` }}>
        <div className="mb-1.5 flex h-5 min-w-0 items-baseline gap-2.5 overflow-hidden whitespace-nowrap">
          <span className="text-[15px] font-semibold tabular">{cut.id}</span>
          <span className="truncate text-[13px] text-muted-foreground">
            {said && <span className="text-foreground">{said} </span>}
            {action}
          </span>
        </div>
        {n > 0 && (
          <div className="grid" style={{ gridTemplateColumns: `repeat(${inner}, minmax(0, 1fr))`, columnGap: 4, rowGap: 8 }}>
            {cut.panels.map((p) => (
              <Slot key={p.n} frame={p.frame} panel={p} cutId={cut.id} filter={filter} inSnap={!snap || snap.has(p.frame)} />
            ))}
          </div>
        )}
      </section>
    </>
  );
});

/** Pictures in the board's folders that no panel names: one muted line, the grid on demand. */
function Unplaced({ cols }) {
  const n = useG((g) => g.counts?.unplaced || 0);
  const [open, setOpen] = useState(false);
  if (!n) return null;
  const list = open ? [...allFrames().values()].filter((s) => !s.slotted && s.v) : [];
  return (
    <div className="col-span-full mt-4">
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
