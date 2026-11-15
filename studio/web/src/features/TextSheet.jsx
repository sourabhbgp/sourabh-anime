import { useFocusId, useFrame, useG } from '@/lib/store.js';

const time = (t) => (t ? new Date(t).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : '');
const fmt = (n) => (Math.round(n * 100) / 100).toFixed(1);

/** T: the focused cut in full, plain labels, no coloured blocks (studio-ux.md 7). Fixed on the right edge. */
export function TextSheet({ cut }) {
  const id = useFocusId();
  const s = useFrame(id);
  const marks = useG((g) => g.marks);
  if (!cut) return null;
  // Do Thaliyan repeats Motion inside Camera after the word MOTION: keep it once.
  let camera = cut.camera;
  if (cut.motion && camera.includes('MOTION:')) camera = camera.slice(0, camera.indexOf('MOTION:')).trim();
  return (
    <aside data-text-sheet className="fixed top-10 right-0 bottom-8 z-20 w-[320px] overflow-y-auto border-l bg-card px-4 py-3 text-[13px] leading-5">
      <h3 className="m-0 mb-3 text-[15px] font-semibold tabular">{cut.id}</h3>
      <Field label="Dialogue">{cut.dialogue.length ? cut.dialogue.map((d, i) => <p key={i} className="m-0 text-[14px]">{d}</p>) : <span className="text-muted-foreground">No words</span>}</Field>
      {cut.action && <Field label="Action">{cut.action}</Field>}
      {camera && <Field label="Camera">{camera}</Field>}
      {cut.motion && <Field label="Motion">{cut.motion}</Field>}
      {cut.sound && <Field label="Sound">{cut.sound}</Field>}
      <Field label="Timing">
        lasts {fmt(cut.secs)} s, from {fmt(cut.start)} to {fmt(cut.start + cut.secs)} s{cut.shot ? `, ${cut.shot}` : ''}
      </Field>
      {s?.versions?.length > 0 && (
        <Field label={`Versions of ${id}`}>
          {[...s.versions].reverse().map((x) => (
            <div key={x.v} className="flex gap-3 tabular">
              <span className="w-7">v{x.v}</span>
              <span className="w-12 text-muted-foreground">{time(x.t)}</span>
              <span className="min-w-0 flex-1 truncate text-muted-foreground">{x.by || 'agent'}</span>
              <span className={x.verdict === 'rejected' ? 'text-danger' : x.verdict === 'approved' ? 'text-success' : ''}>{x.verdict || (x.v === s.v ? 'now' : '')}</span>
            </div>
          ))}
        </Field>
      )}
      {marks && (
        <p className="m-0 mt-4 text-[12px] text-muted-foreground">
          <span className="text-[#e5484d]">Red box</span> start frame, <span className="text-[#2f80ed]">blue box</span> end frame, arrow movement
        </p>
      )}
      {cut.ledger && (
        <details className="mt-4">
          <summary className="text-[12px] text-muted-foreground">Continuity</summary>
          <dl className="m-0 mt-2 grid grid-cols-[auto_1fr] gap-x-3 gap-y-1 text-[12px]">
            {Object.entries(cut.ledger).map(([k, v]) => (
              <div key={k} className="contents">
                <dt className="text-muted-foreground">{k.replace(/_/g, ' ')}</dt>
                <dd className="m-0">{Array.isArray(v) ? v.join(', ') : String(v)}</dd>
              </div>
            ))}
          </dl>
        </details>
      )}
    </aside>
  );
}

function Field({ label, children }) {
  return (
    <section className="mb-3">
      <h4 className="m-0 mb-0.5 text-[12px] font-normal text-muted-foreground">{label}</h4>
      <div>{children}</div>
    </section>
  );
}
