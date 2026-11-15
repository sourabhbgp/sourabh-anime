import { memo, useMemo } from 'react';
import { cn } from '@/lib/utils';
import { parseCutState, useCutState } from '@/lib/store.js';
import { FrameCard } from './FrameCard.jsx';

const fmt = (n) => (Math.round(n * 100) / 100).toFixed(1);
const uniq = (cut) => [...new Set(cut.panels.map((p) => p.frame).filter(Boolean))];

/** "2 of 4 approved", "1 rejected", "3 to draw": the cut's review state in a few words. */
export function cutSummary(c, n) {
  if (!n) return { text: 'no pictures', tone: 'none' };
  if (c.rejected) return { text: `${c.rejected} rejected`, tone: 'danger' };
  if ((c.approved || 0) === n) return { text: 'all approved', tone: 'ok' };
  if (c.needs_approval) return { text: `${c.approved || 0} of ${n} approved`, tone: 'info' };
  if (c.todo === n) return { text: 'to draw', tone: 'none' };
  return { text: `${c.todo} to draw`, tone: 'none' };
}

export const TONE_PILL = {
  ok: 'bg-success-soft text-success',
  danger: 'bg-danger-soft text-danger',
  info: 'bg-accent text-accent-foreground',
  none: 'bg-chip text-muted-foreground',
};

/** One cut = one card holding all of its panels; each panel is its own frame with its own verdict. */
export const CutRow = memo(function CutRow({ cut, filter, snap }) {
  const ids = useMemo(() => uniq(cut), [cut]);
  const n = cut.panels.length;
  return (
    <article id={`cut-${cut.id}`} data-cut-row={cut.id} className="mx-4 my-4 scroll-mt-[190px] rounded-xl border bg-card lg:mx-6">
      <header className="flex flex-wrap items-center gap-2 border-b px-5 py-3">
        <h3 className="m-0 mr-2 text-2xl font-bold">{cut.id}</h3>
        <Pill>
          lasts <b className="tabular">{fmt(cut.secs)} s</b>
        </Pill>
        <Pill>
          from <b className="tabular">{fmt(cut.start)}</b> to <b className="tabular">{fmt(cut.start + cut.secs)} s</b>
        </Pill>
        <Pill>{n === 1 ? '1 picture' : `${n} pictures`}</Pill>
        {cut.shot && <Pill>{cut.shot}</Pill>}
        <CutState ids={ids} n={ids.length} />
      </header>
      <div className="flex gap-6 p-5">
        <div className="grid min-w-0 flex-1 content-start gap-x-4 gap-y-5 [grid-template-columns:repeat(auto-fill,minmax(420px,1fr))]">
          {cut.panels.map((p) => (
            <FrameCard key={p.n} frame={p.frame} panel={p} cutId={cut.id} filter={filter} inSnap={!snap || snap.has(p.frame)} />
          ))}
          {!n && <div className="text-sm text-muted-foreground">No panels in this cut</div>}
        </div>
        <div className="flex w-[360px] shrink-0 flex-col gap-3 text-sm">
          <Block kind="dialogue" title="Dialogue">
            {cut.dialogue.length ? (
              cut.dialogue.map((d, i) => (
                <p key={i} className="m-0 font-medium">
                  {d}
                </p>
              ))
            ) : (
              <p className="m-0 text-muted-foreground italic">No words</p>
            )}
          </Block>
          {cut.action && (
            <Block kind="action" title="Action">
              {cut.action}
            </Block>
          )}
          {cut.camera && (
            <Block kind="camera" title="Camera">
              {cut.camera}
            </Block>
          )}
          {cut.motion && (
            <Block kind="motion" title="Motion">
              {cut.motion}
            </Block>
          )}
          {cut.sound && (
            <Block kind="sound" title="Sound">
              {cut.sound}
            </Block>
          )}
        </div>
      </div>
    </article>
  );
});

function CutState({ ids, n }) {
  const s = cutSummary(parseCutState(useCutState(ids)), n);
  return <span className={cn('ml-auto w-36 rounded-full px-2.5 py-0.5 text-center text-xs font-medium', TONE_PILL[s.tone])}>{s.text}</span>;
}

function Pill({ children }) {
  return <span className="rounded-full border bg-chip px-2.5 py-0.5 text-[13px] text-muted-foreground [&_b]:font-semibold [&_b]:text-foreground">{children}</span>;
}

const BLOCK = {
  dialogue: ['text-k-dialogue', 'border-k-dialogue', 'bg-k-dialogue/8'],
  action: ['text-k-action', 'border-k-action', 'bg-k-action/8'],
  camera: ['text-k-camera', 'border-k-camera', 'bg-k-camera/10'],
  sound: ['text-k-sound', 'border-k-sound', 'bg-k-sound/8'],
  motion: ['text-k-motion', 'border-k-motion', 'bg-k-motion/8'],
};

/** A coloured text block, like the e-konte: dialogue blue, action purple, camera amber, sound green. */
function Block({ kind, title, children }) {
  const [text, border, bg] = BLOCK[kind];
  return (
    <section>
      <h4 className={cn('m-0 mb-1 flex items-center gap-1.5 text-[11px] font-semibold tracking-wider uppercase', text)}>
        <span className="size-1.5 rounded-full bg-current" />
        {title}
      </h4>
      <div className={cn('rounded-r-md border-l-[3px] px-3 py-2 leading-snug', border, bg)}>{children}</div>
    </section>
  );
}
