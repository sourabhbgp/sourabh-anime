import { useEffect, useRef, useState } from 'react';
import { Button } from '@/components/ui/button';

const BOX_W = 420;
const STATUS = 32;

/**
 * H: one line, why drawing stops (agents read it in hold.json). Enter holds, Esc cancels. Over the page, centred
 * above the status line, so nothing moves.
 */
export function HoldBox({ onCancel, onHold }) {
  const [text, setText] = useState('');
  const input = useRef(null);
  // Opened from a menu: the menu hands focus back to its trigger as it closes, so take it again after.
  useEffect(() => {
    const t = setTimeout(() => input.current?.focus(), 60);
    return () => clearTimeout(t);
  }, []);
  const onKey = (e) => {
    e.stopPropagation();
    if (e.key === 'Escape') {
      e.preventDefault();
      onCancel();
    } else if (e.key === 'Enter') {
      e.preventDefault();
      onHold(text.trim());
    }
  };
  return (
    <div
      role="dialog"
      aria-label="Hold drawing"
      data-hold-box
      className="fixed z-50 grid gap-2 rounded-lg border bg-card p-3 shadow-2xl"
      style={{ width: BOX_W, left: `calc(50% - ${BOX_W / 2}px)`, bottom: STATUS + 8 }}
      onKeyDown={onKey}
    >
      <div className="text-[13px] font-semibold">Hold drawing</div>
      <input
        autoFocus
        ref={input}
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Why? Agents read it. Enter holds"
        className="h-8 w-full rounded border bg-background px-2.5 text-[13px] outline-none focus-visible:ring-2 focus-visible:ring-ring/50"
      />
      <div className="flex items-center justify-between text-[12px] text-muted-foreground">
        <span>Running pictures finish; no new one starts</span>
        <Button size="xs" onClick={() => onHold(text.trim())}>
          Hold
        </Button>
      </div>
    </div>
  );
}
