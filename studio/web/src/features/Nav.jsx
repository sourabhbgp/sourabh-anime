import { Check, Lock } from 'lucide-react';
import { cn } from '@/lib/utils';
import { allFrames, useFocusId, useG } from '@/lib/store.js';
import { framesOfCut, words } from './states.js';

export const NAV_W = 240;

/**
 * The project drawer (docs/plans/studio-cast-places-ux.md 3 and 11): the project name, then the pipeline as
 * numbered steps. Step 1 "Characters and places" (mandatory), step 2 "Scenes" (locked until step 1 is approved).
 * Later steps (Sound, Animation, Final cut) get added here as numbered steps when they exist.
 * With two or more boards in the project a first group "Boards" lists them.
 */
export function Nav({ project, boards, current, onBoard, sections, gates, sectionOf, onGo }) {
  useG((g) => g.tick); // counts follow every frame change
  const focusId = useFocusId();
  const active = focusId ? sectionOf.get(focusId) : null;
  const refs = sections.find((s) => s.key === 'refs');
  const scenes = sections.filter((s) => s.key !== 'refs');
  const refsState = refs ? stateOf(refs) : null;
  const step1Done = !refs || refsState.allApproved;
  return (
    <aside data-nav className="fixed inset-y-0 left-0 z-30 flex flex-col border-r border-sidebar-border bg-sidebar text-sidebar-foreground" style={{ width: NAV_W }}>
      <div className="flex h-10 shrink-0 items-center border-b border-sidebar-border px-4 text-[14px] font-semibold" data-nav-project>
        <span className="truncate" title={project?.name || ''}>
          {project?.name || 'No project open'}
        </span>
      </div>
      <nav className="min-h-0 flex-1 overflow-y-auto pb-4">
        {boards.length > 1 && (
          <>
            <Label>Boards</Label>
            {boards.map((b) => (
              <Row key={b.id} active={b.id === current} onClick={() => onBoard(b.id)} name={b.title || b.id} right={b.counts?.needs_approval ? <Count n={b.counts.needs_approval} /> : null} title={`${b.counts?.needs_approval || 0} to review`} data={{ 'data-nav-board': b.id }} />
            ))}
          </>
        )}
        {refs && (
          <div className="mt-2">
            <Row
              step={1}
              active={active === 'refs'}
              onClick={() => onGo('refs')}
              name="Characters and places"
              sub={refsState.allApproved ? null : 'Approve before scenes'}
              mark={refsState.allApproved ? <Check className="size-3.5 text-success" /> : null}
              right={refsState.right}
              title={refsState.title}
              data={{ 'data-nav-section': 'refs', 'data-nav-done': refsState.allApproved ? '1' : '0' }}
            />
          </div>
        )}
        {scenes.length > 0 && (
          <div className="mt-2">
            <Row
              step={refs ? 2 : null}
              header
              name="Scenes"
              muted={!step1Done}
              right={!step1Done ? <Lock className="size-3.5 text-muted-foreground" /> : null}
              title={!step1Done ? 'Opens when step 1 is approved' : ''}
              data={{ 'data-nav-step': 'scenes', 'data-nav-locked': step1Done ? '0' : '1' }}
            />
            {scenes.map((s) => {
              const st = stateOf(s);
              const gate = gates?.[s.key];
              const gated = !!gate && !gate.open;
              const waits = gated ? waitsText(gate, sections) : '';
              return (
                <Row
                  key={s.key}
                  indent
                  active={active === s.key}
                  onClick={() => onGo(s.key)}
                  name={s.name}
                  muted={gated}
                  mark={gated ? <Lock className="size-3.5 text-muted-foreground" /> : st.allApproved ? <Check className="size-3.5 text-success" /> : null}
                  right={st.toReview ? <Count n={st.toReview} /> : gated || st.allApproved ? null : st.right}
                  title={gated ? `Waits for: ${waits}` : st.title}
                  data={{ 'data-nav-section': s.key, 'data-nav-gated': gated ? '1' : '0' }}
                />
              );
            })}
          </div>
        )}
      </nav>
    </aside>
  );
}

/** Counts of one section from the live frames. */
function stateOf(section) {
  const frames = allFrames();
  let toReview = 0;
  let approved = 0;
  for (const id of section.frames) {
    const st = frames.get(id)?.status;
    if (st === 'needs_approval') toReview++;
    else if (st === 'approved') approved++;
  }
  const total = section.frames.length;
  const allApproved = total > 0 && approved === total;
  return {
    toReview,
    allApproved,
    right: toReview ? <Count n={toReview} /> : allApproved ? null : <span className="text-[12px] text-muted-foreground tabular">{`${approved}/${total}`}</span>,
    title: `${toReview} to review, ${approved} of ${total} approved`,
  };
}

/** "The girl, from behind (to review); The gate, night (not drawn yet)" */
export function waitsText(gate, sections) {
  const refs = sections.find((s) => s.key === 'refs');
  const frames = allFrames();
  return (gate?.waits || []).map((id) => `${refs?.names.get(id) || id} (${words(frames.get(id)) || 'not drawn yet'})`).join('; ');
}

const Count = ({ n }) => <span className="text-[12px] font-semibold text-primary tabular">{n}</span>;

function Label({ children }) {
  return <div className="flex h-7 items-end px-4 pb-1 text-[12px] text-muted-foreground">{children}</div>;
}

function Row({ step, header, indent, active, onClick, name, sub, mark, right, title, muted, data }) {
  const Tag = onClick ? 'button' : 'div';
  return (
    <Tag
      type={onClick ? 'button' : undefined}
      onClick={onClick}
      title={title || undefined}
      {...data}
      className={cn(
        'mx-2 flex w-[calc(100%-16px)] items-start gap-2 rounded-[6px] px-2 py-1.5 text-left text-[13px]',
        onClick && 'hover:bg-sidebar-accent',
        active && 'bg-sidebar-accent font-medium',
        muted && 'text-muted-foreground',
        indent && 'pl-8',
      )}
    >
      <span className="grid h-5 w-4 shrink-0 place-items-center text-[12px] font-semibold text-muted-foreground tabular">{step != null ? step : mark}</span>
      <span className="min-w-0 flex-1">
        <span className={cn('block truncate leading-5', header && 'font-medium')}>{name}</span>
        {sub && <span className="block text-[12px] leading-4 text-muted-foreground">{sub}</span>}
      </span>
      {/* a fixed column that starts at the same x: a count going from 9 to 10 never moves anything */}
      <span className="flex h-5 w-7 shrink-0 items-center gap-1">
        {step != null && mark}
        {right}
      </span>
    </Tag>
  );
}

/** Sections of the board in order: the refs (if any), then each scene. frames = its slot ids. */
export function sectionsOf(cuts) {
  const out = [];
  const byKey = new Map();
  const taken = new Set(); // a picture shared by a ref and a scene panel is the ref (refs come first)
  for (const c of cuts) {
    let s = byKey.get(c.sceneKey);
    if (!s) {
      s = { key: c.sceneKey, name: c.refs ? 'Characters and places' : c.scene, frames: [], names: new Map(), cut: c.id };
      byKey.set(c.sceneKey, s);
      out.push(s);
    }
    for (const id of framesOfCut(c)) if (!taken.has(id)) (taken.add(id), s.frames.push(id));
    if (c.refs) for (const p of c.panels) if (p.frame) s.names.set(p.frame, p.name || p.frame);
  }
  return out;
}
