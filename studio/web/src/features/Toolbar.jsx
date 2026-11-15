import { Lock, Send } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useGlobal } from '@/lib/store.js';
import { Button } from '@/components/ui/button';
import { Switch } from '@/components/ui/switch';
import { Kbd } from '@/components/ui/kbd';
import { FILTERS } from './FrameCard.jsx';

const COUNT_KEY = { needs: 'needs_approval', approved: 'approved', rejected: 'rejected', all: 'total' };

/** Filters with counts, drawn count, scenes, Send and Lock. Fixed height: nothing below it moves. */
export function Toolbar({ filter, onFilter, newPill, scenes, onScene, autoSend, onAutoSend, onSend, onLock }) {
  const g = useGlobal();
  const c = g.counts || {};
  return (
    <div className="border-b bg-background">
      <div className="flex h-12 items-center gap-2 px-4 lg:px-6">
        {FILTERS.map((f, i) => (
          <button
            key={f.key}
            onClick={() => onFilter(f.key)}
            className={cn('flex h-8 items-center gap-2 rounded-full px-3 text-sm', filter === f.key ? 'bg-chip-active text-chip-active-foreground' : 'bg-chip hover:bg-track')}
            title={`Key ${i + 1}`}
          >
            {f.label}
            <span className={cn('tabular font-semibold', filter !== f.key && f.key === 'needs' && c.needs_approval > 0 && 'text-primary')}>{c[COUNT_KEY[f.key]] ?? 0}</span>
          </button>
        ))}
        <span className="w-[150px] pl-1">{newPill}</span>
        <span className="text-sm text-muted-foreground tabular">
          {c.drawn ?? 0} of {c.total ?? 0} drawn
        </span>
        <div className="ml-auto flex items-center gap-3">
          {g.locked ? (
            <span className="flex items-center gap-1.5 text-sm font-medium text-success">
              <Lock className="size-4" /> Step 1 locked
            </span>
          ) : (
            <Button size="sm" variant="outline" disabled={!g.canLock} onClick={onLock} title={g.canLock ? 'Lock the storyboard' : 'Every frame must be drawn and approved first'}>
              <Lock /> Lock step 1
            </Button>
          )}
        </div>
      </div>
      <div className="flex h-10 items-center gap-1 border-t px-4 text-sm lg:px-6">
        <div className="flex min-w-0 flex-1 gap-1 overflow-x-auto">
          {scenes.map((s) => (
            <button key={s.name} onClick={() => onScene(s.first)} className="shrink-0 rounded-md px-2 py-1 whitespace-nowrap text-muted-foreground hover:bg-chip hover:text-foreground">
              {s.name}
            </button>
          ))}
        </div>
        <span className={cn('w-[170px] text-right text-[13px]', c.unsent ? 'text-danger' : 'text-muted-foreground')}>
          {c.unsent ? `${c.unsent} ${c.unsent === 1 ? 'reject' : 'rejects'} not sent yet` : 'No rejects waiting'}
        </span>
        <Button size="sm" disabled={!c.unsent} onClick={onSend} className="ml-2 h-7">
          <Send /> Send to agents <Kbd className="h-4 border-0 bg-primary-foreground/20 text-primary-foreground">S</Kbd>
        </Button>
        <label className="ml-3 flex items-center gap-2 text-[13px] text-muted-foreground">
          <Switch checked={autoSend} onCheckedChange={onAutoSend} aria-label="Send each reject at once" />
          Send each reject at once
        </label>
      </div>
    </div>
  );
}
