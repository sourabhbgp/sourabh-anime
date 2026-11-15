// Which boards are added to Studio, which one is open, and per-board switches. Local state, not in git.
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

  /** Every projects/<p>/<b>/konte.json (and fixture boards) not added yet. */
  candidates() {
    const out = [];
    const added = new Set([...this.boards.values()].map((b) => b.rel));
    // Only real boards (projects/<p>/<b>/konte.json); test boards are added by their path (tests, the API).
    for (const [root, depth] of [[path.join(REPO, 'projects'), 2]]) {
      let projects = [];
      try {
        projects = fs.readdirSync(root, { withFileTypes: true }).filter((d) => d.isDirectory());
      } catch {
        continue;
      }
      for (const p of projects) {
        let subs = [];
        try {
          subs = fs.readdirSync(path.join(root, p.name), { withFileTypes: true }).filter((d) => d.isDirectory());
        } catch {
          continue;
        }
        for (const s of subs) {
          const dir = path.join(root, p.name, s.name);
          if (depth === 2 && fs.existsSync(path.join(dir, 'konte.json'))) {
            const rel = path.relative(REPO, dir);
            if (!added.has(rel)) out.push(rel);
          }
        }
      }
    }
    return out.sort();
  }

  list() {
    // A test board: a fixture in studio/fixtures/ or a copy outside the repo. The switcher hides them by default.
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
        test: b.rel.startsWith('studio/fixtures/') || path.isAbsolute(b.rel),
        lastActivity: Math.max(lastEvent, lastAgent) || null,
        drawingNow: b.agents.some((a) => now - (Date.parse(a.at) || 0) < 120000),
        versions: b.events.reduce((n, e) => n + (e.type === 'version' ? 1 : 0), 0),
      };
    });
  }
}
