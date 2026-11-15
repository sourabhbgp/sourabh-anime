import { useEffect, useState } from 'react';
import { cn } from '@/lib/utils';
import { useFocusId, useFrame, useG, useGlobal } from '@/lib/store.js';
import { Button } from '@/components/ui/button';
import { Kbd } from '@/components/ui/kbd';
import { words } from './states.js';

const TONE = { normal: 'text-foreground', muted: 'text-muted-foreground', amber: 'text-warning', red: 'text-danger', green: 'text-success' };

/**
 * The 32 px line at the bottom: where he is (left), what he just did (right), "? keys". While anything is
 * selected it becomes the selection bar, same place, same height.
 */
export function StatusLine({ cutOf, onApprove, onReject, onClear, onKeys, navW = 0 }) {
  const sel = useG((g) => g.selCount || 0);
  return (
    <footer style={{ left: navW }} className={cn('fixed right-0 bottom-0 z-30 flex h-8 items-center gap-4 border-t px-4 text-[13px]', sel ? 'bg-primary/14' : 'bg-card')} data-status-line>
      {sel ? (
        <>
          <span className="font-semibold tabular" data-selected-count>
            {sel} selected
          </span>
          <Button size="xs" variant="ghost" onClick={onApprove}>
            <Kbd>A</Kbd> approve
          </Button>
          <Button size="xs" variant="ghost" onClick={onReject}>
            <Kbd>R</Kbd> reject with one reason
          </Button>
          <Button size="xs" variant="ghost" onClick={onClear}>
            <Kbd>Esc</Kbd> clear
          </Button>
          <span className="flex-1" />
          <Message />
        </>
      ) : (
        <>
          <Where cutOf={cutOf} />
          <span className="flex-1" />
          <Message />
        </>
      )}
      <button className="text-muted-foreground hover:text-foreground" onClick={onKeys}>
        ? keys
      </button>
    </footer>
  );
}

function Where({ cutOf }) {
  const id = useFocusId();
  const s = useFrame(id);
  const cut = id ? cutOf.get(id) : null;
  if (!id || !cut) return <span />;
  const n = cut.panels.findIndex((p) => p.frame === id) + 1;
  if (cut.refs) {
    // a ref: its name replaces the cut id and "1 of 3"
    return (
      <span className="flex min-w-0 items-center gap-3 truncate tabular" data-where={id}>
        <span className="font-semibold">{cut.panels[n - 1]?.name || id}</span>
        <span>
          {id}
          {s?.v > 1 ? ` v${s.v}` : ''}
        </span>
        <span className="text-muted-foreground" data-where-state>
          {words(s)}
        </span>
      </span>
    );
  }
  return (
    <span className="flex min-w-0 items-center gap-3 truncate tabular" data-where={id}>
      <span className="font-semibold">{cut.id}</span>
      {cut.panels.length > 1 && (
        <span className="text-muted-foreground">
          {n} of {cut.panels.length}
        </span>
      )}
      <span>
        {id}
        {s?.v > 1 ? ` v${s.v}` : ''}
      </span>
      <span className="text-muted-foreground" data-where-state>
        {words(s)}
      </span>
    </span>
  );
}

/** One message at a time; it dims after 4 s and stays until the next one. */
function Message() {
  const g = useGlobal();
  const [dim, setDim] = useState(false);
  useEffect(() => {
    setDim(false);
    if (!g.msg) return undefined;
    const t = setTimeout(() => setDim(true), 4000);
    return () => clearTimeout(t);
  }, [g.msg]);
  if (!g.msg) {
    return (
      <span className="flex w-[min(620px,48vw)] shrink-0 items-center gap-3 overflow-hidden text-muted-foreground" data-message="">
        <span>
          <Kbd>A</Kbd> approve
        </span>
        <span>
          <Kbd>R</Kbd> reject
        </span>
        <span>
          <Kbd>Enter</Kbd> review
        </span>
        <span>
          <Kbd>Space</Kbd> look closer
        </span>
      </span>
    );
  }
  return (
    <span className={cn('flex w-[min(620px,48vw)] shrink-0 items-center gap-3 overflow-hidden transition-opacity', TONE[g.msg.tone], dim && 'opacity-60')} data-message={g.msg.text}>
      <span className="min-w-0 truncate">{g.msg.text}</span>
      {g.msg.undo && (
        <span className="text-muted-foreground">
          <Kbd>U</Kbd> undo
        </span>
      )}
    </span>
  );
}
