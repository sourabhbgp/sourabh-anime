import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { toast } from 'sonner';
import { Toaster } from '@/components/ui/sonner';
import { Button } from '@/components/ui/button';
import { Kbd } from '@/components/ui/kbd';
import { api } from '@/lib/api.js';
import { openStream } from '@/lib/stream.js';
import {
  allFrames,
  getAnchor,
  getFocused,
  getFrame,
  getSelected,
  patchFrames,
  resetBoardState,
  setAnchor,
  setFocused,
  setGlobal,
  setSelected,
  toggleSelected,
  useGlobal,
} from '@/lib/store.js';
import { TopBar } from '@/features/TopBar.jsx';
import { Toolbar } from '@/features/Toolbar.jsx';
import { CutRow } from '@/features/CutRow.jsx';
import { BoardCtx, FILTERS, matches } from '@/features/FrameCard.jsx';
import { SelectionBar, Unplaced } from '@/features/Bars.jsx';
import { AddBoardDialog, HelpDialog, StoryDialog } from '@/features/Dialogs.jsx';
import { ReasonBox } from '@/features/ReasonBox.jsx';
import { DetailView } from '@/features/DetailView.jsx';

const PICTURE_WIDTH = 420;
const BOTTOM_BAR = 56;
const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;
const hasPicture = (id) => !!getFrame(id)?.v;

/** Scroll so the focused frame's whole cut row is in view (or the frame itself, for a very tall row). */
function reveal(id, smooth = true) {
  const box = id && document.querySelector(`[data-box="${CSS.escape(id)}"]`);
  if (!box) return;
  const row = box.closest('article') || box;
  const top = (document.getElementById('sticky')?.getBoundingClientRect().bottom || 0) + 8;
  const bottom = window.innerHeight - BOTTOM_BAR - 8;
  const r = row.getBoundingClientRect();
  const b = box.getBoundingClientRect();
  let dy = 0;
  if (r.height <= bottom - top) {
    if (r.top < top) dy = r.top - top;
    else if (r.bottom > bottom) dy = r.bottom - bottom;
  } else if (b.top < top || b.bottom + 90 > bottom) dy = b.top - top;
  if (dy) window.scrollTo({ top: window.scrollY + dy, behavior: smooth ? 'smooth' : 'auto' });
}

