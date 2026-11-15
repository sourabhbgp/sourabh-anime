import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Button } from '@/components/ui/button';
import { api } from '@/lib/api.js';
import { openStream } from '@/lib/stream.js';
import { isLight, setLight } from '@/lib/theme.js';
import {
  allFrames,
  getAnchor,
  getFocused,
  getFrame,
  getGlobal,
  getSelected,
  onNewVersion,
  patchFrames,
  resetBoardState,
  setGates,
  say,
  setAnchor,
  setFocused,
  setGlobal,
  setSelected,
  toggleSelected,
  useFocusId,
  useG,
} from '@/lib/store.js';
import { TopBar } from '@/features/TopBar.jsx';
import { StatusLine } from '@/features/StatusLine.jsx';
import { Board, useColumns } from '@/features/Board.jsx';
import { LookCloser, Review } from '@/features/Review.jsx';
import { TextSheet } from '@/features/TextSheet.jsx';
import { BoardCtx } from '@/features/Slot.jsx';
import { GoToDialog, KeysDialog, StoryDialog } from '@/features/Dialogs.jsx';
import { NAV_W, Nav, sectionsOf, waitsText } from '@/features/Nav.jsx';
import { ReasonBox } from '@/features/ReasonBox.jsx';
import { HoldBox } from '@/features/HoldBox.jsx';
import { FILTERS, framesOfCut, matches, words } from '@/features/states.js';
import { Lock } from 'lucide-react';

/** The shape a ref's box takes: its picture's real shape, else its declared aspect, else 16:9 (character) or the board's (place). */
function refShape(p, boardAspect) {
  const s = p.frame && getFrame(p.frame);
  if (s?.w && s?.h) return [s.w, s.h];
  if (p.aspect) return p.aspect;
  return p.kind === 'place' ? boardAspect : [16, 9];
}

/** Scenes closed by the gate with nothing drawn in them: they collapse to their waiting line. Sorted keys, joined. */
function collapsedOf(gates, cuts) {
  const closed = Object.entries(gates || {}).filter(([, g]) => !g.open).map(([k]) => k);
  if (!closed.length) return '';
  return closed
    .filter((k) => cuts.every((c) => c.refs || c.sceneKey !== k || c.panels.every((p) => !p.frame || !getFrame(p.frame)?.v)))
    .sort()
    .join(',');
}

const TOP = 40;
const STATUS = 32;
const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;
const hasPicture = (id) => !!getFrame(id)?.v;
const store = (k, v) => {
  try {
    localStorage.setItem(k, v);
  } catch {
    /* private window */
  }
};
const read = (k) => {
  try {
    return localStorage.getItem(k);
  } catch {
    return null;
  }
};

// The Board's geometry (set by Board): where any frame is, rendered or not.
const boardApi = { current: null };

/** Board: scroll only when the focused cut is not fully visible, and then just enough to show the whole cut. */
function reveal(id, behavior = 'smooth') {
  const r = id && boardApi.current?.boxOf(id);
  if (!r || !document.querySelector('main[data-view="board"]')) return;
  const top = window.scrollY + TOP + 8;
  const bottom = window.scrollY + window.innerHeight - STATUS - 8;
  let dy = 0;
  if (r.cutBottom - r.cutTop > bottom - top) {
    if (r.top < top || r.top + r.height > bottom) dy = r.top - top;
  } else if (r.cutTop < top) dy = r.cutTop - top;
  else if (r.cutBottom > bottom) dy = r.cutBottom - bottom;
  if (dy) window.scrollTo({ top: window.scrollY + dy, behavior });
}

