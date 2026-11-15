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
import { AddBoardDialog, HelpDialog, RejectDialog } from '@/features/Dialogs.jsx';
import { DetailView } from '@/features/DetailView.jsx';

const PICTURE_WIDTH = 420;
const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;

export function App() {
  const [boards, setBoards] = useState([]);
  const [current, setCurrent] = useState(null);
  const [board, setBoard] = useState(null);
  const [filter, setFilter] = useState('all');
  const [snap, setSnap] = useState(null); // frames in the filtered view, fixed when it was opened
  const [detail, setDetail] = useState(null);
  const [rejecting, setRejecting] = useState(null);
  const [help, setHelp] = useState(false);
  const [adding, setAdding] = useState(false);
  const [loaded, setLoaded] = useState(false);
  const stream = useRef(null);
  const undo = useRef([]);

  // ---------- loading ----------

  const refreshBoards = useCallback(() => api.boards().then((r) => (setBoards(r.boards), r)), []);

  const loadBoard = useCallback(async (id, why) => {
    const b = await api.board(id);
    if (why !== 'konte' && why !== 'resync') resetBoardState();
    patchFrames(b.frames, true);
    setGlobal({ counts: b.counts, locked: b.locked, canLock: b.canLock, seq: b.seq, agents: b.agents });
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
    for (const c of rows) if (!out.length || out[out.length - 1].name !== c.scene) out.push({ name: c.scene, first: c.id });
    return out;
  }, [rows]);

  const openFilter = useCallback((key) => {
    setFilter(key);
    setSnap(key === 'all' ? null : new Set([...allFrames().values()].filter((s) => matches(key, s)).map((s) => s.id)));
    window.scrollTo(0, 0);
  }, []);

  // ---------- verdicts ----------

  const targets = () => {
    const sel = getSelected();
    if (sel.size) return [...sel];
    return getFocused() ? [getFocused()] : [];
  };

  const moveFocus = useCallback(
    (d, extend = false) => {
      if (!order.length) return;
      const at = order.indexOf(getFocused());
      const next = order[Math.max(0, Math.min(order.length - 1, at < 0 ? 0 : at + d))];
      if (extend) {
        const a = getAnchor() ?? getFocused() ?? next;
        setAnchor(a);
        const [i, j] = [order.indexOf(a), order.indexOf(next)].sort((x, y) => x - y);
        setSelected(order.slice(i, j + 1).filter((id) => getFrame(id)?.v));
      } else setAnchor(next);
      setFocused(next);
      document.querySelector(`[data-box="${CSS.escape(next)}"]`)?.scrollIntoView({ block: 'nearest' });
    },
    [order],
  );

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
        if (r.stale.length) toast.warning(`${r.stale.map((x) => x.frame).join(', ')}: redrawn since, look again`);
        if (record && r.applied.length) undo.current.push(before.filter((b) => r.applied.includes(b.frame)));
        if (r.round) toast(`Sent ${plural(r.round.frames.length, 'reject', 'rejects')} in round ${r.round.n}`);
        return r;
      } catch (e) {
        toast.error(e.message);
        return null;
      }
    },
    [current],
  );

  const approve = useCallback(
    async (ids, { advance } = {}) => {
      const r = await judge(ids, 'approved');
      if (r?.applied.length && advance) advance();
    },
    [judge],
  );

  const undoLast = useCallback(async () => {
    const last = undo.current.pop();
    if (!last) return toast('Nothing to undo');
    const groups = {};
    for (const b of last) {
      const key = b.status === 'approved' ? 'approved' : b.status === 'rejected' ? `rejected:${b.reason}` : 'cleared';
      (groups[key] ||= []).push(b.frame);
    }
    for (const [key, frames] of Object.entries(groups)) {
      const [verdict, ...rest] = key.split(':');
      await judge(frames, verdict, rest.join(':'), { record: false });
    }
    toast(`Undone: ${last.map((b) => b.frame).join(', ')}`);
  }, [judge]);

  const send = useCallback(async () => {
    try {
      const r = await api.send(current);
      toast(r.round ? `Sent ${plural(r.round.frames.length, 'reject', 'rejects')} to agents, round ${r.round.n}` : 'No rejects waiting');
    } catch (e) {
      toast.error(e.message);
    }
  }, [current]);

  // ---------- clicks and keys ----------

  const rangeTo = (id) => {
    const a = getAnchor() ?? getFocused() ?? id;
    const [i, j] = [order.indexOf(a), order.indexOf(id)].sort((x, y) => x - y);
    if (i < 0) return toggleSelected(id);
    setSelected(new Set([...getSelected(), ...order.slice(i, j + 1).filter((f) => getFrame(f)?.v)]));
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
    open: (id) => setDetail(id),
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

  const keysRef = useRef();
  keysRef.current = (e) => {
    if (detail || rejecting || help || adding) return;
    const tag = e.target?.tagName;
    if (tag === 'INPUT' && e.target.type !== 'checkbox') return;
    if (tag === 'TEXTAREA' || document.querySelector('[role=dialog][data-state=open], [role=menu]')) return;
    const k = e.key;
    const meta = e.metaKey || e.ctrlKey;
    if (meta && (k === 'a' || k === 'A')) {
      setSelected(order.filter((id) => getFrame(id)?.v));
    } else if (meta || e.altKey) {
      return;
    } else if (k === '?') setHelp(true);
    else if (k === 'Escape') setSelected([]);
    else if (['1', '2', '3', '4'].includes(k)) openFilter(FILTERS[Number(k) - 1].key);
    else if (k === '.') openFilter(filter);
    else if (k === 'j' || k === 'J' || k === 'ArrowRight' || k === 'ArrowDown') moveFocus(1, e.shiftKey);
    else if (k === 'k' || k === 'K' || k === 'ArrowLeft' || k === 'ArrowUp') moveFocus(-1, e.shiftKey);
    else if (k === 'x' || k === 'X') getFocused() && toggleSelected(getFocused());
    else if (k === 'a' || k === 'A') {
      const single = !getSelected().size;
      approve(targets(), { advance: single ? () => moveFocus(1) : null });
    } else if (k === 'r' || k === 'R') {
      const t = targets().filter((id) => getFrame(id)?.v);
      if (t.length) setRejecting(t);
    } else if (k === 'Enter' || k === ' ') getFocused() && setDetail(getFocused());
    else if (k === 'u' || k === 'U') undoLast();
    else if (k === 's' || k === 'S') send();
    else return;
    e.preventDefault();
  };
  useEffect(() => {
    const on = (e) => keysRef.current(e);
    window.addEventListener('keydown', on);
    return () => window.removeEventListener('keydown', on);
  }, []);

  // ---------- detail view ----------

  const detailMove = useCallback(
    (d) => {
      const at = order.indexOf(detail);
      const next = order[at + d];
      if (next) {
        setDetail(next);
        setFocused(next);
      }
    },
    [order, detail],
  );
  const closeDetail = useCallback(() => {
    const id = detail;
    setDetail(null);
    if (id) requestAnimationFrame(() => document.querySelector(`[data-box="${CSS.escape(id)}"]`)?.scrollIntoView({ block: 'nearest' }));
  }, [detail]);
  const detailApprove = useCallback((id) => approve([id], { advance: () => detailMove(1) }), [approve, detailMove]);
  const detailReject = useCallback((id) => setRejecting([id]), []);

  const doReject = async (reason) => {
    const ids = rejecting;
    setRejecting(null);
    const r = await judge(ids, 'rejected', reason);
    if (r?.applied.length && detail && ids.length === 1 && ids[0] === detail) detailMove(1);
    else if (r?.applied.length && ids.length === 1 && !getSelected().size) moveFocus(1);
  };

  // ---------- page ----------

  const filterLabel = { needs: 'to review', approved: 'approved', rejected: 'rejected', all: 'in the board' }[filter];
  return (
    <BoardCtx.Provider value={ctx}>
      <div className="min-h-screen pb-16">
        <div className="sticky top-0 z-30">
          <TopBar
            boards={boards}
            current={current}
            title={board?.title}
            onSwitch={(id) => api.setCurrent(id).then(() => open(id))}
            onAdd={() => setAdding(true)}
          />
          {board && (
            <Toolbar
              filter={filter}
              onFilter={openFilter}
              newPill={<NewPill filter={filter} snap={snap} onRefresh={() => openFilter(filter)} />}
              scenes={scenes}
              onScene={(id) => document.getElementById(`cut-${id}`)?.scrollIntoView({ block: 'start' })}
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

      {board && <SelectionBar onApprove={() => approve(targets())} onReject={() => setRejecting(targets().filter((id) => getFrame(id)?.v))} onAll={() => setSelected(order.filter((id) => getFrame(id)?.v))} />}
      {detail && board && (
        <DetailView
          boardId={current}
          id={detail}
          aspect={board.aspect}
          cuts={cuts}
          order={order}
          filterLabel={filterLabel}
          onClose={closeDetail}
          onMove={detailMove}
          onApprove={detailApprove}
          onReject={detailReject}
        />
      )}
      <RejectDialog frames={rejecting} onCancel={() => setRejecting(null)} onReject={doReject} />
      <HelpDialog open={help} onClose={() => setHelp(false)} />
      <AddBoardDialog
        open={adding}
        onClose={() => setAdding(false)}
        onAdded={(id) => {
          setAdding(false);
          refreshBoards();
          open(id);
        }}
      />
      <Toaster position="bottom-right" />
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
