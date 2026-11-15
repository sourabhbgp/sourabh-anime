// The open board's frames live outside React. Each picture card listens to its own frame id only,
// so one event re-renders one card. Selection and focus work the same way.
import { useSyncExternalStore } from 'react';

export const DEBUG = new URLSearchParams(location.search).has('debug');
if (DEBUG) window.__studio = { renders: {}, shown: [], swaps: 0, frame: (id) => frames.get(id) };

const frames = new Map();
const frameSubs = new Map();
const selSubs = new Map();
const focusSubs = new Map();
const globalSubs = new Set();
const focusAll = new Set();
let selected = new Set();
let focused = null;
let anchor = null;
let global = { gates: {}, gatesKey: '{}', counts: {}, locked: false, canLock: false, seq: 0, live: 'connecting', agents: [], hold: { hold: false, note: '' }, tick: 0, msg: null, flipped: null, marks: false };
const versionListeners = new Set();

function sub(map, id, fn) {
  if (!map.has(id)) map.set(id, new Set());
  map.get(id).add(fn);
  return () => map.get(id)?.delete(fn);
}
function ping(map, id) {
  for (const fn of map.get(id) || []) fn();
}

// ---------- frames ----------

/** Patch frames in. A frame whose content did not change keeps its object and re-renders nothing. */
export function patchFrames(obj, replaceAll = false) {
  const changed = [];
  if (replaceAll) {
    for (const id of [...frames.keys()]) if (!(id in obj)) {
      frames.delete(id);
      changed.push(id);
    }
  }
  for (const [id, s] of Object.entries(obj)) {
    const old = frames.get(id);
    if (old && JSON.stringify(old) === JSON.stringify(s)) continue;
    frames.set(id, s);
    changed.push(id);
    if (old?.v && s.v > old.v) for (const fn of versionListeners) fn(id, s.v); // a redraw, not a first picture
  }
  for (const id of changed) ping(frameSubs, id);
  if (changed.length) setGlobal({ tick: global.tick + 1 });
  return changed;
}

export const getFrame = (id) => frames.get(id);
export const allFrames = () => frames;

export function useFrame(id) {
  return useSyncExternalStore(
    (cb) => sub(frameSubs, id, cb),
    () => frames.get(id),
  );
}

/** A cut's review state as one short string ("approved:2,needs_approval:1,todo:1"); re-renders only on its frames. */
export function useCutState(ids) {
  return useSyncExternalStore(
    (cb) => {
      const offs = ids.map((id) => sub(frameSubs, id, cb));
      return () => offs.forEach((f) => f());
    },
    () => {
      const c = {};
      for (const id of ids) {
        const st = frames.get(id)?.status || 'todo';
        c[st] = (c[st] || 0) + 1;
      }
      return Object.entries(c)
        .map(([k, v]) => `${k}:${v}`)
        .join(',');
    },
  );
}
export function parseCutState(s) {
  return Object.fromEntries((s ? s.split(',') : []).map((x) => x.split(':')).map(([k, v]) => [k, Number(v)]));
}

/** Called when a frame gets a newer version (a redraw landed). */
export function onNewVersion(fn) {
  versionListeners.add(fn);
  return () => versionListeners.delete(fn);
}

// ---------- the message slot (status line, right) ----------

/** One message at a time; each new one replaces the last. tone: normal, muted, amber, red, green. */
export function say(text, tone = 'normal', undo = false) {
  setGlobal({ msg: { text, tone, undo, at: Date.now() } });
}

// ---------- page-wide numbers ----------

export function setGlobal(patch) {
  global = { ...global, ...patch };
  for (const fn of globalSubs) fn();
}
export const getGlobal = () => global;

/** The scene gates from the server ({S1: {open, waits, by}}). Set only when they changed (rows depend on them). */
export function setGates(gates) {
  const key = JSON.stringify(gates || {});
  if (key !== global.gatesKey) setGlobal({ gates: gates || {}, gatesKey: key });
}
export function useGlobal() {
  return useSyncExternalStore(
    (cb) => {
      globalSubs.add(cb);
      return () => globalSubs.delete(cb);
    },
    () => global,
  );
}

/** One value picked out of the page-wide state: re-renders only when that value changes (keep it primitive). */
export function useG(pick) {
  return useSyncExternalStore(
    (cb) => {
      globalSubs.add(cb);
      return () => globalSubs.delete(cb);
    },
    () => pick(global),
  );
}

// ---------- selection and focus ----------

export const getSelected = () => selected;
export function setSelected(next) {
  const before = selected;
  selected = new Set(next);
  if (DEBUG) window.__studio.selected = [...selected];
  for (const id of before) if (!selected.has(id)) ping(selSubs, id);
  for (const id of selected) if (!before.has(id)) ping(selSubs, id);
  setGlobal({ selCount: selected.size });
}
export function toggleSelected(id) {
  const next = new Set(selected);
  if (next.has(id)) next.delete(id);
  else next.add(id);
  anchor = id;
  setSelected(next);
}
export function useSelected(id) {
  return useSyncExternalStore(
    (cb) => sub(selSubs, id, cb),
    () => selected.has(id),
  );
}

export const getFocused = () => focused;
export const getAnchor = () => anchor;
export const setAnchor = (id) => (anchor = id);
export function setFocused(id) {
  if (id === focused) return;
  const before = focused;
  focused = id;
  if (DEBUG) window.__studio.focused = id;
  ping(focusSubs, before);
  ping(focusSubs, id);
  for (const fn of focusAll) fn();
}
/** The focused frame id (for the few places that follow focus: status line, Review, text sheet). */
export function useFocusId() {
  return useSyncExternalStore(
    (cb) => {
      focusAll.add(cb);
      return () => focusAll.delete(cb);
    },
    () => focused,
  );
}

export function useFocused(id) {
  return useSyncExternalStore(
    (cb) => sub(focusSubs, id, cb),
    () => focused === id,
  );
}

export function resetBoardState() {
  setSelected([]);
  setFocused(null);
  anchor = null;
  patchFrames({}, true);
}