export function App() {
  const [boards, setBoards] = useState([]); // the boards of the open project only
  const [project, setProject] = useState(null);
  const [current, setCurrent] = useState(null);
  const [board, setBoard] = useState(null);
  const [filter, setFilter] = useState('all');
  const [snap, setSnap] = useState(null); // frames of the filtered list, fixed when it was opened
  const [view, setView] = useState('board');
  const [closer, setCloser] = useState(false);
  // The cut Review shows. A picture shared by two cuts belongs to both, so the cut is kept, not derived.
  const [cutId, setCutId] = useState(null);
  const cutIdRef = useRef(null);
  cutIdRef.current = cutId;
  const [end, setEnd] = useState(null);
  const [rejecting, setRejecting] = useState(null);
  const [holding, setHolding] = useState(false);
  const [reasons, setReasons] = useState([]);
  const [keysOpen, setKeysOpen] = useState(false);
  const [goto, setGoto] = useState(false);
  const [story, setStory] = useState(null);
  const [sheet, setSheet] = useState(read('studio.sheet') === '1');
  const [light, setLightState] = useState(isLight());
  // The project drawer: remembered; on the first run open when the window is 1280 px or wider.
  const [nav, setNav] = useState(() => {
    const v = read('studio.nav');
    return v == null ? window.innerWidth >= 1280 : v === '1';
  });
  const navW = nav ? NAV_W : 0;
  const [loaded, setLoaded] = useState(false);
  const stream = useRef(null);
  const undo = useRef([]);
  const pending = useRef(new Set()); // frames whose verdict is on its way to the server
  const lockedUntil = useRef({}); // frame -> time: a redraw just landed on it, A and R wait

  useEffect(() => setGlobal({ marks: read('studio.marks') === '1' }), []);

  // ---------- loading ----------

  // The open project's boards (the drawer's "Boards" group), refreshed every 5 s while the page is visible.
  // Studio shows one project: the orchestrator opens it (`cli.mjs open`); when the project changes, the page follows.
  const currentRef = useRef(null);
  const projectRef = useRef(undefined);
  const refreshBoards = useCallback(
    () =>
      api.boards().then((r) => {
        setBoards(r.boards || []);
        setProject(r.project || null);
        const key = r.project?.key || null;
        if (projectRef.current !== undefined && key !== projectRef.current) {
          projectRef.current = key;
          openRef.current?.(r.current);
        } else projectRef.current = key;
        return r;
      }),
    [],
  );
  const openRef = useRef(null);
  useEffect(() => {
    const t = setInterval(() => document.visibilityState === 'visible' && refreshBoards().catch(() => {}), 5000);
    return () => clearInterval(t);
  }, [refreshBoards]);

  const loadBoard = useCallback(async (id, why) => {
    const b = await api.board(id);
    if (why !== 'konte' && why !== 'resync') resetBoardState();
    patchFrames(b.frames, true);
    setGlobal({ counts: b.counts, locked: b.locked, canLock: b.canLock, seq: b.seq, agents: b.agents, hold: b.hold || { hold: false, note: '' } });
    setGates(b.gates || {});
    setReasons(b.reasons || []);
    const { frames, ...meta } = b;
    setBoard(meta);
    return b;
  }, []);

  const openFilter = useCallback((key, { keepScroll = false } = {}) => {
    setFilter(key);
    setSnap(key === 'all' ? null : new Set([...allFrames().values()].filter((s) => matches(key, s)).map((s) => s.id)));
    setSelected([]); // a selection never reaches frames that left the view
    setEnd(null);
    if (!keepScroll) window.scrollTo(0, 0);
  }, []);

  const open = useCallback(
    async (id) => {
      stream.current?.close();
      setCurrent(id);
      currentRef.current = id;
      setView('board');
      setCloser(false);
      setEnd(null);
      undo.current = [];
      if (!id) return setBoard(null);
      const b = await loadBoard(id);
      // He lands on "To review" (or All when nothing needs review).
      openFilter(b.counts.needs_approval > 0 ? 'needs' : 'all');
      if (!b.counts.drawn) say('Nothing drawn yet. Pictures appear here as agents write them', 'muted');
      else setGlobal({ msg: null });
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
            say(`Sheet changed${parts.length ? `: ${parts.join(', ')}` : ''}`);
          }
        },
      });
    },
    [loadBoard, openFilter],
  );

  openRef.current = open;
  useEffect(() => {
    refreshBoards().then((r) => {
      setLoaded(true);
      open(r.current); // the board the orchestrator opened last
    });
    return () => stream.current?.close();
  }, [refreshBoards, open]);

  // A redraw landing on the focused frame: it swaps, the message says so, A and R wait 800 ms.
  useEffect(
    () =>
      onNewVersion((id) => {
        if (id !== getFocused()) return;
        lockedUntil.current[id] = Date.now() + 800;
        if (getGlobal().flipped === id) setGlobal({ flipped: null });
        say(`New version of ${id} landed. Look again`, 'amber');
      }),
    [],
  );

  // ---------- what is in view ----------

  const cuts = useMemo(() => board?.cuts || [], [board]);
  // The gate (studio-cast-places-ux.md 5): a scene closed by its refs with nothing drawn collapses to one line.
  const gatesKey = useG((g) => g.gatesKey);
  const gates = useMemo(() => JSON.parse(gatesKey || '{}'), [gatesKey]);
  const collapsedKey = useG(() => collapsedOf(gates, cuts));
  const rows = useMemo(() => {
    const listed = filter === 'all' || !snap ? cuts : cuts.filter((c) => c.panels.some((p) => snap.has(p.frame)));
    if (!collapsedKey) return listed;
    const coll = new Set(collapsedKey.split(','));
    const keep = new Set(listed);
    const out = [];
    const placed = new Set();
    for (const c of cuts) {
      if (!c.refs && coll.has(c.sceneKey)) {
        if (!placed.has(c.sceneKey) && (filter === 'all' || filter === 'needs')) out.push({ id: `gate-${c.sceneKey}`, gate: true, scene: c.scene, sceneKey: c.sceneKey, panels: [] });
        placed.add(c.sceneKey);
      } else if (keep.has(c)) out.push(c);
    }
    return out;
  }, [cuts, filter, snap, collapsedKey]);
  // Refs: each in its own real shape; the key changes when a picture lands in another shape (its row reflows once).
  const refPanels = useMemo(() => cuts.filter((c) => c.refs).flatMap((c) => c.panels), [cuts]);
  const boardAspect = board?.aspect || [16, 9];
  const shapesKey = useG(() => refPanels.map((p) => refShape(p, boardAspect).join('x')).join(','));
  const shapeOf = useCallback((p) => refShape(p, boardAspect), [boardAspect]);
  // Sections: Characters and places, then each scene (the drawer, the gate lines).
  const sections = useMemo(() => sectionsOf(cuts), [cuts]);
  const sectionOf = useMemo(() => {
    const m = new Map();
    for (const sc of sections) for (const id of sc.frames) m.set(id, sc.key);
    return m;
  }, [sections]);
  // J, K and the arrows walk every picture of the listed cuts, dimmed ones included; a shared picture once.
  const order = useMemo(() => [...new Set(rows.flatMap(framesOfCut))], [rows]);
  // N and the moves after a verdict look at the live board, in board order.
  const boardOrder = useMemo(() => [...new Set(cuts.flatMap(framesOfCut))], [cuts]);
  const cutOf = useMemo(() => {
    const m = new Map();
    for (const c of cuts) for (const p of c.panels) if (p.frame && !m.has(p.frame)) m.set(p.frame, c);
    return m;
  }, [cuts]);
  const autoCols = useColumns(board?.aspect || [16, 9], navW);
  // Picture size on the Board: a column count 1 to 8, or Auto (the spec rule); remembered per board.
  const [colsPref, setColsPref] = useState('auto');
  useEffect(() => setColsPref(current ? read(`studio.cols.${current}`) || 'auto' : 'auto'), [current]);
  const cols = colsPref === 'auto' ? autoCols : Number(colsPref);
  const setCols = useCallback(
    (v) => {
      setColsPref(String(v));
      store(`studio.cols.${current}`, String(v));
      // keep the focused frame in view at the new size
      requestAnimationFrame(() => requestAnimationFrame(() => reveal(getFocused(), 'auto')));
    },
    [current],
  );

  // One frame always has focus.
  useEffect(() => {
    if (order.length && !order.includes(getFocused())) {
      setFocused(order[0]);
      setAnchor(order[0]);
    }
  }, [order]);

  // A scene opens (its refs all approved) or closes again: one line in the message slot.
  const lastGates = useRef(null);
  useEffect(() => {
    const before = lastGates.current;
    lastGates.current = { board: current, gates };
    if (!before || before.board !== current) return;
    for (const [k, g] of Object.entries(gates)) {
      const was = before.gates[k];
      if (!was) continue;
      const name = sections.find((x) => x.key === k)?.name || k;
      if (!was.open && g.open) say(`${name} is open for drawing`, 'green');
      else if (was.open && !g.open) say(`${name} waits again: ${waitsText(g, sections)}`, 'amber');
    }
  }, [gates, current, sections]);

  // ---------- focus ----------

  const cutsRef = useRef([]);
  cutsRef.current = board?.cuts || [];
  const focus = useCallback((id, cutHint = null) => {
    if (!id) return;
    if (getGlobal().flipped && getGlobal().flipped !== id) setGlobal({ flipped: null });
    setFocused(id);
    setCutId((cur) => {
      if (cutHint) return cutHint;
      const c = cutsRef.current.find((x) => x.id === cur);
      if (c && c.panels.some((p) => p.frame === id)) return cur;
      return cutsRef.current.find((x) => x.panels.some((p) => p.frame === id))?.id || cur;
    });
    setEnd(null);
    requestAnimationFrame(() => reveal(id));
  }, []);

  const move = useCallback(
    (to, extend = false, cutHint = null) => {
      if (!to) return;
      if (extend) {
        const a = getAnchor() ?? getFocused() ?? to;
        setAnchor(a);
        const [i, j] = [order.indexOf(a), order.indexOf(to)].sort((x, y) => x - y);
        setSelected(order.slice(i, j + 1).filter(hasPicture));
      } else setAnchor(to);
      focus(to, cutHint);
    },
    [order, focus],
  );
  const step = (d) => {
    const at = order.indexOf(getFocused());
    return order[Math.max(0, Math.min(order.length - 1, at < 0 ? 0 : at + d))];
  };

  /** The next frame to review after `from` in board order, wrapping; `skip` = frames just judged. */
  const nextToReview = useCallback(
    (from, skip = []) => {
      const at = boardOrder.indexOf(from);
      for (let i = 1; i <= boardOrder.length; i++) {
        const id = boardOrder[(at + i) % boardOrder.length];
        if (!skip.includes(id) && !pending.current.has(id) && getFrame(id)?.status === 'needs_approval') return id;
      }
      return null;
    },
    [boardOrder],
  );

  /** Go to a frame found on the live board; if its cut is not in the filtered list yet, take new frames in first. */
  const goLive = useCallback(
    (id) => {
      if (!order.includes(id) && filter !== 'all') openFilter(filter, { keepScroll: true });
      focus(id);
    },
    [order, filter, openFilter, focus],
  );

  /** Drawer click (and Go to cut on a scene): its first frame to review, else its first frame. A collapsed gated
   * scene has no frame: the Board scrolls to its line; Review says what it waits for. */
  const goSection = useCallback(
    (key) => {
      const sec = sections.find((x) => x.key === key);
      if (!sec) return;
      const gate = gates[key];
      const coll = collapsedKey ? collapsedKey.split(',') : [];
      if (coll.includes(key)) {
        if (view === 'review') return say(`${sec.name} waits for: ${waitsText(gate, sections)}`, 'amber');
        if (filter !== 'all' && filter !== 'needs') openFilter('all', { keepScroll: true });
        requestAnimationFrame(() => {
          const top = boardApi.current?.sceneTop(key);
          if (top != null) window.scrollTo({ top: Math.max(0, top - TOP - 8), behavior: 'smooth' });
        });
        return;
      }
      const to = sec.frames.find((id) => getFrame(id)?.status === 'needs_approval') || sec.frames[0];
      if (!to) return;
      if (!order.includes(to) && filter !== 'all') {
        openFilter('all', { keepScroll: true });
        requestAnimationFrame(() => focus(to));
      } else focus(to);
    },
    [sections, gates, collapsedKey, view, filter, openFilter, order, focus],
  );

  const toggleNav = useCallback(() => {
    setNav((x) => {
      store('studio.nav', x ? '0' : '1');
      return !x;
    });
    requestAnimationFrame(() => requestAnimationFrame(() => reveal(getFocused(), 'auto')));
  }, []);

  /** Nothing left to review: say what is left, in the message slot (Board) or the stage (Review). */
  const endState = useCallback((counts) => {
    const c = counts || getGlobal().counts || {};
    if (c.unsent) return { text: `Nothing left to review. ${plural(c.unsent, 'reject waits', 'rejects wait')}: S sends them` };
    if (c.rejected) return { text: `Nothing to review. ${plural(c.rejected, 'frame is', 'frames are')} being redrawn` };
    if (c.total && c.approved === c.total) return { text: `All ${c.total} approved`, action: getGlobal().locked ? null : 'Lock storyboard' };
    return { text: 'Nothing left to review' };
  }, []);

  /** Move to the next frame to review; false when none is left (the caller says so once the server answered). */
  const advance = useCallback(
    (from, skip) => {
      const next = nextToReview(from, skip);
      if (next) {
        goLive(next);
        return true;
      }
      return false;
    },
    [nextToReview, goLive],
  );
  /** After the last verdict of the list: what is left, from the server's counts (Review: on the stage). */
  const sayEnd = useCallback(
    (r) => {
      if (!r?.applied.length) return;
      const e = endState(r.counts);
      if (view === 'review') setEnd(e);
      else say(`${e.text}. ${r.applied.length === 1 ? r.applied[0] : plural(r.applied.length, 'frame', 'frames')} saved`, 'muted', true);
    },
    [endState, view],
  );

  // ---------- verdicts ----------

  const targets = () => {
    const sel = getSelected();
    if (sel.size) return [...sel];
    return getFocused() ? [getFocused()] : [];
  };

  /** Can a verdict key act now? Says why not, in the message slot. */
  const canJudge = (ids) => {
    if (getGlobal().live !== 'live') return say('Not saved: Studio is not running', 'red'), false;
    const f = getFocused();
    if (getGlobal().flipped && ids.includes(getGlobal().flipped)) return say('Showing the old one. V goes back', 'amber'), false;
    if (f && ids.includes(f) && (lockedUntil.current[f] || 0) > Date.now()) return say(`New version of ${f} landed. Look again`, 'amber'), false;
    return true;
  };

  const undoLast = useRef(null);
  const judge = useCallback(
    async (ids, verdict, reason, { record = true } = {}) => {
      const states = ids.map(getFrame).filter((s) => s?.v);
      if (!states.length) return null;
      const before = states.map((s) => ({ frame: s.id, v: s.v, status: s.status, reason: s.reason }));
      for (const s of states) pending.current.add(s.id);
      // The undo entry exists from the moment the verdict is sent, so a quick U undoes THIS verdict;
      // undo waits for this request before it sends its own.
      let settle;
      const entry = { before, done: new Promise((r) => (settle = r)) };
      if (record) undo.current.push(entry);
      try {
        const r = await api.verdict(current, { verdict, reason, items: states.map((s) => ({ frame: s.id, v: s.v })) });
        entry.before = before.filter((b) => r.applied.includes(b.frame));
        if (record && !entry.before.length) undo.current = undo.current.filter((x) => x !== entry);
        const sel = new Set(getSelected());
        for (const f of r.applied) sel.delete(f);
        setSelected(sel);
        if (verdict === 'rejected' && reason) setReasons((rs) => [reason, ...rs.filter((x) => x !== reason)].slice(0, 9));
        if (!record) return r;
        const what = r.applied.length === 1 ? r.applied[0] : plural(r.applied.length, 'frame', 'frames');
        const word = verdict === 'approved' ? 'Approved' : 'Rejected';
        if (r.stale.length && r.applied.length) {
          say(`${word} ${r.applied.length}. ${r.stale.length} ${r.stale.length === 1 ? 'was' : 'were'} redrawn since and stay selected`, 'amber', true);
          setSelected(new Set([...getSelected(), ...r.stale.map((x) => x.frame)]));
        } else if (r.stale.length) {
          say(`${r.stale[0].frame} was redrawn since you looked. Look again`, 'amber');
          focus(r.stale[0].frame);
        } else say(`${word} ${what}${r.round ? `, sent in round ${r.round.n}` : ''}`, 'normal', true);
        return r;
      } catch (e) {
        entry.before = [];
        undo.current = undo.current.filter((x) => x !== entry);
        say(e.message, 'red');
        return null;
      } finally {
        for (const s of states) pending.current.delete(s.id);
        settle();
      }
    },
    [current, focus],
  );

  /** A: approve the focus or the selection; focus moves on at once (a second A acts on the next frame). */
  const approve = (ids) => {
    ids = ids.filter((id) => hasPicture(id) && !pending.current.has(id));
    if (!ids.length || !canJudge(ids)) return;
    const more = advance(getFocused(), ids);
    judge(ids, 'approved').then((r) => more || sayEnd(r));
  };

  /** Shift+A: every frame of the focused cut that needs review; then the next cut that has one. */
  const approveCut = () => {
    const cut = cutOf.get(getFocused());
    if (!cut) return;
    if (cut.refs) return approve([getFocused()]); // one ref: approving all refs is C then A, on purpose
    const all = framesOfCut(cut);
    const ids = all.filter((id) => getFrame(id)?.status === 'needs_approval' && !pending.current.has(id));
    if (!ids.length) return say(`Nothing in ${cut.id} needs review`, 'muted');
    if (!canJudge(ids)) return;
    const more = advance(all.at(-1), all);
    judge(ids, 'approved').then((r) => more || sayEnd(r));
  };

  const reject = (reason) => {
    const ids = rejecting.frames;
    setRejecting(null);
    if (!canJudge(ids)) return;
    const more = advance(getFocused(), ids);
    judge(ids, 'rejected', reason).then((r) => more || sayEnd(r));
  };

  undoLast.current = async () => {
    const entry = undo.current.pop();
    if (!entry) return say('Nothing to undo', 'muted');
    await entry.done; // the verdict being undone reaches the server first
    const last = entry.before;
    if (!last.length) return say('Nothing to undo', 'muted');
    const groups = {};
    for (const b of last) {
      const key = b.status === 'approved' ? 'approved' : b.status === 'rejected' ? `rejected:${b.reason}` : 'cleared';
      (groups[key] ||= []).push(b.frame);
    }
    for (const [key, frames] of Object.entries(groups)) {
      const [verdict, ...rest] = key.split(':');
      await judge(frames, verdict, rest.join(':'), { record: false });
    }
    setAnchor(last[0].frame);
    focus(last[0].frame);
    say(`Undone: ${last.map((b) => b.frame).join(', ')}`);
  };

  const send = useCallback(async () => {
    try {
      const r = await api.send(current);
      if (r.round) say(`Sent ${plural(r.round.frames.length, 'reject', 'rejects')} to agents, round ${r.round.n}`);
      else say('No rejects waiting', 'muted');
    } catch (e) {
      say(e.message, 'red');
    }
  }, [current]);

  /** Hold drawing: agents and the job runner read hold.json before each picture. H holds (with a note) or releases. */
  const setHold = useCallback(
    async (on, note = '') => {
      setHolding(false);
      const before = getGlobal().hold;
      setGlobal({ hold: { ...(before || {}), hold: on, note } }); // at once, so an H right after acts on the new state
      try {
        const r = await api.hold(current, on, note);
        setGlobal({ hold: r.hold });
        say(on ? 'Drawing held. Running pictures finish, no new one starts. H releases' : 'Drawing released', on ? 'amber' : 'normal');
      } catch (e) {
        setGlobal({ hold: before });
        say(e.message, 'red');
      }
    },
    [current],
  );
  const toggleHold = () => {
    if (getGlobal().live !== 'live') return say('Not saved: Studio is not running', 'red');
    if (getGlobal().hold?.hold) setHold(false);
    else setHolding(true);
  };

  const lock = useCallback(() => api.lock(current).then(() => say('Storyboard locked', 'green'), (e) => say(e.message, 'red')), [current]);

  const startReject = () => {
    const t = targets().filter(hasPicture);
    if (!t.length || !canJudge(t)) return;
    setRejecting({ frames: t, anchor: getFocused(), selection: getSelected().size > 0 });
  };

  const flip = (id) => {
    const s = getFrame(id);
    if (!s?.v || s.v < 2) return say('There is no older version', 'muted');
    setGlobal({ flipped: getGlobal().flipped === id ? null : id });
  };

  const toggleSheet = () => setSheet((x) => (store('studio.sheet', x ? '0' : '1'), !x));
  const toggleMarks = () => {
    const on = !getGlobal().marks;
    store('studio.marks', on ? '1' : '0');
    setGlobal({ marks: on });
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
      setAnchor(id);
      focus(id);
    },
    check: (id, e) => {
      e.stopPropagation();
      if (e.shiftKey) rangeTo(id);
      else toggleSelected(id);
    },
    open: (id) => {
      setFocused(id);
      setView('review');
    },
    flip: (id) => flip(id),
  };
  const ctx = useMemo(
    () => ({
      boardId: current,
      aspect: board?.aspect || [16, 9],
      actions: {
        click: (...a) => actionsRef.current.click(...a),
        check: (...a) => actionsRef.current.check(...a),
        open: (...a) => actionsRef.current.open(...a),
        flip: (...a) => actionsRef.current.flip(...a),
      },
    }),
    [current, board?.aspect],
  );

  /** Board: the picture below or above, nearest by its centre in the next row (from the layout, so off-screen rows count). */
  const vertical = (dir) => {
    const r = boardApi.current?.boxOf(getFocused());
    if (!r) return null;
    const cx = r.left + r.width / 2;
    let best = null;
    let rowTop = null;
    for (const id of order) {
      const b = boardApi.current.boxOf(id);
      if (!b) continue;
      if (dir > 0 ? b.top <= r.top + r.height : b.top + b.height >= r.top) continue;
      const t = dir > 0 ? b.top : -(b.top + b.height);
      const d = Math.abs(b.left + b.width / 2 - cx);
      if (rowTop == null || t < rowTop - 2) {
        rowTop = t;
        best = { id, d };
      } else if (Math.abs(t - rowTop) <= 2 && d < best.d) best = { id, d };
    }
    return best?.id || null;
  };
  /** Review: the next or previous cut (its first frame to review, else its first frame). */
  const cutStep = (dir) => {
    const shown = cutsRef.current.find((c) => c.id === cutIdRef.current && c.panels.some((p) => p.frame === getFocused()));
    const cur = shown || cutOf.get(getFocused());
    if (cur?.refs) {
      // each ref is its own stop: Up and Down act like K and J
      const to = step(dir);
      return to && to !== getFocused() ? { frame: to, cut: cutOf.get(to)?.id } : null;
    }
    const at = rows.findIndex((c) => c.id === cur?.id);
    for (let i = at + dir; i >= 0 && i < rows.length; i += dir) {
      const fr = framesOfCut(rows[i]);
      if (!fr.length) continue;
      if (rows[i].refs) return { frame: dir < 0 ? fr[fr.length - 1] : fr[0], cut: rows[i].id };
      return { frame: fr.find((id) => getFrame(id)?.status === 'needs_approval') || fr[0], cut: rows[i].id };
    }
    return null;
  };

  // ---------- keys (docs/plans/studio-ux.md 8) ----------

  const keysRef = useRef();
  keysRef.current = (e) => {
    if (rejecting || holding || keysOpen || goto || story != null) return; // open boxes own their keys
    if (e.key === '\\' && !e.altKey && !e.shiftKey) {
      // the project drawer, before the early return on meta keys (Cmd+\\ too)
      const tg = e.target?.tagName;
      if (tg === 'INPUT' || tg === 'TEXTAREA' || document.querySelector('[role=menu], [role=dialog]')) return;
      e.preventDefault();
      return toggleNav();
    }
    if (!board) return;
    const tag = e.target?.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || document.querySelector('[role=menu], [role=dialog]')) return;
    // A button that kept focus after a click (Send, a menu trigger) never swallows Enter or Space.
    if (tag === 'BUTTON' || e.target?.getAttribute?.('role') === 'button') e.target.blur?.();
    const k = e.key;
    const meta = e.metaKey || e.ctrlKey;
    const lower = k.length === 1 ? k.toLowerCase() : k;
    const f = getFocused();
    // A held key never repeats a verdict, a send or a view change.
    if (e.repeat && ['a', 'r', 'u', 's', 'h', ' ', 'Enter', 'v', 'Escape'].includes(lower)) return e.preventDefault();

    if (meta && lower === 'z') undoLast.current();
    else if (meta && lower === 'a') setSelected(order.filter((id) => hasPicture(id) && (!snap || snap.has(id))));
    else if (meta && lower === 'k') setGoto(true);
    else if (meta || e.altKey) return;
    else if (lower === 'j' || k === 'ArrowRight') move(step(1), e.shiftKey);
    else if (lower === 'k' || k === 'ArrowLeft') move(step(-1), e.shiftKey);
    else if (k === 'ArrowDown' || k === 'ArrowUp') {
      if (view === 'review') {
        const to = cutStep(k === 'ArrowDown' ? 1 : -1);
        if (to) move(to.frame, false, to.cut);
      } else {
        const to = vertical(k === 'ArrowDown' ? 1 : -1);
        if (to) move(to, e.shiftKey);
      }
    } else if (lower === 'n') {
      const n = nextToReview(f);
      if (n) goLive(n);
      else if (view === 'review') setEnd(endState());
      else say('Nothing else to review', 'muted');
    } else if (k === 'Home') move(order[0], e.shiftKey);
    else if (k === 'End') move(order[order.length - 1], e.shiftKey);
    else if (k === 'A' && e.shiftKey) approveCut();
    else if (lower === 'a') approve(targets());
    else if (lower === 'r') startReject();
    else if (lower === 'u') undoLast.current();
    else if (lower === 'x') f && hasPicture(f) && toggleSelected(f);
    else if (lower === 'c') {
      const cut = cutOf.get(f);
      if (cut) setSelected(new Set([...getSelected(), ...framesOfCut(cut).filter(hasPicture)]));
    } else if (k === ' ') hasPicture(f) && setCloser((c) => !c);
    else if (lower === 'v') f && flip(f);
    else if (k === 'Enter') {
      if (f && view === 'board') setView('review');
    } else if (k === 'Escape') {
      // One step per press: look closer, then the selection, then Review.
      if (closer) setCloser(false);
      else if (getSelected().size) setSelected([]);
      else if (view === 'review') {
        setView('board');
        setEnd(null);
        requestAnimationFrame(() => requestAnimationFrame(() => reveal(f)));
      }
    } else if (['1', '2', '3', '4'].includes(k)) openFilter(FILTERS[Number(k) - 1].key);
    else if (k === '.') openFilter(filter, { keepScroll: true });
    else if (lower === 's') send();
    else if (lower === 'h') toggleHold();
    else if (lower === 't') toggleSheet();
    else if (lower === 'o') {
      toggleMarks();
      if (cutOf.get(f)?.refs) say('Camera marks are never drawn on characters and places', 'muted');
    }
    else if (lower === 'g') setGoto(true);
    else if (k === '-' || k === '_') setCols(Math.min(8, cols + 1));
    else if (k === '=' || k === '+') setCols(Math.max(1, cols - 1));
    else if (k === '?') setKeysOpen(true);
    else return;
    e.preventDefault();
  };
  useEffect(() => {
    // Capture phase: the page's keys run before a focused button or menu trigger acts on Enter or Space.
    const on = (e) => keysRef.current(e);
    window.addEventListener('keydown', on, true);
    return () => window.removeEventListener('keydown', on, true);
  }, []);

  // ---------- page ----------

  const focusId = useFocusId(); // Review, the text sheet and look closer follow focus
  const keptCut = cuts.find((c) => c.id === cutId && c.panels.some((p) => p.frame === focusId));
  const reviewCut = view === 'review' ? keptCut || cutOf.get(focusId) || rows[0] : null;
  const emptyList = board && filter !== 'all' && !rows.some((c) => !c.gate);
  const emptyText = emptyList ? (filter === 'needs' ? endState().text : FILTERS.find((x) => x.key === filter).empty) : null;

  return (
    <BoardCtx.Provider value={ctx}>
      {nav && (
        <Nav
          project={project}
          boards={boards}
          current={current}
          onBoard={(id) => id !== current && api.setCurrent(id).then(() => (open(id), refreshBoards()))}
          sections={sections}
          gates={gates}
          sectionOf={sectionOf}
          onGo={goSection}
        />
      )}
      <div className="min-h-screen pb-8" style={{ paddingLeft: navW }}>
        <TopBar
          nav={nav}
          onNav={toggleNav}
          projectName={project?.name}
          hasBoard={!!board}
          filter={filter}
          onFilter={(k) => openFilter(k)}
          snap={snap}
          onRefresh={() => openFilter(filter, { keepScroll: true })}
          onSend={send}
          onLock={lock}
          onHold={toggleHold}
          story={!!board?.story}
          onStory={() => api.story(current).then((r) => setStory(r.text || 'The story file could not be read.'))}
          onGoTo={() => setGoto(true)}
          sheet={sheet}
          onSheet={toggleSheet}
          onMarks={toggleMarks}
          autoSend={!!board?.settings?.autoSend}
          onAutoSend={(on) =>
            api.settings(current, { autoSend: on }).then(
              (r) => setBoard((b) => ({ ...b, settings: r.settings })),
              (e) => say(e.message, 'red'),
            )
          }
          light={light}
          onLight={() => {
            setLight(!light);
            setLightState(!light);
          }}
          onKeys={() => setKeysOpen(true)}
          cols={cols}
          colsPref={colsPref}
          onCols={setCols}
        />
        {board?.konteError && <p className="m-0 px-6 py-1.5 text-[13px] text-warning">konte.json could not be read ({board.konteError}). Showing the last good version.</p>}

        {loaded && !current && (
          <div className="mx-auto mt-32 max-w-md text-center" data-no-project>
            <h1 className="text-lg font-semibold">No project open</h1>
            <p className="mt-1 text-sm text-muted-foreground">The orchestrator opens one: node studio/cli.mjs open projects/&lt;project&gt;/board</p>
          </div>
        )}

        {board && view === 'board' && (emptyList ? <EmptyLine text={emptyText} /> : <Board rows={rows} cols={cols} aspect={board.aspect} filter={filter} snap={snap} apiRef={boardApi} gates={gates} shapeOf={shapeOf} shapesKey={shapesKey} waitLine={(k) => <WaitLine gate={gates[k]} sections={sections} onRef={(id) => goLive(id)} />} />)}
        {board && view === 'review' && <Review cut={reviewCut} rows={rows} sheet={sheet} navW={navW} shapeOf={shapeOf} end={end || (emptyList ? { text: emptyText } : null)} onEndAction={lock} />}
      </div>

      {board && sheet && <TextSheet cut={keptCut || cutOf.get(focusId) || reviewCut} />}
      {board && closer && <LookCloser id={focusId} />}
      {board && <StatusLine navW={navW} cutOf={cutOf} onApprove={() => approve(targets())} onReject={startReject} onClear={() => setSelected([])} onKeys={() => setKeysOpen(true)} />}
      {holding && <HoldBox onCancel={() => setHolding(false)} onHold={(note) => setHold(true, note)} />}
      {rejecting && <ReasonBox frames={rejecting.frames} anchorId={rejecting.anchor} selection={rejecting.selection} reasons={reasons} onCancel={() => setRejecting(null)} onReject={reject} />}
      <KeysDialog open={keysOpen} onClose={() => setKeysOpen(false)} />
      <GoToDialog
        open={goto}
        cuts={cuts}
        onClose={() => setGoto(false)}
        onGo={(id, frame) => {
          setGoto(false);
          const c = cuts.find((x) => x.id === id);
          if (frame) return goLive(frame);
          if (c && !c.refs && (collapsedKey || '').split(',').includes(c.sceneKey)) return goSection(c.sceneKey);
          const first = c && framesOfCut(c)[0];
          if (first) goLive(first);
        }}
      />
      <StoryDialog text={story} onClose={() => setStory(null)} />
    </BoardCtx.Provider>
  );
}

