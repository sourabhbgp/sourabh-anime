import { useLayoutEffect, useRef, useState } from 'react';
import { Kbd } from '@/components/ui/kbd';
import { Button } from '@/components/ui/button';

const BOX_W = 380;

/**
 * The reject reason box, opened next to the frame (or at the bottom of the detail view). Enter saves,
 * Shift+Enter is a new line, Esc cancels. In the empty box, 1 to 9 pick one of the last reasons used.
 */
export function ReasonBox({ frames, anchorId, inDetail, reasons, onCancel, onReject }) {
  const [text, setText] = useState('');
  const [pos, setPos] = useState(null);
  const ref = useRef(null);

  useLayoutEffect(() => {
    if (inDetail) return setPos({ position: 'fixed', left: `calc(50% - ${BOX_W / 2}px)`, bottom: 80 });
    const el = anchorId && document.querySelector(`[data-box="${CSS.escape(anchorId)}"]`);
    if (!el) return setPos({ position: 'fixed', left: `calc(50% - ${BOX_W / 2}px)`, top: '35%' });
    const r = el.getBoundingClientRect();
    const right = r.right + 12 + BOX_W < window.innerWidth;
    setPos({
      position: 'absolute',
      left: (right ? r.right + 12 : Math.max(12, r.left + r.width / 2 - BOX_W / 2)) + window.scrollX,
      top: (right ? r.top + 8 : r.bottom - 160) + window.scrollY,
    });
  }, [anchorId, inDetail]);

  const save = (reason) => reason.trim() && onReject(reason.trim());
  const onKey = (e) => {
    e.stopPropagation();
    if (e.key === 'Escape') {
      e.preventDefault();
      onCancel();
    } else if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      save(text);
    } else if (!text && /^[1-9]$/.test(e.key) && reasons[Number(e.key) - 1]) {
      e.preventDefault();
      save(reasons[Number(e.key) - 1]);
    }
  };

  if (!pos) return null;
  return (
    <div
      ref={ref}
      role="dialog"
      aria-label="Reject reason"
      data-reason-box
      className="z-50 grid gap-2 rounded-lg border bg-popover p-3 text-popover-foreground shadow-xl"
      style={{ ...pos, width: BOX_W }}
      onKeyDown={onKey}
    >
      <div className="flex items-baseline gap-2 text-sm">
        <span className="font-semibold">Reject {frames.length === 1 ? frames[0] : `${frames.length} frames`}</span>
        {frames.length > 1 && <span className="truncate text-xs text-muted-foreground">{frames.join(', ')}</span>}
      </div>
      <textarea
        autoFocus
        rows={2}
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="What is wrong? The fixer reads it as written."
        className="w-full resize-none rounded-md border bg-background px-2.5 py-2 text-sm outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50"
      />
      {!text && reasons.length > 0 && (
        <ol className="m-0 grid list-none gap-0.5 p-0 text-[13px]">
          {reasons.map((r, i) => (
            <li key={r}>
              <button className="flex w-full items-center gap-2 rounded px-1.5 py-1 text-left hover:bg-chip" onClick={() => save(r)}>
                <Kbd>{i + 1}</Kbd>
                <span className="truncate">{r}</span>
              </button>
            </li>
          ))}
        </ol>
      )}
      <div className="flex items-center justify-end gap-2 text-xs text-muted-foreground">
        <span className="mr-auto">Shift Enter: new line</span>
        <Button size="xs" variant="ghost" onClick={onCancel}>
          Cancel <Kbd>Esc</Kbd>
        </Button>
        <Button size="xs" variant="destructive" disabled={!text.trim()} onClick={() => save(text)}>
          Reject <Kbd className="border-0 bg-white/20 text-white">Enter</Kbd>
        </Button>
      </div>
    </div>
  );
}
