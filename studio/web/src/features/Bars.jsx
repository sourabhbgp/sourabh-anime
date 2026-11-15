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
            Approve <Kbd className="border-0 bg-primary-foreground/20 text-primary-foreground">A</Kbd>
          </Button>
          <Button size="sm" variant="outline" onClick={onReject}>
            Reject with one reason <Kbd>R</Kbd>
          </Button>
        </>
      ) : (
        <span className="text-sm text-muted-foreground">Click a picture, or move with J and K. A approves, R rejects, Enter opens it.</span>
      )}
      <div className="ml-auto flex items-center gap-2 text-sm">
        <Button size="sm" variant="ghost" onClick={onAll}>
          Select all in view <Kbd>Cmd A</Kbd>
        </Button>
        <span className="text-muted-foreground">
          Clear <Kbd>Esc</Kbd>
        </span>
        <span className="text-muted-foreground">
          Keys <Kbd>?</Kbd>
        </span>
      </div>
    </div>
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
      <div className="flex flex-wrap gap-4">
        {list.map((s) => (
          <FrameCard key={s.id} frame={s.id} panel={{ n: '', note: 'not in the sheet' }} cutId="" filter="all" inSnap />
        ))}
      </div>
    </section>
  );
});
