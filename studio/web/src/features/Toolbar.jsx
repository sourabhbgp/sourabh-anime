import { BookOpen, Lock, Send } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useGlobal } from '@/lib/store.js';
import { Button } from '@/components/ui/button';
import { Switch } from '@/components/ui/switch';
import { Kbd } from '@/components/ui/kbd';
import { FILTERS } from './FrameCard.jsx';

const COUNT_KEY = { needs: 'needs_approval', approved: 'approved', rejected: 'rejected', all: 'total' };

/** Filters with counts, Send, Lock; then the scenes. Fixed height: nothing below moves. */
export function Toolbar({ filter, onFilter, newPill, scenes, activeScene, onScene, story, onStory, autoSend, onAutoSend, onSend, onLock }) {
  const g = useGlobal();
  const c = g.counts || {};
  const active = scenes.find((s) => s.name === activeScene) || scenes[0];
  return (
    <div className="border-b bg-background">
      <div className="flex h-12 items-center gap-2 px-4 lg:px-6">
        {FILTERS.map((f, i) => (
          <button
            key={f.key}
            onClick={() => onFilter(f.key)}
            className={cn('flex h-8 shrink-0 items-center gap-2 rounded-full px-3 text-sm', filter === f.key ? 'bg-chip-active text-chip-active-foreground' : 'bg-chip hover:bg-track')}
            title={`Key ${i + 1}`}
          >
            {f.label}
            <span className={cn('inline-block w-[3.2ch] text-left tabular font-semibold', filter !== f.key && f.key === 'needs' && c.needs_approval > 0 && 'text-primary')}>{c[COUNT_KEY[f.key]] ?? 0}</span>
          </button>
        ))}
        <span className="w-[150px] shrink-0 pl-1">{newPill}</span>
        <span className="w-[150px] shrink-0 text-sm text-muted-foreground tabular">
          <span className="inline-block w-[3.2ch] text-left">{c.drawn ?? 0}</span> of {c.total ?? 0} drawn
        </span>
        <div className="ml-auto flex items-center gap-2">
          <span className={cn('hidden text-right text-[13px] xl:inline', c.unsent ? 'text-danger' : 'text-muted-foreground')}>
            {c.unsent ? `${c.unsent} ${c.unsent === 1 ? 'reject' : 'rejects'} not sent yet` : 'No rejects waiting'}
          </span>
          <Button size="sm" disabled={!c.unsent} onClick={onSend}>
            <Send /> Send to agents{c.unsent ? ` (${c.unsent})` : ''} <Kbd className="h-4 border-0 bg-primary-foreground/20 text-primary-foreground">S</Kbd>
          </Button>
          <label className="flex items-center gap-2 text-[13px] whitespace-nowrap text-muted-foreground" title="Send each reject at once">
            <Switch checked={autoSend} onCheckedChange={onAutoSend} aria-label="Send each reject at once" />
            <span className="hidden 2xl:inline">Send each reject at once</span>
            <span className="2xl:hidden">At once</span>
          </label>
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
      <div className="flex h-11 items-center gap-1 border-t px-4 text-sm lg:px-6">
        {story && (
          <button onClick={onStory} className="flex shrink-0 items-center gap-1.5 rounded-md px-2 py-1 text-muted-foreground hover:bg-chip hover:text-foreground">
            <BookOpen className="size-4" /> Story
          </button>
        )}
        {scenes.map((s) => (
          <button
            key={s.name}
            onClick={() => onScene(s)}
            className={cn('shrink-0 rounded-md px-2 py-1 whitespace-nowrap', s === active ? 'bg-chip font-medium text-foreground' : 'text-muted-foreground hover:bg-chip hover:text-foreground')}
          >
            {s.name}
          </button>
        ))}
        <span className="flex-1" />
        <span className="ml-3 hidden shrink-0 text-xs text-muted-foreground xl:inline">
          <span className="text-[#e5484d]">red box</span> start frame, <span className="text-[#2f80ed]">blue box</span> end frame, arrow = movement
        </span>
      </div>
    </div>
  );
}
