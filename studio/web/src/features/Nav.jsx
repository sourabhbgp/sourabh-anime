import { useState } from 'react';
import { Check, ChevronRight, Lock } from 'lucide-react';
import { cn } from '@/lib/utils';
import { allFrames, useFocusId, useG } from '@/lib/store.js';
import { framesOfCut, words } from './states.js';

export const NAV_W = 240;

/**
 * The project drawer (docs/plans/studio-cast-places-ux.md 3 and 11): the project name, then the pipeline as
 * numbered steps. Step 1 "Characters and places" (mandatory), step 2 "Scenes" (locked until step 1 is approved).
 * Later steps (Sound, Animation, Final cut) get added here as numbered steps when they exist.
 * With two or more boards in the project a heading "Boards" lists them, and the open board's steps sit under its
 * row as a tree (docs/plans/studio-drawer-hierarchy-brief.md): headings are 11 px uppercase labels, every row
 * (board, step, scene) has one style, nested rows hang off a thin guide line, a parent row has a chevron.
 */
export function Nav({ project, boards, current, onBoard, sections, gates, sectionOf, onGo }) {
  useG((g) => g.tick); // counts follow every frame change
  const focusId = useFocusId();
  const active = focusId ? sectionOf.get(focusId) : null;
  const [closed, toggle] = useClosed();
  const refs = sections.find((s) => s.key === 'refs');
  const scenes = sections.filter((s) => s.key !== 'refs');
  const refsState = refs ? stateOf(refs) : null;
  const step1Done = !refs || refsState.allApproved;
  const many = boards.length > 1;
  const nested = many; // the steps hang under the open board's row
  const scenesKey = `scenes:${current}`;
  const scenesOpen = !closed.has(scenesKey);
  const activeScene = scenes.some((s) => s.key === active);

  const steps = (
    <>
      {refs && (
        <Row
          step={1}
          nested={nested}
          section={active === 'refs'}
          onClick={() => onGo('refs')}
          name="Characters and places"
          sub={refsState.allApproved ? null : 'Approve before scenes'}
          mark={refsState.allApproved ? <Check className="size-3.5 text-success" /> : null}
          right={refsState.right}
          title={refsState.title}
          data={{ 'data-nav-section': 'refs', 'data-nav-done': refsState.allApproved ? '1' : '0' }}
        />
      )}
      {scenes.length > 0 && (
        <>
          <Row
            step={refs ? 2 : null}
            nested={nested}
            open={scenesOpen}
            onClick={() => toggle(scenesKey)}
            section={!scenesOpen && activeScene}
            name="Scenes"
            muted={!step1Done}
            right={!step1Done ? <Lock className="size-3.5 text-muted-foreground" /> : null}
            title={!step1Done ? 'Opens when step 1 is approved' : ''}
            data={{ 'data-nav-step': 'scenes', 'data-nav-locked': step1Done ? '0' : '1', 'aria-expanded': scenesOpen }}
          />
          {scenesOpen && (
            <Children deep={nested} data={{ 'data-nav-children': 'scenes' }}>
              {scenes.map((s) => {
                const st = stateOf(s);
                const gate = gates?.[s.key];
                const gated = !!gate && !gate.open;
                const waits = gated ? waitsText(gate, sections) : '';
                return (
                  <Row
                    key={s.key}
                    nested
                    section={active === s.key}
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
            </Children>
          )}
        </>
      )}
    </>
  );

  return (
    <aside data-nav className="fixed inset-y-0 left-0 z-30 flex flex-col border-r border-sidebar-border bg-sidebar text-sidebar-foreground" style={{ width: NAV_W }}>
      <div className="flex h-10 shrink-0 items-center border-b border-sidebar-border px-4 text-[14px] font-semibold" data-nav-project>
        <span className="truncate" title={project?.name || ''}>
          {project?.name || 'No project open'}
        </span>
      </div>
      <nav className="min-h-0 flex-1 overflow-y-auto pt-1 pb-4">
        {many ? (
          <>
            <Heading>Boards</Heading>
            {boards.map((b) => {
              const isCur = b.id === current;
              const open = isCur && !closed.has(`board:${b.id}`);
              const full = b.title || b.id;
              return (
                <div key={b.id}>
                  <Row
                    board={isCur}
                    open={open}
                    onClick={() => (isCur ? toggle(`board:${b.id}`) : onBoard(b.id))}
                    name={shortName(full, project?.name)}
                    right={b.counts?.needs_approval ? <Count n={b.counts.needs_approval} /> : null}
                    title={`${full}: ${b.counts?.needs_approval || 0} to review`}
                    data={{ 'data-nav-board': b.id, 'data-nav-current': isCur ? '1' : '0', 'aria-expanded': open }}
                  />
                  {open && (
                    <Children data={{ 'data-nav-children': 'board' }}>
                      {steps}
                    </Children>
                  )}
                </div>
              );
            })}
          </>
        ) : (
          <div className="mt-1">{steps}</div>
        )}
      </nav>
    </aside>
  );
}

/**
 * The drawer name of a board: a title "<Project>: <rest>" shows "<Rest>" when the project name is the header.
 * "Thoda Waqt: character options" in project "Thoda Waqt" -> "Character options".
 */
export function shortName(title, projectName) {
  const p = `${projectName || ''}: `;
  if (!projectName || !title.startsWith(p) || title.length === p.length) return title;
  const rest = title.slice(p.length).trim();
  return rest.charAt(0).toUpperCase() + rest.slice(1);
}

/** Which parent rows are collapsed ("board:<id>", "scenes:<id>"), remembered per viewer. */
function useClosed() {
  const [closed, setClosed] = useState(() => {
    try {
      return new Set(JSON.parse(localStorage.getItem('studio.nav.closed') || '[]'));
    } catch {
      return new Set();
    }
  });
  const toggle = (k) =>
    setClosed((prev) => {
      const next = new Set(prev);
      if (next.has(k)) next.delete(k);
      else next.add(k);
      try {
        localStorage.setItem('studio.nav.closed', JSON.stringify([...next]));
      } catch {
        /* private window: still works for this visit */
      }
      return next;
    });
  return [closed, toggle];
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

/** A section heading: 11 px uppercase muted, never clickable-looking. */
function Heading({ children }) {
  return (
    <div data-nav-heading className="mt-3 flex h-7 items-end px-4 pb-1.5 text-[11px] font-semibold tracking-[0.08em] text-muted-foreground uppercase select-none">
      {children}
    </div>
  );
}

/**
 * Nested rows: a thin guide line under the parent's mark column (tree style). Top-level parents sit 8 px in, so the
 * line is at 24 px; a parent that is itself nested starts at the group's edge, so its line is 16 px further in.
 */
function Children({ deep, children, data }) {
  return (
    <div role="group" {...data} className={cn('mt-0.5 mb-1 border-l border-sidebar-border pl-1', deep ? 'ml-4' : 'ml-6')}>
      {children}
    </div>
  );
}

/**
 * One row style for boards, steps and scenes.
 * board: the open board (accent fill and a 2 px bar on the left); section: the focused section (lighter fill).
 * open: a parent row (true or false shows the chevron). A long name takes two lines, then ends in an ellipsis.
 */
function Row({ step, nested, board, section, open, onClick, name, sub, mark, right, title, muted, data }) {
  const Tag = onClick ? 'button' : 'div';
  const parent = open !== undefined;
  return (
    <Tag
      type={onClick ? 'button' : undefined}
      onClick={onClick}
      title={title || (typeof name === 'string' ? name : undefined)}
      {...data}
      className={cn(
        'relative mb-px flex items-start gap-2 rounded-[6px] px-2 py-1.5 text-left text-[13px]',
        nested ? 'mr-2 w-[calc(100%-8px)]' : 'mx-2 w-[calc(100%-16px)]',
        onClick && 'hover:bg-sidebar-accent',
        board && 'bg-sidebar-accent font-medium before:absolute before:inset-y-1 before:left-0 before:w-[2px] before:rounded-full before:bg-primary',
        section && 'bg-sidebar-accent/50 font-medium',
        muted && 'text-muted-foreground',
      )}
    >
      <span className="grid h-5 w-4 shrink-0 place-items-center text-[12px] font-semibold text-muted-foreground tabular">{step != null ? step : mark}</span>
      <span className="min-w-0 flex-1">
        <span className="line-clamp-2 leading-5 break-words">{name}</span>
        {sub && <span className="block text-[12px] leading-4 font-normal text-muted-foreground">{sub}</span>}
      </span>
      {/* a fixed column that starts at the same x: a count going from 9 to 10 never moves anything */}
      <span className="flex h-5 w-7 shrink-0 items-center gap-1">
        {step != null && mark}
        {right}
      </span>
      {parent && <ChevronRight data-nav-chevron className={cn('mt-[3px] size-3.5 shrink-0 text-muted-foreground transition-transform duration-150', open && 'rotate-90')} />}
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
