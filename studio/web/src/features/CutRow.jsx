import { memo } from 'react';
import { FrameCard } from './FrameCard.jsx';

const fmt = (n) => (Math.round(n * 100) / 100).toFixed(1);

/** One cut of the e-konte: timing, its pictures, and the cut text. Never re-renders on a frame event. */
export const CutRow = memo(function CutRow({ cut, filter, snap }) {
  return (
    <article id={`cut-${cut.id}`} data-cut-row={cut.id} className="flex scroll-mt-[150px] gap-5 border-b px-4 py-5 lg:px-6">
      <div className="w-28 shrink-0 text-[13px] leading-5">
        <div className="text-base font-bold">{cut.id}</div>
        <div className="text-muted-foreground tabular">lasts {fmt(cut.secs)} s</div>
        <div className="text-muted-foreground tabular">
          {fmt(cut.start)} to {fmt(cut.start + cut.secs)} s
        </div>
        <div className="mt-1 text-muted-foreground">{cut.shot}</div>
      </div>
      <div className="flex shrink-0 flex-wrap content-start gap-4">
        {cut.panels.map((p) => (
          <FrameCard key={p.n} frame={p.frame} panel={p} cutId={cut.id} filter={filter} inSnap={!snap || snap.has(p.frame)} />
        ))}
        {!cut.panels.length && <div className="text-sm text-muted-foreground">No panels in this cut</div>}
      </div>
      <div className="flex min-w-[260px] flex-1 flex-col gap-3 text-sm">
        <Sec title="Dialogue">
          {cut.dialogue.length ? (
            cut.dialogue.map((d, i) => (
              <p key={i} className="m-0 font-medium">
                {d}
              </p>
            ))
          ) : (
            <p className="m-0 text-muted-foreground italic">No words</p>
          )}
        </Sec>
        {cut.action && <Sec title="Action">{cut.action}</Sec>}
        {cut.camera && <Sec title="Camera">{cut.camera}</Sec>}
        {cut.sound && <Sec title="Sound">{cut.sound}</Sec>}
      </div>
    </article>
  );
});

function Sec({ title, children }) {
  return (
    <section>
      <h4 className="m-0 mb-0.5 text-[11px] font-semibold tracking-wider text-muted-foreground uppercase">{title}</h4>
      <div className="leading-snug">{children}</div>
    </section>
  );
}
