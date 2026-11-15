import { useEffect, useState } from 'react';
import { Check, ChevronDown, Ellipsis, LayoutGrid, Plus } from 'lucide-react';
import { cn } from '@/lib/utils';
import { allFrames, useGlobal } from '@/lib/store.js';
import { Button } from '@/components/ui/button';
import { Kbd } from '@/components/ui/kbd';
import { Switch } from '@/components/ui/switch';
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuLabel, DropdownMenuSeparator, DropdownMenuTrigger } from '@/components/ui/dropdown-menu';
import { COUNT_KEY, FILTERS, matches } from './states.js';

const AGENT_FRESH_MS = 120000;

/** One 40 px row: board, filter, then only what is relevant right now, then the menu (studio-ux.md 2). */
export function TopBar(p) {
  const g = useGlobal();
  const c = g.counts || {};
  const f = FILTERS.find((x) => x.key === p.filter) || FILTERS[3];
  return (
    <header className="sticky top-0 z-30 flex h-10 items-center gap-3 border-b bg-card px-4">
      <DropdownMenu onOpenChange={(o) => o && p.onRefreshBoards?.()}>
        <DropdownMenuTrigger className="flex max-w-[320px] min-w-0 items-center gap-1.5 rounded px-1.5 py-1 text-[14px] font-semibold hover:bg-chip" data-board-switcher>
          <span className="truncate">{p.title || 'No board yet'}</span>
          <ChevronDown className="size-3.5 shrink-0 text-muted-foreground" />
        </DropdownMenuTrigger>
        <DropdownMenuContent align="start" className="w-[380px]">
          <BoardGroups boards={p.boards} showTest={p.showTest} current={p.current} onSwitch={p.onSwitch} />
          <DropdownMenuSeparator />
          <DropdownMenuItem onSelect={p.onAdd}>
            <Plus /> Add board
          </DropdownMenuItem>
        </DropdownMenuContent>
      </DropdownMenu>

      {p.hasBoard && (
        <DropdownMenu>
          <DropdownMenuTrigger className="flex items-center gap-1.5 rounded px-2 py-1 text-[13px] hover:bg-chip" data-filter-control={p.filter}>
            {f.label} <span className="font-semibold tabular" data-filter-count>{c[COUNT_KEY[f.key]] ?? 0}</span>
            <ChevronDown className="size-3.5 text-muted-foreground" />
          </DropdownMenuTrigger>
          <DropdownMenuContent align="start" className="w-[240px]">
            <DropdownMenuLabel className="font-normal text-muted-foreground">
              {c.drawn ?? 0} of {c.total ?? 0} drawn
            </DropdownMenuLabel>
            {FILTERS.map((x, i) => (
              <DropdownMenuItem key={x.key} onSelect={() => p.onFilter(x.key)} data-filter-item={x.key}>
                <span className="w-4">{x.key === p.filter && <Check className="size-3.5" />}</span>
                {x.label}
                <span className="tabular text-muted-foreground">{c[COUNT_KEY[x.key]] ?? 0}</span>
                <Kbd className="ml-auto">{i + 1}</Kbd>
              </DropdownMenuItem>
            ))}
          </DropdownMenuContent>
        </DropdownMenu>
      )}

      <div className="flex-1" />

      {p.hasBoard && g.live !== 'live' && <span className="text-[13px] text-warning">Reconnecting</span>}
      {p.hasBoard && g.hold?.hold && (
        <button className="rounded px-2 py-1 text-[13px] font-medium text-warning hover:bg-chip" onClick={p.onHold} title={g.hold.note ? `${g.hold.note}. Click or H releases` : 'Click or H releases'} data-held>
          Drawing held
        </button>
      )}
      {p.elsewhere && (
        <button className="max-w-[260px] truncate text-[13px] text-muted-foreground underline-offset-2 hover:text-foreground hover:underline" onClick={() => p.onSwitch(p.elsewhere.id)} data-elsewhere title="Switch to that board">
          {p.elsewhere.title}: {p.elsewhere.n} new
        </button>
      )}
      {p.hasBoard && <Drawing agents={g.agents} held={!!g.hold?.hold} onHold={p.onHold} />}
      {p.hasBoard && <NewPill filter={p.filter} snap={p.snap} onRefresh={p.onRefresh} />}
      {p.hasBoard && c.unsent > 0 && (
        <Button size="sm" className="h-7" onClick={p.onSend} data-send>
          Send {c.unsent} {c.unsent === 1 ? 'reject' : 'rejects'}
        </Button>
      )}
      {p.hasBoard && !c.unsent && g.canLock && !g.locked && (
        <Button size="sm" className="h-7" onClick={p.onLock}>
          Lock storyboard
        </Button>
      )}
      {p.hasBoard && g.locked && <span className="text-[13px] text-success">Storyboard locked</span>}

      {p.hasBoard && <SizeControl cols={p.cols} pref={p.colsPref} onCols={p.onCols} />}
      {p.hasBoard && (
        <DropdownMenu>
          <DropdownMenuTrigger className="grid size-7 place-items-center rounded hover:bg-chip" aria-label="Menu" data-menu>
            <Ellipsis className="size-4" />
          </DropdownMenuTrigger>
          <DropdownMenuContent align="end" className="w-[280px]">
            {p.story && <Row label="Story" onSelect={p.onStory} />}
            <Row label="Go to cut" k="G" onSelect={p.onGoTo} />
            <Row label="Cut text" k="T" on={p.sheet} onSelect={p.onSheet} />
            <Row label="Camera marks" k="O" on={g.marks} onSelect={p.onMarks} />
            <DropdownMenuSeparator />
            <DropdownMenuItem onSelect={(e) => (e.preventDefault(), p.onAutoSend(!p.autoSend))}>
              Send each reject at once
              <Switch className="ml-auto" checked={p.autoSend} aria-label="Send each reject at once" />
            </DropdownMenuItem>
            <Row label={g.hold?.hold ? 'Release drawing' : 'Hold drawing'} k="H" on={g.hold?.hold} onSelect={p.onHold} data-menu-hold />
            <DropdownMenuItem disabled={!g.canLock || g.locked} onSelect={p.onLock}>
              <span className="flex flex-col">
                Lock storyboard
                {!g.canLock && !g.locked && <span className="text-xs text-muted-foreground">Every frame must be drawn and approved first</span>}
              </span>
            </DropdownMenuItem>
            <DropdownMenuSeparator />
            <Row label="Light look" on={p.light} onSelect={p.onLight} />
            <DropdownMenuItem onSelect={(e) => (e.preventDefault(), p.onShowTest(!p.showTest))} data-show-test>
              Show test boards
              <Switch className="ml-auto" checked={p.showTest} aria-label="Show test boards" />
            </DropdownMenuItem>
            <Row label="Keys" k="?" onSelect={p.onKeys} />
          </DropdownMenuContent>
        </DropdownMenu>
      )}
    </header>
  );
}

