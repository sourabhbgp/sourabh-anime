import { useLayoutEffect, useState } from 'react';
import { Kbd } from '@/components/ui/kbd';
import { Button } from '@/components/ui/button';

const BOX_W = 380;
const BOX_H = 300;
const STATUS = 32;

/**
 * The reject box (studio-ux.md 6): under the focused picture, left edges aligned, over the page (nothing moves);
 * above it if there is no room below; else 8 px above the status line. With a selection: centred above the bar.
 * Enter rejects, Shift+Enter is a new line, Esc cancels; while empty, 1 to 9 reject with a recent reason.
 */
export function ReasonBox({ frames, anchorId, selection, reasons, onCancel, onReject }) {
  const [text, setText] = useState('');
  const [pos, setPos] = useState(null);

  useLayoutEffect(() => {
    const centred = { position: 'fixed', left: `calc(50% - ${BOX_W / 2}px)`, bottom: STATUS + 8 };
    if (selection) return setPos(centred);
    const el = anchorId && document.querySelector(`[data-box="${CSS.escape(anchorId)}"]`);
    if (!el) return setPos(centred);
    const r = el.getBoundingClientRect();
    const left = Math.max(8, Math.min(r.left, window.innerWidth - BOX_W - 8));
    if (window.innerHeight - STATUS - r.bottom >= BOX_H) setPos({ position: 'fixed', left, top: r.bottom + 6 });
    else if (r.top - 40 >= BOX_H) setPos({ position: 'fixed', left, bottom: window.innerHeight - r.top + 6 });
    else setPos({ position: 'fixed', left, bottom: STATUS + 8 });
  }, [anchorId, selection]);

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
    <div role="dialog" aria-label="Reject reason" data-reason-box className="z-50 grid max-h-[300px] gap-2 rounded-lg border bg-card p-3 shadow-2xl" style={{ ...pos, width: BOX_W }} onKeyDown={onKey}>
      <div className="flex min-w-0 items-baseline gap-2 text-[13px]">
        <span className="shrink-0 font-semibold">Reject {frames.length === 1 ? frames[0] : `${frames.length} frames`}</span>
        {frames.length > 1 && <span className="truncate text-[12px] text-muted-foreground">{frames.join(', ')}</span>}
      </div>
      <textarea
        autoFocus
        rows={2}
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="What is wrong? The fixer reads it as written."
        className="w-full resize-none rounded border bg-background px-2.5 py-2 text-[13px] outline-none focus-visible:ring-2 focus-visible:ring-ring/50"
      />
      {!text && reasons.length > 0 && (
        <ol className="m-0 grid list-none gap-0.5 overflow-hidden p-0 text-[13px]">
          {reasons.map((r, i) => (
            <li key={r}>
              <button className="flex w-full items-center gap-2 rounded px-1.5 py-0.5 text-left hover:bg-chip" onClick={() => save(r)}>
                <Kbd>{i + 1}</Kbd>
                <span className="truncate">{r}</span>
              </button>
            </li>
          ))}
        </ol>
      )}
      <div className="flex justify-end">
        <Button size="xs" variant="destructive" disabled={!text.trim()} onClick={() => save(text)}>
          Reject
        </Button>
      </div>
    </div>
  );
}
