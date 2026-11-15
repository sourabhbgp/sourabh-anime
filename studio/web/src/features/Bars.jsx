import { memo } from 'react';
import { allFrames, useGlobal } from '@/lib/store.js';
import { Button } from '@/components/ui/button';
import { Kbd } from '@/components/ui/kbd';
import { FrameCard } from './FrameCard.jsx';

/** Fixed to the bottom of the window, so it never moves the board. */
export function SelectionBar({ onApprove, onReject, onAll }) {
  const g = useGlobal();
  const n = g.selCount || 0;
  return (
    <div className="fixed inset-x-0 bottom-0 z-30 flex h-14 items-center gap-3 border-t bg-background/95 px-4 backdrop-blur lg:px-6">
      {n ? (
        <>
          <span className="w-24 text-sm font-semibold tabular">{n} selected</span>
          <Button size="sm" onClick={onApprove}>
            Approve all <Kbd className="border-0 bg-primary-foreground/20 text-primary-foreground">A</Kbd>
          </Button>
          <Button size="sm" variant="outline" onClick={onReject}>
            Reject with one reason <Kbd>R</Kbd>
          </Button>
          <span className="text-sm text-muted-foreground">
            Clear <Kbd>Esc</Kbd>
          </span>
        </>
      ) : null}
      <div className="ml-auto flex items-center gap-4 text-[13px] text-muted-foreground">
        <Key k="A">approve</Key>
        <Key k="R">reject</Key>
        <Key k="J K">move</Key>
        <Key k="N">next to review</Key>
        <Key k="X">select</Key>
        <Key k="C">whole cut</Key>
        <Key k="Enter">open</Key>
        <Key k="U">undo</Key>
        <Button size="sm" variant="ghost" onClick={onAll} className="hidden xl:inline-flex">
          Select all in view <Kbd>Cmd A</Kbd>
        </Button>
        <Key k="?">all keys</Key>
      </div>
    </div>
  );
}

function Key({ k, children }) {
  return (
    <span className="flex items-center gap-1 whitespace-nowrap">
      <Kbd>{k}</Kbd>
      {children}
    </span>
  );
}

/** Pictures in frames/ that no panel names: shown, not counted, never lost. */
export const Unplaced = memo(function Unplaced() {
  const g = useGlobal();
  if (!g.counts?.unplaced) return null;
  const list = [...allFrames().values()].filter((s) => !s.slotted && s.v);
  return (
    <section className="px-4 py-6 lg:px-6">
      <h2 className="m-0 text-sm font-semibold">Unplaced</h2>
      <p className="mt-1 mb-4 text-sm text-muted-foreground">In frames/ but not named by any panel in konte.json. Not counted.</p>
      <div className="grid gap-4 [grid-template-columns:repeat(auto-fill,minmax(300px,1fr))]">
        {list.map((s) => (
          <FrameCard key={s.id} frame={s.id} panel={{ n: '', note: 'not in the sheet' }} cutId="" filter="all" inSnap />
        ))}
      </div>
    </section>
  );
});