/** Picture size on the Board: how many columns (fewer = bigger pictures), or Auto. */
function SizeControl({ cols, pref, onCols }) {
  return (
    <DropdownMenu>
      <DropdownMenuTrigger className="grid size-7 place-items-center rounded text-muted-foreground hover:bg-chip hover:text-foreground" aria-label="Picture size" title="Picture size" data-size-control={pref}>
        <LayoutGrid className="size-4" />
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end" className="w-[220px]">
        <DropdownMenuLabel className="font-normal text-muted-foreground">Columns on the board</DropdownMenuLabel>
        {[2, 3, 4, 5, 6, 'auto'].map((v) => (
          <DropdownMenuItem key={v} onSelect={() => onCols(v)} data-size-item={v}>
            <span className="w-4">{String(v) === String(pref) && <Check className="size-3.5" />}</span>
            {v === 'auto' ? `Auto (${pref === 'auto' ? cols : 'fits the window'})` : v}
          </DropdownMenuItem>
        ))}
        <DropdownMenuSeparator />
        <div className="flex items-center gap-2 px-2 py-1.5 text-[12px] text-muted-foreground">
          <Kbd>=</Kbd> bigger <Kbd>-</Kbd> smaller
        </div>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}

const byActivity = (a, b) => (b.lastActivity || 0) - (a.lastActivity || 0);

/**
 * Which board to use: first the boards that need him (frames to review, or an agent drawing now), then the
 * other open boards by latest activity, then locked boards under "Done" (collapsed). Test boards only when
 * "Show test boards" is on.
 */
function BoardGroups({ boards, showTest, current, onSwitch }) {
  const [doneOpen, setDoneOpen] = useState(false);
  const real = boards.filter((b) => !b.test);
  const needs = real.filter((b) => !b.locked && (b.counts.needs_approval > 0 || b.drawingNow)).sort(byActivity);
  const rest = real.filter((b) => !b.locked && !needs.includes(b)).sort(byActivity);
  const done = real.filter((b) => b.locked).sort(byActivity);
  const tests = showTest ? boards.filter((b) => b.test).sort(byActivity) : [];
  const item = (b) => (
    <DropdownMenuItem key={b.id} onSelect={() => onSwitch(b.id)} className="flex-col items-start gap-0" data-board-item={b.id}>
      <span className="flex w-full items-center gap-2 truncate font-medium">
        {b.title || b.id} {b.id === current && <Check className="ml-auto size-3.5" />}
      </span>
      <span className="flex w-full items-center gap-1.5 truncate text-xs text-muted-foreground">
        {b.drawingNow && (
          <span className="flex items-center gap-1 text-success">
            <span className="size-1.5 rounded-full bg-success" />
            drawing now,
          </span>
        )}
        {boardLine(b)}
      </span>
    </DropdownMenuItem>
  );
  return (
    <>
      {needs.length > 0 && <DropdownMenuLabel className="text-xs font-normal text-muted-foreground">Needs you</DropdownMenuLabel>}
      {needs.map(item)}
      {rest.length > 0 && <DropdownMenuLabel className="text-xs font-normal text-muted-foreground">{needs.length ? 'Other boards' : 'Boards'}</DropdownMenuLabel>}
      {rest.map(item)}
      {done.length > 0 && (
        <DropdownMenuItem onSelect={(e) => (e.preventDefault(), setDoneOpen((o) => !o))} className="text-xs text-muted-foreground" data-done-toggle>
          <ChevronDown className={doneOpen ? 'size-3.5' : 'size-3.5 -rotate-90'} /> Done ({done.length})
        </DropdownMenuItem>
      )}
      {doneOpen && done.map(item)}
      {tests.length > 0 && <DropdownMenuLabel className="text-xs font-normal text-muted-foreground">Test boards</DropdownMenuLabel>}
      {tests.map(item)}
      {!real.length && !tests.length && <div className="px-2 py-1.5 text-sm text-muted-foreground">No board added yet</div>}
    </>
  );
}

/** One muted line: the project folder, how many frames, how many to review. */
function boardLine(b) {
  const parts = b.rel.split('/');
  const folder = parts[0] === 'projects' ? parts.slice(1).join('/').replace(/\/board$/, '') : b.test ? `test: ${parts.slice(-2).join('/')}` : b.rel;
  const n = b.counts.total;
  return `${folder}, ${n} ${n === 1 ? 'frame' : 'frames'}${b.locked ? ', locked' : `, ${b.counts.needs_approval} to review`}`;
}

function Row({ label, k, on, onSelect, ...rest }) {
  return (
    <DropdownMenuItem onSelect={onSelect} {...rest}>
      <span className="w-4">{on && <Check className="size-3.5" />}</span>
      {label}
      {k && <Kbd className="ml-auto">{k}</Kbd>}
    </DropdownMenuItem>
  );
}

/** "2 drawing" while an agent reported in the last 2 minutes; a click lists them. */
function Drawing({ agents = [], held, onHold }) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 10000);
    return () => clearInterval(t);
  }, []);
  const live = agents.filter((a) => a.at && now - Date.parse(a.at) < AGENT_FRESH_MS);
  if (!live.length) return null;
  const ago = (at) => {
    const s = Math.max(0, Math.round((now - Date.parse(at)) / 1000));
    return s < 60 ? `${s} s ago` : `${Math.round(s / 60)} min ago`;
  };
  return (
    <DropdownMenu>
      <DropdownMenuTrigger className="flex items-center gap-1.5 rounded px-2 py-1 text-[13px] text-muted-foreground hover:bg-chip" data-drawing>
        <span className="size-1.5 rounded-full bg-success" />
        {live.length} drawing
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end" className="w-[360px]">
        {live.map((a) => (
          <div key={a.agent} className="px-2 py-1.5 text-[13px]">
            <span className="font-medium">{a.agent}</span> <span className="text-muted-foreground">{a.doing}</span>{' '}
            <span className="text-muted-foreground">({ago(a.at)})</span>
          </div>
        ))}
        <DropdownMenuSeparator />
        <DropdownMenuItem onSelect={onHold} data-agents-hold>
          {held ? 'Release drawing' : 'Hold drawing'}
          <Kbd className="ml-auto">H</Kbd>
        </DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}

/** Frames that now match the filter but arrived after it was opened: "5 new", `.` takes them in. */
function NewPill({ filter, snap, onRefresh }) {
  useGlobal();
  if (filter === 'all' || !snap) return null;
  let n = 0;
  for (const s of allFrames().values()) if (!snap.has(s.id) && matches(filter, s)) n++;
  if (!n) return null;
  return (
    <button onClick={onRefresh} className={cn('h-6 rounded-full bg-primary/20 px-2.5 text-[12px] font-medium text-primary')} data-new-pill>
      {n} new
    </button>
  );
}