export function App() {
  const [boards, setBoards] = useState([]);
  const [current, setCurrent] = useState(null);
  const [board, setBoard] = useState(null);
  const [filter, setFilter] = useState('all');
  const [snap, setSnap] = useState(null); // frames in the filtered view, fixed when it was opened
  const [detail, setDetail] = useState(null);
  const [rejecting, setRejecting] = useState(null); // {frames, anchor}
  const [reasons, setReasons] = useState([]);
  const [help, setHelp] = useState(false);
  const [adding, setAdding] = useState(false);
  const [loaded, setLoaded] = useState(false);
  const [flip, setFlip] = useState(false);
  const [activeScene, setActiveScene] = useState(null);
  const [story, setStory] = useState(null);
  const stream = useRef(null);
  const undo = useRef([]);

  // ---------- loading ----------

  const refreshBoards = useCallback(() => api.boards().then((r) => (setBoards(r.boards), r)), []);

  const loadBoard = useCallback(async (id, why) => {
    const b = await api.board(id);
    if (why !== 'konte' && why !== 'resync') resetBoardState();
    patchFrames(b.frames, true);
    setGlobal({ counts: b.counts, locked: b.locked, canLock: b.canLock, seq: b.seq, agents: b.agents });
    setReasons(b.reasons || []);
    const { frames, ...meta } = b;
    setBoard(meta);
    return b;
  }, []);

  const open = useCallback(
    async (id) => {
      stream.current?.close();
      setCurrent(id);
      setDetail(null);
      setFilter('all');
      setSnap(null);
      undo.current = [];
      if (!id) return setBoard(null);
      const b = await loadBoard(id);
      stream.current = openStream(id, {
        since: b.seq,
        konteRev: b.konteRev,
        onReload: async (why, k) => {
          const nb = await loadBoard(id, why);
          stream.current?.setRev(nb.konteRev);
          if (why === 'konte' && k) {
            const parts = [];
            if (k.added?.length) parts.push(`${plural(k.added.length, 'cut', 'cuts')} added`);
            if (k.removed?.length) parts.push(`${plural(k.removed.length, 'cut', 'cuts')} removed`);
            toast(`Sheet changed${parts.length ? `: ${parts.join(', ')}` : ''}`);
          }
        },
      });
    },
    [loadBoard],
  );

  useEffect(() => {
    refreshBoards().then((r) => {
      setLoaded(true);
      open(r.current);
    });
    return () => stream.current?.close();
  }, [refreshBoards, open]);

  // ---------- what is in view ----------

  const cuts = board?.cuts || [];
  const rows = useMemo(() => (filter === 'all' || !snap ? cuts : cuts.filter((c) => c.panels.some((p) => snap.has(p.frame)))), [cuts, filter, snap]);
  const order = useMemo(() => {
    const seen = new Set();
    for (const c of rows) for (const p of c.panels) if (p.frame && (!snap || snap.has(p.frame))) seen.add(p.frame);
    return [...seen];
  }, [rows, snap]);
  const scenes = useMemo(() => {
    const out = [];
    for (const c of rows) {
      if (!out.length || out[out.length - 1].name !== c.scene) out.push({ name: c.scene, first: c.id, cuts: [] });
      out[out.length - 1].cuts.push(c);
    }
    return out;
  }, [rows]);
  const sceneOfFrame = useMemo(() => {
    const m = new Map();
    for (const c of rows) for (const p of c.panels) if (p.frame && !m.has(p.frame)) m.set(p.frame, c);
    return m;
  }, [rows]);

  // One frame always has focus.
  useEffect(() => {
    if (order.length && !order.includes(getFocused())) {
      setFocused(order[0]);
      setAnchor(order[0]);
    }
  }, [order]);

  const openFilter = useCallback((key) => {
    setFilter(key);
    setSnap(key === 'all' ? null : new Set([...allFrames().values()].filter((s) => matches(key, s)).map((s) => s.id)));
    window.scrollTo(0, 0);
  }, []);

  // ---------- focus ----------

  const focus = useCallback(
    (id, { smooth = true } = {}) => {
      if (!id) return;
      setFocused(id);
      const cut = sceneOfFrame.get(id);
      if (cut) setActiveScene(cut.scene);
      requestAnimationFrame(() => reveal(id, smooth));
    },
    [sceneOfFrame],
  );

  /** Next frame in view that still needs approval (wraps around); `skip` = frames just judged. */
  const nextNeeding = useCallback(
    (from, skip = []) => {
      const at = order.indexOf(from);
      for (let i = 1; i <= order.length; i++) {
        const id = order[(at + i) % order.length];
        if (!skip.includes(id) && getFrame(id)?.status === 'needs_approval') return id;
      }
      return null;
    },
    [order],
  );

  const move = useCallback(
    (to, extend = false) => {
      if (!order.length || !to) return;
      if (extend) {
        const a = getAnchor() ?? getFocused() ?? to;
        setAnchor(a);
        const [i, j] = [order.indexOf(a), order.indexOf(to)].sort((x, y) => x - y);
        setSelected(order.slice(i, j + 1).filter(hasPicture));
      } else setAnchor(to);
      focus(to);
    },
    [order, focus],
  );
  const step = (d) => {
    const at = order.indexOf(getFocused());
    return order[Math.max(0, Math.min(order.length - 1, at < 0 ? 0 : at + d))];
  };

  // ---------- verdicts ----------

  const targets = () => {
    const sel = getSelected();
    if (sel.size) return [...sel];
    return getFocused() ? [getFocused()] : [];
  };

  const undoLast = useRef(null);
  const judge = useCallback(
    async (ids, verdict, reason, { record = true } = {}) => {
      const states = ids.map(getFrame).filter((s) => s?.v);
      if (!states.length) return null;
      const before = states.map((s) => ({ frame: s.id, v: s.v, status: s.status, reason: s.reason }));
      try {
        const r = await api.verdict(current, { verdict, reason, items: states.map((s) => ({ frame: s.id, v: s.v })) });
        const sel = new Set(getSelected());
        for (const f of r.applied) sel.delete(f);
        setSelected(sel);
        if (r.stale.length) toast.warning(`${r.stale.map((x) => x.frame).join(', ')}: redrawn since, look again`, { id: 'stale' });
        if (record && r.applied.length) {
          undo.current.push(before.filter((b) => r.applied.includes(b.frame)));
          const what = r.applied.length === 1 ? r.applied[0] : plural(r.applied.length, 'frame', 'frames');
          const extra = r.round ? `, sent in round ${r.round.n}` : '';
          toast(`${verdict === 'approved' ? 'Approved' : 'Rejected'} ${what}${extra}`, {
            id: 'verdict',
            action: { label: 'Undo (U)', onClick: () => undoLast.current() },
          });
        }
        if (verdict === 'rejected' && reason) setReasons((rs) => [reason, ...rs.filter((x) => x !== reason)].slice(0, 9));
        return r;
      } catch (e) {
        toast.error(e.message);
        return null;
      }
    },
    [current],
  );

  /** After a verdict, focus moves to the next frame that needs approval. */
  const advanceAfter = useCallback(
    (applied) => {
      const from = getFocused();
      const next = nextNeeding(from, applied) || from;
      if (detail) setDetail(next);
      setAnchor(next);
      focus(next);
    },
    [nextNeeding, detail, focus],
  );

  const approve = useCallback(
    async (ids) => {
      const r = await judge(ids, 'approved');
      if (r?.applied.length) advanceAfter(r.applied);
    },
    [judge, advanceAfter],
  );

  const reject = useCallback(
    async (reason) => {
      const ids = rejecting.frames;
      setRejecting(null);
      const r = await judge(ids, 'rejected', reason);
      if (r?.applied.length) advanceAfter(r.applied);
    },
    [judge, rejecting, advanceAfter],
  );

  undoLast.current = async () => {
    const last = undo.current.pop();
    if (!last) return toast('Nothing to undo', { id: 'verdict' });
    const groups = {};
    for (const b of last) {
      const key = b.status === 'approved' ? 'approved' : b.status === 'rejected' ? `rejected:${b.reason}` : 'cleared';
      (groups[key] ||= []).push(b.frame);
    }
    for (const [key, frames] of Object.entries(groups)) {
      const [verdict, ...rest] = key.split(':');
      await judge(frames, verdict, rest.join(':'), { record: false });
    }
    if (detail) setDetail(last[0].frame);
    setAnchor(last[0].frame);
    focus(last[0].frame);
    toast(`Undone: ${last.map((b) => b.frame).join(', ')}`, { id: 'verdict' });
  };

  const send = useCallback(async () => {
    try {
      const r = await api.send(current);
      toast(r.round ? `Sent ${plural(r.round.frames.length, 'reject', 'rejects')} to agents, round ${r.round.n}` : 'No rejects waiting');
    } catch (e) {
      toast.error(e.message);
    }
  }, [current]);

  const startReject = () => {
    const t = targets().filter(hasPicture);
    if (t.length) setRejecting({ frames: t, anchor: getFocused() });
  };

  // ---------- clicks ----------

  const rangeTo = (id) => {
    const a = getAnchor() ?? getFocused() ?? id;
    const [i, j] = [order.indexOf(a), order.indexOf(id)].sort((x, y) => x - y);
    if (i < 0) return toggleSelected(id);
    setSelected(new Set([...getSelected(), ...order.slice(i, j + 1).filter(hasPicture)]));
    setFocused(id);
  };
  const actionsRef = useRef({});
  actionsRef.current = {
    click: (id, e) => {
      if (e.shiftKey) return rangeTo(id);
      if (e.metaKey || e.ctrlKey) return toggleSelected(id);
      setFocused(id);
      setAnchor(id);
    },
    check: (id, e) => {
      e.stopPropagation();
      if (e.shiftKey) rangeTo(id);
      else toggleSelected(id);
      setFocused(id);
    },
    open: (id) => {
      setFocused(id);
      setDetail(id);
    },
  };
  const ctx = useMemo(
    () => ({
      boardId: current,
      aspect: board?.aspect || [9, 16],
      width: PICTURE_WIDTH,
      actions: { click: (...a) => actionsRef.current.click(...a), check: (...a) => actionsRef.current.check(...a), open: (...a) => actionsRef.current.open(...a) },
    }),
    [current, board?.aspect],
  );

  // ---------- keys (docs/plans/studio-keys.md) ----------

  const keysRef = useRef();
  keysRef.current = (e) => {
    if (rejecting || help || adding || story || !board) return; // the reason box and dialogs own their keys
    const tag = e.target?.tagName;
    if ((tag === 'INPUT' && e.target.type !== 'checkbox') || tag === 'TEXTAREA') return;
    if (document.querySelector('[role=menu]')) return;
    const k = e.key;
    const meta = e.metaKey || e.ctrlKey;
    const lower = k.length === 1 ? k.toLowerCase() : k;
    const f = getFocused();

    if (meta && lower === 'z') undoLast.current();
    else if (meta && lower === 'a' && !detail) setSelected(order.filter(hasPicture));
    else if (meta || e.altKey) return;
    else if (lower === 'j' || k === 'ArrowDown' || k === 'ArrowRight') {
      if (detail) {
        const n = step(1);
        setDetail(n);
        move(n);
      } else move(step(1), e.shiftKey);
    } else if (lower === 'k' || k === 'ArrowUp' || k === 'ArrowLeft') {
      if (detail) {
        const n = step(-1);
        setDetail(n);
        move(n);
      } else move(step(-1), e.shiftKey);
    } else if (lower === 'n') {
      const n = nextNeeding(f);
      if (!n) toast('Nothing else needs approval', { id: 'next' });
      else {
        if (detail) setDetail(n);
        move(n);
      }
    } else if (k === 'Home' && !detail) move(order[0], e.shiftKey);
    else if (k === 'End' && !detail) move(order[order.length - 1], e.shiftKey);
    else if (lower === 'a') approve(detail ? [detail] : targets());
    else if (lower === 'r') {
      if (detail) hasPicture(detail) && setRejecting({ frames: [detail], anchor: detail, inDetail: true });
      else startReject();
    } else if (lower === 'u') undoLast.current();
    else if (lower === 'v' && detail) setFlip((x) => !x);
    else if (k === 'Escape') {
      if (detail) {
        setDetail(null);
        requestAnimationFrame(() => reveal(f, false));
      } else setSelected([]);
    } else if (detail) return;
    else if (lower === 'x' || k === ' ') f && hasPicture(f) && toggleSelected(f);
    else if (lower === 'c') {
      const cut = sceneOfFrame.get(f);
      if (cut) setSelected(new Set([...getSelected(), ...cut.panels.map((p) => p.frame).filter((id) => id && hasPicture(id))]));
    }
    else if (k === 'Enter') f && setDetail(f);
    else if (['1', '2', '3', '4'].includes(k)) openFilter(FILTERS[Number(k) - 1].key);
    else if (k === '.') openFilter(filter);
    else if (lower === 's') send();
    else if (k === '?') setHelp(true);
    else return;
    e.preventDefault();
  };
  useEffect(() => {
    const on = (e) => keysRef.current(e);
    window.addEventListener('keydown', on);
    return () => window.removeEventListener('keydown', on);
  }, []);
  useEffect(() => setFlip(false), [detail]);

  // ---------- page ----------

  const filterLabel = { needs: 'to review', approved: 'approved', rejected: 'rejected', all: 'in the board' }[filter];
  return (
    <BoardCtx.Provider value={ctx}>
      <div className="min-h-screen pb-16">
        <div id="sticky" className="sticky top-0 z-30">
          <TopBar boards={boards} current={current} title={board?.title} onSwitch={(id) => api.setCurrent(id).then(() => open(id))} onAdd={() => setAdding(true)} />
          {board && (
            <Toolbar
              filter={filter}
              onFilter={openFilter}
              newPill={<NewPill filter={filter} snap={snap} onRefresh={() => openFilter(filter)} />}
              scenes={scenes}
              activeScene={activeScene}
              onScene={(sc) => {
                setActiveScene(sc.name);
                document.getElementById(`cut-${sc.first}`)?.scrollIntoView({ block: 'start', behavior: 'smooth' });
              }}
              onCut={(id) => {
                const first = cuts.find((c) => c.id === id)?.panels.find((p) => p.frame)?.frame;
                if (first) move(first);
                else document.getElementById(`cut-${id}`)?.scrollIntoView({ block: 'start', behavior: 'smooth' });
              }}
              story={!!board.story}
              onStory={() => api.story(current).then((r) => setStory(r.text || 'The story file could not be read.'))}
              autoSend={!!board.settings?.autoSend}
              onAutoSend={(on) =>
                api.settings(current, { autoSend: on }).then(
                  (r) => setBoard((b) => ({ ...b, settings: r.settings })),
                  (e) => toast.error(e.message),
                )
              }
              onSend={send}
              onLock={() => api.lock(current).then(() => toast('Step 1 locked'), (e) => toast.error(e.message))}
            />
          )}
        </div>

        {loaded && !current && (
          <div className="mx-auto mt-24 max-w-md text-center">
            <h1 className="text-xl font-semibold">No board in Studio yet</h1>
            <p className="mt-2 text-sm text-muted-foreground">A board is a folder with a konte.json. Studio watches its frames folder and shows every picture as it lands.</p>
            <Button className="mt-5" onClick={() => setAdding(true)}>
              Add board
            </Button>
          </div>
        )}
        {board?.konteError && <p className="m-0 bg-warning-soft px-6 py-2 text-sm text-warning">konte.json could not be read ({board.konteError}). Showing the last good version.</p>}

        <main data-board={current || ''}>
          {rows.map((c, i) => (
            <div key={c.id}>
              {(i === 0 || rows[i - 1].scene !== c.scene) && <h2 className="m-0 border-b bg-muted/40 px-4 py-2 text-sm font-semibold lg:px-6">{c.scene}</h2>}
              <CutRow cut={c} filter={filter} snap={snap} />
            </div>
          ))}
          {board && filter !== 'all' && !rows.length && <p className="px-6 py-16 text-center text-muted-foreground">Nothing here right now.</p>}
        </main>
        {board && <Unplaced />}
      </div>

      {board && <SelectionBar onApprove={() => approve(targets())} onReject={startReject} onAll={() => setSelected(order.filter(hasPicture))} />}
      {detail && board && (
        <DetailView
          boardId={current}
          id={detail}
          aspect={board.aspect}
          cuts={cuts}
          order={order}
          flip={flip}
          filterLabel={filterLabel}
          onClose={() => setDetail(null)}
          onMove={(d) => {
            const n = order[order.indexOf(detail) + d];
            if (n) {
              setDetail(n);
              move(n);
            }
          }}
          onApprove={(id) => approve([id])}
          onReject={(id) => setRejecting({ frames: [id], anchor: id, inDetail: true })}
        />
      )}
      {rejecting && <ReasonBox frames={rejecting.frames} anchorId={rejecting.anchor} inDetail={!!rejecting.inDetail} reasons={reasons} onCancel={() => setRejecting(null)} onReject={reject} />}
      <HelpDialog open={help} onClose={() => setHelp(false)} />
      <StoryDialog text={story} onClose={() => setStory(null)} />
      <AddBoardDialog
        open={adding}
        onClose={() => setAdding(false)}
        onAdded={(id) => {
          setAdding(false);
          refreshBoards();
          open(id);
        }}
      />
      <Toaster position="top-right" offset={{ top: 220 }} />
    </BoardCtx.Provider>
  );
}

/** Frames that now match the filter but arrived after it was opened: they wait behind "N new". */
function NewPill({ filter, snap, onRefresh }) {
  useGlobal();
  if (filter === 'all' || !snap) return null;
  let n = 0;
  for (const s of allFrames().values()) if (!snap.has(s.id) && matches(filter, s)) n++;
  if (!n) return null;
  return (
    <button onClick={onRefresh} className="h-7 rounded-full bg-accent px-3 text-xs font-medium text-accent-foreground">
      {n} new to review <Kbd className="ml-1 h-4">.</Kbd>
    </button>
  );
}
