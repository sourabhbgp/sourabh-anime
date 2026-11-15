import { useEffect, useState } from 'react';
import { ChevronDown, Plus } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useGlobal } from '@/lib/store.js';
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuLabel, DropdownMenuSeparator, DropdownMenuTrigger } from '@/components/ui/dropdown-menu';

const STEPS = ['Storyboard', 'Sound', 'Animation', 'Final cut'];

/** Board switcher, the step rail and the NOW line. */
export function TopBar({ boards, current, title, onSwitch, onAdd }) {
  const g = useGlobal();
  return (
    <div className="border-b bg-background">
      <div className="flex h-14 items-center gap-6 px-4 lg:px-6">
        <DropdownMenu>
          <DropdownMenuTrigger className="flex max-w-[340px] min-w-0 items-center gap-2 rounded-md px-2 py-1.5 text-left font-semibold hover:bg-chip">
            <span className="truncate">{title || (current ? current : 'No board yet')}</span>
            <ChevronDown className="size-4 shrink-0 text-muted-foreground" />
          </DropdownMenuTrigger>
          <DropdownMenuContent align="start" className="w-[380px]">
            <DropdownMenuLabel>Boards in Studio</DropdownMenuLabel>
            {boards.map((b) => (
              <DropdownMenuItem key={b.id} onSelect={() => onSwitch(b.id)} className={cn('flex-col items-start gap-0', b.id === current && 'bg-chip')}>
                <span className="w-full truncate font-medium">{b.title || b.id}</span>
                <span className="w-full truncate text-xs text-muted-foreground">
                  {b.rel} · {b.counts.approved} of {b.counts.total} approved
                </span>
              </DropdownMenuItem>
            ))}
            {!boards.length && <div className="px-2 py-1.5 text-sm text-muted-foreground">None added yet</div>}
            <DropdownMenuSeparator />
            <DropdownMenuItem onSelect={onAdd}>
              <Plus /> Add board
            </DropdownMenuItem>
          </DropdownMenuContent>
        </DropdownMenu>

        <ol className="m-0 hidden list-none items-center gap-2 p-0 text-sm md:flex">
          {STEPS.map((s, i) => (
            <li key={s} className="flex items-center gap-2">
              {i > 0 && <span className="h-px w-6 bg-border" />}
              <span className={cn('grid size-5 place-items-center rounded-full text-[11px] font-semibold', i === 0 ? (g.locked ? 'bg-success text-white' : 'bg-primary text-primary-foreground') : 'bg-chip text-muted-foreground')}>
                {i + 1}
              </span>
              <span className={i === 0 ? 'font-medium' : 'text-muted-foreground'}>{s}</span>
              <span className="text-xs text-muted-foreground">{i === 0 ? (g.locked ? 'locked' : 'active') : 'later'}</span>
            </li>
          ))}
        </ol>
        <div className="ml-auto flex items-center gap-2 text-xs text-muted-foreground">
          <span className={cn('size-2 rounded-full', g.live === 'live' ? 'bg-success' : 'bg-warning')} />
          {g.live === 'live' ? 'Live' : current ? 'Reconnecting' : 'Idle'}
        </div>
      </div>
      <NowLine agents={g.agents} />
    </div>
  );
}

function ago(at, now) {
  const s = Math.max(0, Math.round((now - Date.parse(at)) / 1000));
  if (!Number.isFinite(s)) return '';
  if (s < 60) return `${s} s ago`;
  return `${Math.round(s / 60)} min ago`;
}

/** What each agent says it is doing (BOARD/studio/agents/*.json). One line, fixed height. */
function NowLine({ agents = [] }) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 10000);
    return () => clearInterval(t);
  }, []);
  return (
    <div className="flex h-8 items-center gap-3 overflow-hidden border-t bg-muted/40 px-4 text-[13px] whitespace-nowrap lg:px-6">
      <span className="text-[11px] font-semibold tracking-wider text-muted-foreground">NOW</span>
      {!agents.length && <span className="text-muted-foreground">No agent has reported yet</span>}
      {agents.map((a, i) => {
        const quiet = a.at && now - Date.parse(a.at) > 120000;
        return (
          <span key={a.agent} className="flex items-center gap-1.5">
            {i > 0 && <span className="mr-1.5 h-3 w-px bg-border" />}
            <span className={cn('size-1.5 rounded-full', quiet ? 'bg-muted-foreground/40' : 'bg-success')} />
            <span className="font-medium">{a.agent}:</span>
            {quiet ? (
              <span className="text-muted-foreground">quiet for {Math.round((now - Date.parse(a.at)) / 60000)} min</span>
            ) : (
              <span>
                {a.doing} <span className="text-muted-foreground">({ago(a.at, now)})</span>
              </span>
            )}
          </span>
        );
      })}
    </div>
  );
}