/** "[lock] Waits for: The girl, from behind (to review); The gate, night (not drawn yet)". Each name focuses its ref. */
function WaitLine({ gate, sections, onRef }) {
  useG((g) => g.tick); // the words in brackets follow the refs' states
  const refs = sections.find((x) => x.key === 'refs');
  const frames = allFrames();
  if (!gate) return null;
  return (
    <div className="flex h-5 min-w-0 items-center gap-1.5 overflow-hidden text-[13px] whitespace-nowrap text-muted-foreground" data-waits>
      <Lock className="size-3.5 shrink-0" />
      <span className="shrink-0">Waits for:</span>
      <span className="truncate">
        {gate.waits.map((id, i) => (
          <span key={id}>
            {i > 0 && '; '}
            <button className="text-foreground underline-offset-2 hover:underline" onClick={() => onRef(id)} data-wait-ref={id}>
              {refs?.names.get(id) || id}
            </button>{' '}
            ({words(frames.get(id)) || 'not drawn yet'})
          </span>
        ))}
      </span>
    </div>
  );
}

function EmptyLine({ text }) {
  return (
    <div className="grid place-items-center text-[15px] text-muted-foreground" style={{ height: `calc(100vh - ${TOP + STATUS}px)` }} data-empty>
      {text}
    </div>
  );
}
