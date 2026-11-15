import { useEffect, useState } from 'react';
import { ChevronLeft, ChevronRight, X } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useFrame } from '@/lib/store.js';
import { fullUrl } from '@/lib/api.js';
import { Button } from '@/components/ui/button';
import { Kbd } from '@/components/ui/kbd';
import { Picture } from './Picture.jsx';
import { statusLine } from './FrameCard.jsx';

const time = (t) => (t ? new Date(t).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : '');

/** One frame at a time: old and new side by side, the reasons, the history and the cut text. */
export function DetailView({ boardId, id, aspect, cuts, order, filterLabel, onClose, onMove, onApprove, onReject }) {
  const s = useFrame(id);
  const [flip, setFlip] = useState(false);
  useEffect(() => setFlip(false), [id, s?.v]);

  useEffect(() => {
    const onKey = (e) => {
      if (e.metaKey || e.ctrlKey || e.altKey || document.querySelector('[role=dialog][data-state=open]')) return;
      const k = e.key;
      if (k === 'Escape') onClose();
      else if (k === 'ArrowRight' || k === 'j' || k === 'J') onMove(1);
      else if (k === 'ArrowLeft' || k === 'k' || k === 'K') onMove(-1);
      else if (k === 'a' || k === 'A') onApprove(id);
      else if (k === 'r' || k === 'R') onReject(id);
      else if (k === 'v' || k === 'V') setFlip((f) => !f);
      else return;
      e.preventDefault();
      e.stopPropagation();
    };
    window.addEventListener('keydown', onKey, true);
    return () => window.removeEventListener('keydown', onKey, true);
  }, [id, onClose, onMove, onApprove, onReject]);

  if (!s) return null;
  const oldV = s.redrawn?.v || s.changed?.v || (s.v > 1 ? s.v - 1 : null);
  const old = oldV ? s.versions.find((x) => x.v === oldV) : null;
  const cur = s.versions.find((x) => x.v === s.v);
  const at = order.indexOf(id);
  const myCuts = cuts.filter((c) => c.panels.some((p) => p.frame === id));
  const panel = myCuts[0]?.panels.find((p) => p.frame === id);
  const ar = `${aspect[0]} / ${aspect[1]}`;
  const shownV = flip && old ? old.v : s.v;

  return (
    <div className="fixed inset-0 z-40 flex flex-col bg-background" role="region" aria-label={`Detail of ${id}`}>
      <header className="flex h-14 shrink-0 items-center gap-4 border-b px-5">
        <span className="text-lg font-bold">{id}</span>
        <span className="text-sm text-muted-foreground">
          {myCuts.map((c) => `cut ${c.id}, picture ${c.panels.find((p) => p.frame === id).n} of ${c.panels.length}`).join('; ')}
        </span>
        <span className="text-sm font-medium">{statusLine(s)}</span>
        <span className="ml-auto text-sm text-muted-foreground tabular">
          {at + 1} of {order.length} {filterLabel}
        </span>
        <Button size="sm" variant="ghost" onClick={onClose}>
          <X /> <Kbd>Esc</Kbd>
        </Button>
      </header>
      <div className="flex min-h-0 flex-1 gap-5 p-5">
        <div className={cn('grid min-h-0 min-w-0 flex-1 gap-5', old && !flip ? 'grid-cols-2' : 'grid-cols-1')}>
          {old && !flip && (
            <Pane label={`v${old.v} ${old.verdict || 'before'}`} tone={old.verdict === 'rejected' ? 'text-danger' : 'text-muted-foreground'}>
              <Frame src={fullUrl(boardId, id, old.v)} ar={ar} id={id} v={old.v} />
            </Pane>
          )}
          <Pane label={flip && old ? `v${old.v} ${old.verdict || 'before'} (flipped, V)` : `v${s.v} now`} tone="text-foreground">
            {s.v ? <Frame src={fullUrl(boardId, id, shownV)} ar={ar} id={id} v={shownV} /> : <div className="grid h-full place-items-center rounded-md border-2 border-dashed text-muted-foreground">to draw</div>}
          </Pane>
        </div>
        <aside className="flex w-[340px] shrink-0 flex-col gap-4 overflow-auto text-sm">
          {s.redrawn && <Info title={`Why v${s.redrawn.v} was rejected`}>"{s.redrawn.reason}"</Info>}
          {s.status === 'rejected' && <Info title="Rejected because">"{s.reason}"</Info>}
          {s.changed && <Info title="Changed after approval">v{s.changed.v} was approved and is kept. This is a new picture.</Info>}
          {cur?.note && <Info title={`Note on v${cur.v}`}>"{cur.note}"</Info>}
          <Info title="History">
            <table className="w-full text-[13px]">
              <tbody>
                {[...s.versions].reverse().map((x) => (
                  <tr key={x.v} className="align-top">
                    <td className="pr-2 font-medium">v{x.v}</td>
                    <td className="pr-2 text-muted-foreground tabular">{time(x.t)}</td>
                    <td className="pr-2 text-muted-foreground">{x.by || 'agent'}</td>
                    <td className={x.verdict === 'rejected' ? 'text-danger' : x.verdict === 'approved' ? 'text-success' : ''}>{x.v === s.v && !x.verdict ? 'now' : x.verdict || ''}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </Info>
          {panel?.note && <Info title="Panel note">{panel.note}</Info>}
          {myCuts.map((c) => (
            <Info key={c.id} title={`Cut ${c.id}`}>
              {c.dialogue.map((d, i) => (
                <p key={i} className="m-0 font-medium">
                  {d}
                </p>
              ))}
              {c.action && <p className="m-0 mt-1">{c.action}</p>}
              {c.camera && <p className="m-0 mt-1 text-muted-foreground">Camera: {c.camera}</p>}
              {c.sound && <p className="m-0 mt-1 text-muted-foreground">Sound: {c.sound}</p>}
            </Info>
          ))}
        </aside>
      </div>
      <footer className="flex h-16 shrink-0 items-center gap-3 border-t px-5">
        <Button variant="ghost" onClick={() => onMove(-1)} disabled={at <= 0}>
          <ChevronLeft /> previous
        </Button>
        <div className="mx-auto flex items-center gap-3">
          <Button onClick={() => onApprove(id)} disabled={!s.v}>
            Approve <Kbd className="border-0 bg-primary-foreground/20 text-primary-foreground">A</Kbd>
          </Button>
          <Button variant="outline" onClick={() => onReject(id)} disabled={!s.v}>
            Reject <Kbd>R</Kbd>
          </Button>
          {old && <span className="text-xs text-muted-foreground">V: flip old and new in place</span>}
        </div>
        <span className="text-xs text-muted-foreground">
          before: {order[at - 1] || 'none'} · after: {order[at + 1] || 'none'}
        </span>
        <Button variant="ghost" onClick={() => onMove(1)} disabled={at >= order.length - 1}>
          next <ChevronRight />
        </Button>
      </footer>
    </div>
  );
}

function Pane({ label, tone, children }) {
  return (
    <div className="flex min-h-0 min-w-0 flex-col gap-2">
      <div className={cn('text-sm font-medium', tone)}>{label}</div>
      <div className="min-h-0 flex-1">{children}</div>
    </div>
  );
}

function Frame({ src, ar, id, v }) {
  return (
    <div className="flex h-full items-center justify-center">
      <div className="relative max-h-full max-w-full overflow-hidden rounded-md bg-mat" style={{ aspectRatio: ar, height: '100%' }}>
        <Picture src={src} frame={id} v={v} />
      </div>
    </div>
  );
}

function Info({ title, children }) {
  return (
    <section>
      <h4 className="m-0 mb-1 text-[11px] font-semibold tracking-wider text-muted-foreground uppercase">{title}</h4>
      <div className="leading-snug">{children}</div>
    </section>
  );
}
