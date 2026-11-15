// Which boards are added to Studio, which one is open (its project is the only one shown), and per-board
// switches. Local state, not in git.
import fs from 'node:fs';
import path from 'node:path';
import { REPO, STATE_DIR, boardIdOf } from './paths.js';
import { writeAtomic } from './media.js';
import { Board } from './board.js';

const FILE = path.join(STATE_DIR, 'boards.json');

function readState() {
  try {
    return JSON.parse(fs.readFileSync(FILE, 'utf8'));
  } catch {
    return { boards: [], current: null, settings: {} };
  }
}

/**
 * The project's name: one board gives its title; two or more give the title they share ("Thoda Waqt" for boards
 * "Thoda Waqt" and "Thoda Waqt: character options"), else the folder name.
 */
export function projectName(boards, folder) {
  if (boards.length === 1) return boards[0].title || folder;
  const titles = boards.map((b) => b.title || '');
  const base = titles.filter(Boolean).sort((a, b) => a.length - b.length)[0];
  return base && titles.every((t) => t === base || t.startsWith(`${base}: `)) ? base : folder;
}

export class Registry {
  constructor() {
    this.state = readState();
    this.state.settings ||= {};
    this.boards = new Map();
    this.listeners = new Set();
  }

  save() {
    writeAtomic(FILE, JSON.stringify(this.state, null, 1) + '\n');
  }

  start() {
    for (const rel of this.state.boards) this.open(rel);
    if (!this.boards.has(this.state.current)) this.state.current = this.boards.keys().next().value || null;
    return this;
  }

  open(rel) {
    const dir = path.resolve(REPO, rel);
    if (!fs.existsSync(path.join(dir, 'konte.json'))) return null;
    const id = boardIdOf(dir);
    if (this.boards.has(id)) return this.boards.get(id);
    const b = new Board({ id, dir }).start();
    b.rel = dir.startsWith(REPO + path.sep) ? path.relative(REPO, dir) : dir;
    this.boards.set(id, b);
    for (const fn of this.listeners) fn(b);
    return b;
  }

  onBoard(fn) {
    this.listeners.add(fn);
    for (const b of this.boards.values()) fn(b);
  }

  add(rel) {
    const b = this.open(rel);
    if (!b) throw new Error('No konte.json in that folder');
    if (!this.state.boards.includes(b.rel)) this.state.boards.push(b.rel);
    this.state.current = b.id;
    this.save();
    return b;
  }

  setCurrent(id) {
    if (!this.boards.has(id)) throw new Error('Unknown board');
    this.state.current = id;
    this.save();
  }

  settings(id) {
    return { autoSend: false, ...(this.state.settings[id] || {}) };
  }

  setSettings(id, patch) {
    this.state.settings[id] = { ...this.settings(id), ...patch };
    this.save();
    return this.settings(id);
  }

  /**
   * The project a board belongs to: its parent folder. projects/<project>/<board>/ gives <project>; any other
   * folder (a fixture, a test copy) gives the name of its parent folder. Studio shows one project at a time.
   */
  projectOf(b) {
    const parent = path.dirname(b.dir);
    return { key: parent, folder: path.basename(parent) };
  }

  /** The project of the open board and its boards only (GET /api/boards). */
  current() {
    const cur = this.boards.get(this.state.current);
    if (!cur) return { project: null, current: null, boards: [] };
    const p = this.projectOf(cur);
    const boards = this.list().filter((x) => this.projectOf(this.boards.get(x.id)).key === p.key);
    return { project: { key: p.key, name: projectName(boards, p.folder), folder: p.folder }, current: cur.id, boards };
  }

  list() {
    const now = Date.now();
    return [...this.boards.values()].map((b) => {
      const lastEvent = b.events.length ? Date.parse(b.events[b.events.length - 1].t) : 0;
      const lastAgent = Math.max(0, ...b.agents.map((a) => Date.parse(a.at) || 0));
      return {
        id: b.id,
        rel: b.rel,
        title: b.konte.title,
        counts: b.counts(),
        locked: b.locked(),
        held: b.hold.hold,
        lastActivity: Math.max(lastEvent, lastAgent) || null,
        drawingNow: b.agents.some((a) => now - (Date.parse(a.at) || 0) < 120000),
        versions: b.events.reduce((n, e) => n + (e.type === 'version' ? 1 : 0), 0),
      };
    });
  }
}
