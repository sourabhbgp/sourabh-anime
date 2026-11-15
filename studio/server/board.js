// One board: BOARD/konte.json (read only), BOARD/frames/ (agents write), BOARD/studio/ (Studio writes).
// Any new picture content for a frame becomes a new version: copied to studio/versions/, one line in
// events.jsonl, status.json rewritten, one message to the page.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { EventEmitter } from 'node:events';
import chokidar from 'chokidar';
import { gatesOf, loadKonte } from './konte.js';
import { decodeAndThumb, limiter, writeAtomic } from './media.js';
import { deriveFrame, countsOf } from './derive.js';
import { CACHE_DIR, FRAME_ID } from './paths.js';

const SETTLE_MS = 120; // a file must stop changing this long before it is read
const RETRY_MS = 150;
const MAX_TRIES = 40; // about 6 s of retries for a slow writer, then wait for the next file event
// Whole ingests (read + decode + copy), all boards together: one at a time, so a startup scan of 100
// frames never holds 100 file buffers at once.
const ingestSlot = limiter(1);
const pad = (v) => `v${String(v).padStart(3, '0')}`;
const now = () => new Date().toISOString();

export class Board extends EventEmitter {
  constructor({ id, dir }) {
    super();
    this.id = id;
    this.dir = dir;
    this.sdir = path.join(dir, 'studio');
    this.framesDir = path.join(dir, 'frames'); // the contract's folder; konte.json may name others too
    this.cacheDir = path.join(CACHE_DIR, id);
    this.eventsFile = path.join(this.sdir, 'events.jsonl');
    this.holdFile = path.join(this.sdir, 'hold.json');
    this.hold = { hold: false, note: '', at: null }; // hold.json: Studio's Hold button or `cli.mjs hold` write it
    this.seq = 0;
    this.events = []; // the whole history in memory (a few thousand lines at most)
    this.versions = new Map(); // frame -> [{v, sha, t, by, note, w, h}]
    this.verdicts = new Map(); // frame -> [{seq, v, verdict, reason, t}]
    this.rounds = [];
    this.lockSeq = 0;
    this.lastChangeSeq = 0;
    this.states = new Map();
    this.agents = [];
    this.timers = new Map();
    this.tries = new Map();
    this.busy = new Map();
    this.konteError = null;
    this.stats = { retries: 0, badDecode: 0, gaveUp: 0 }; // shown in /api/health
  }

  start() {
    fs.mkdirSync(path.join(this.sdir, 'agents'), { recursive: true });
    this.loadKonte();
    this.loadEvents();
    this.recomputeAll();
    this.readAgents();
    this.hold = this.readHold();
    this.writeStatus();
    // Work done while Studio was down: every frame on disk is compared by hash with its last version.
    for (const f of this.listFrameFiles()) this.schedule(f, 0);
    this.watched = new Set(this.watchDirs());
    this.watcher = chokidar.watch([...this.watched, path.join(this.dir, 'konte.json'), path.join(this.sdir, 'agents'), this.holdFile], {
      ignoreInitial: true,
      depth: 0,
      ignored: (p) => path.basename(p).startsWith('.'),
    });
    this.watcher.on('all', (ev, p) => this.onFs(ev, p));
    return this;
  }

  async stop() {
    await this.watcher?.close();
    for (const t of this.timers.values()) clearTimeout(t);
  }

  // ---------- loading ----------

  loadKonte() {
    try {
      const k = loadKonte(path.join(this.dir, 'konte.json'));
      const before = this.konte;
      this.konte = k;
      this.konteError = null;
      if (before && before.rev !== k.rev) {
        const was = new Set(before.cuts.map((c) => c.id));
        const isNow = new Set(k.cuts.map((c) => c.id));
        const added = k.cuts.filter((c) => !was.has(c.id)).map((c) => c.id);
        const removed = before.cuts.filter((c) => !isNow.has(c.id)).map((c) => c.id);
        this.updateWatch();
        this.recomputeAll(true);
        this.writeStatus();
        this.emit('konte', { rev: k.rev, added, removed });
      }
    } catch (e) {
      // A half-saved konte.json: keep the last good one, try again on the next change.
      this.konteError = e.message;
      if (!this.konte) this.konte = { title: '', aspect: [9, 16], cuts: [], slots: new Map(), files: new Map(), dirs: [], warnings: [], rev: 'none' };
    }
  }

  loadEvents() {
    if (!fs.existsSync(this.eventsFile)) return;
    let text = fs.readFileSync(this.eventsFile, 'utf8');
    // A torn last line (killed mid-write) is cut off so the next append starts clean.
    if (text && !text.endsWith('\n')) {
      const cut = text.lastIndexOf('\n') + 1;
      text = text.slice(0, cut);
      fs.truncateSync(this.eventsFile, Buffer.byteLength(text));
    }
    for (const line of text.split('\n')) {
      if (!line.trim()) continue;
      try {
        this.apply(JSON.parse(line));
      } catch {
        /* a bad line is skipped, never fatal */
      }
    }
  }

  apply(e) {
    this.events.push(e);
    this.seq = Math.max(this.seq, e.seq);
    if (e.type === 'version') {
      if (!this.versions.has(e.frame)) this.versions.set(e.frame, []);
      this.versions.get(e.frame).push({ v: e.v, sha: e.sha, t: e.t, by: e.by, note: e.note, w: e.w, h: e.h });
      this.lastChangeSeq = e.seq;
    } else if (e.type === 'verdict') {
      if (!this.verdicts.has(e.frame)) this.verdicts.set(e.frame, []);
      this.verdicts.get(e.frame).push({ seq: e.seq, v: e.v, verdict: e.verdict, reason: e.reason, t: e.t });
      if (e.verdict !== 'approved') this.lastChangeSeq = e.seq;
    } else if (e.type === 'round') {
      this.rounds.push({ seq: e.seq, n: e.n, frames: e.frames, t: e.t });
    } else if (e.type === 'lock') {
      this.lockSeq = e.seq;
    }
  }

  /** Append events in ONE write, then fold them in. */
  append(list) {
    const lines = list.map((e) => ({ seq: ++this.seq, t: now(), ...e }));
    fs.mkdirSync(this.sdir, { recursive: true });
    fs.appendFileSync(this.eventsFile, lines.map((e) => JSON.stringify(e)).join('\n') + '\n');
    for (const e of lines) this.apply(e);
    return lines;
  }

  // ---------- derived state ----------

  frameIds() {
    return new Set([...this.konte.slots.keys(), ...this.versions.keys()]);
  }

  recompute(id) {
    const slots = this.konte.slots.get(id);
    const s = deriveFrame(id, {
      versions: this.versions.get(id),
      verdicts: this.verdicts.get(id),
      rounds: this.rounds,
      slotted: !!slots,
      cuts: slots ? [...new Set(slots.map((x) => x.cut))] : [],
    });
    this.states.set(id, s);
    return s;
  }

  recomputeAll(notify = false) {
    const ids = this.frameIds();
    for (const id of [...this.states.keys()]) if (!ids.has(id)) this.states.delete(id);
    for (const id of ids) this.recompute(id);
    if (notify) this.emit('frames', [...ids]);
  }

  counts() {
    return countsOf(this.states.values());
  }

  /** The scene gates: {S1: {open, waits, by}}; {} when the board has no refs. */
  gates() {
    return gatesOf(this.konte, (id) => this.states.get(id)?.status);
  }

  /** frame id -> the key of its section: "refs" or the scene key (a picture shared by a ref and a scene is the ref). */
  sceneOfFrames() {
    const m = new Map();
    for (const c of this.konte.cuts) for (const p of c.panels) if (p.frame && !m.has(p.frame)) m.set(p.frame, c.sceneKey);
    return m;
  }

  locked() {
    return this.lockSeq > 0 && this.lockSeq > this.lastChangeSeq;
  }

  canLock() {
    const c = this.counts();
    return c.total > 0 && c.todo === 0 && c.needs_approval === 0 && c.rejected === 0;
  }

  /** The last 9 different reject reasons on this board, newest first (keys 1 to 9 in the reason box). */
  reasons() {
    const out = [];
    for (let i = this.events.length - 1; i >= 0 && out.length < 9; i--) {
      const e = this.events[i];
      if (e.type === 'verdict' && e.verdict === 'rejected' && e.reason && !out.includes(e.reason)) out.push(e.reason);
    }
    return out;
  }

  snapshot() {
    return {
      reasons: this.reasons(),
      id: this.id,
      title: this.konte.title,
      aspect: this.konte.aspect,
      note: this.konte.note,
      konteRev: this.konte.rev,
      konteError: this.konteError,
      warnings: this.konte.warnings,
      story: !!this.konte.story,
      cuts: this.konte.cuts,
      frames: Object.fromEntries(this.states),
      gates: this.gates(),
      counts: this.counts(),
      locked: this.locked(),
      canLock: this.canLock(),
      seq: this.seq,
      agents: this.agents,
      hold: this.hold,
    };
  }

  /** Frames touched by events after `since` (for a page that reconnects). */
  changedSince(since) {
    const ids = new Set();
    let rounds = false;
    for (let i = this.events.length - 1; i >= 0 && this.events[i].seq > since; i--) {
      const e = this.events[i];
      if (e.frame) ids.add(e.frame);
      if (e.type === 'round') for (const f of e.frames) ids.add(f);
      if (e.type === 'lock' || e.type === 'round') rounds = true;
    }
    return { ids: [...ids], rounds };
  }

  // ---------- files Studio writes ----------

  writeStatus() {
    clearTimeout(this.statusTimer);
    this.statusTimer = setTimeout(() => {
      const frames = {};
      const sceneOf = this.sceneOfFrames();
      for (const [id, s] of this.states) if (s.slotted) frames[id] = { status: s.status, version: s.v, scene: sceneOf.get(id) || null };
      // Characters and places, and the gates they make (studio-cast-places-ux.md 5): read by cli.mjs and codex_image.py.
      const refs = {};
      for (const p of this.konte.cuts.find((c) => c.refs)?.panels || []) {
        if (p.frame && !refs[p.frame]) refs[p.frame] = { name: p.name, kind: p.kind, scenes: p.scenes, status: this.states.get(p.frame)?.status || 'todo' };
      }
      const body = { updated: now(), frames, counts: this.counts(), locked: this.locked(), refs, gates: this.gates() };
      writeAtomic(path.join(this.sdir, 'status.json'), JSON.stringify(body, null, 1) + '\n');
      this.writeRejects();
    }, 150);
  }

  writeRejects() {
    const rejects = [];
    for (const [id, s] of this.states) {
      if (s.status !== 'rejected' || !s.sent) continue;
      rejects.push({
        frame: id,
        file: this.konte.files.get(id) || `frames/${id}.png`,
        version: s.v,
        round: s.sent.round,
        sent_at: s.sent.at,
        reason: s.reason,
        cuts: s.cuts,
        old: `studio/versions/${id}/${pad(s.v)}.png`,
      });
    }
    const file = path.join(this.sdir, 'rejects.json');
    const body = JSON.stringify({ updated: now(), rejects }, null, 1) + '\n';
    if (!rejects.length && !fs.existsSync(file)) return;
    writeAtomic(file, body);
  }

  // ---------- watching and ingest ----------

  /** The folders that hold pictures: frames/ plus every folder a panel's img names. */
  watchDirs() {
    const dirs = new Set(this.konte.dirs.map((d) => path.join(this.dir, d)));
    if (fs.existsSync(this.framesDir)) dirs.add(this.framesDir);
    for (const d of dirs) fs.mkdirSync(d, { recursive: true }); // named by konte.json: drawers write there
    return [...dirs];
  }

  updateWatch() {
    if (!this.watcher) return;
    const want = new Set(this.watchDirs());
    for (const d of want) if (!this.watched.has(d)) this.watcher.add(d);
    for (const d of this.watched) if (!want.has(d)) this.watcher.unwatch(d);
    this.watched = want;
    for (const f of this.listFrameFiles()) this.schedule(f, 0);
  }

  /** Where a frame's picture is: its slot path, or (unplaced) the first watched folder that has it. */
  fileOf(id) {
    const rel = this.konte.files.get(id);
    if (rel) return path.join(this.dir, rel);
    for (const d of this.watchDirs()) {
      const f = path.join(d, `${id}.png`);
      if (fs.existsSync(f)) return f;
    }
    return path.join(this.framesDir, `${id}.png`);
  }

  listFrameFiles() {
    const ids = new Set();
    for (const d of this.watchDirs()) {
      try {
        for (const f of fs.readdirSync(d)) if (f.endsWith('.png') && !f.startsWith('.') && FRAME_ID.test(f.slice(0, -4))) ids.add(f.slice(0, -4));
      } catch {
        /* folder not made yet */
      }
    }
    return [...ids];
  }

  onFs(ev, p) {
    const base = path.basename(p);
    const dir = path.dirname(p);
    if (p === path.join(this.dir, 'konte.json')) {
      clearTimeout(this.konteTimer);
      this.konteTimer = setTimeout(() => this.loadKonte(), 200);
      return;
    }
    if (p === this.holdFile) {
      clearTimeout(this.holdTimer);
      this.holdTimer = setTimeout(() => this.onHoldFile(), 50);
      return;
    }
    if (dir === path.join(this.sdir, 'agents')) {
      clearTimeout(this.agentTimer);
      this.agentTimer = setTimeout(() => this.readAgents(), 100);
      return;
    }
    if (!this.watched.has(dir) || !base.endsWith('.png') || base.startsWith('.')) return;
    const id = base.slice(0, -4);
    if (!FRAME_ID.test(id)) return;
    if (path.join(this.dir, this.konte.files.get(id) || '') !== p && this.konte.files.has(id)) return; // same name, other folder
    if (ev === 'unlink') return; // a removed file never removes history or flashes "to draw"
    this.tries.set(id, 0);
    this.schedule(id, SETTLE_MS);
  }

  schedule(id, ms) {
    clearTimeout(this.timers.get(id));
    this.timers.set(
      id,
      setTimeout(() => {
        this.timers.delete(id);
        this.ingest(id);
      }, ms),
    );
  }

  retry(id, why) {
    this.stats.retries++;
    if (!/changing|changed/.test(why)) this.stats.badDecode++;
    const n = (this.tries.get(id) || 0) + 1;
    this.tries.set(id, n);
    if (n > MAX_TRIES) {
      this.stats.gaveUp++;
      console.warn(`[studio] ${this.id} ${id}: not readable after ${n} tries (${why}); waiting for the next change`);
      return;
    }
    this.schedule(id, RETRY_MS);
  }

  async ingest(id) {
    // One ingest per frame at a time; a file event during it asks for one more pass after.
    if (this.busy.get(id)) {
      this.busy.set(id, 'again');
      return;
    }
    this.busy.set(id, true);
    try {
      await ingestSlot(() => this.ingestOnce(id));
    } finally {
      const again = this.busy.get(id) === 'again';
      this.busy.delete(id);
      if (again) this.schedule(id, SETTLE_MS);
    }
  }

  async ingestOnce(id) {
    const file = this.fileOf(id);
    let st1, buf, st2;
    try {
      st1 = fs.statSync(file);
      buf = fs.readFileSync(file);
      st2 = fs.statSync(file);
    } catch {
      return; // gone (mid-rename); the rename's own event brings it back
    }
    // Read the file ONCE: hash, decode and version copy all come from this one buffer.
    if (st1.size !== st2.size || st1.mtimeMs !== st2.mtimeMs || buf.length !== st2.size) return this.retry(id, 'still changing');
    const sha = crypto.createHash('sha256').update(buf).digest('hex');
    const list = this.versions.get(id) || [];
    if (list.length && list[list.length - 1].sha === sha) return; // same picture, not a new version
    let thumb, w, h;
    try {
      ({ thumb, w, h } = await decodeAndThumb(buf));
    } catch (e) {
      return this.retry(id, e.message);
    }
    // The file may have changed while we decoded: if so, this buffer is already old; read again.
    try {
      const st3 = fs.statSync(file);
      if (st3.size !== st2.size || st3.mtimeMs !== st2.mtimeMs) return this.retry(id, 'changed during decode');
    } catch {
      return;
    }
    const v = list.length ? list[list.length - 1].v + 1 : 1;
    writeAtomic(path.join(this.sdir, 'versions', id, `${pad(v)}.png`), buf);
    writeAtomic(path.join(this.cacheDir, id, `${pad(v)}.webp`), thumb);
    const meta = this.readSidecar(file);
    this.append([{ type: 'version', frame: id, v, sha, by: meta.by || '', note: meta.note || '', source: meta.source || undefined, w, h, size: buf.length }]);
    this.tries.delete(id);
    this.recompute(id);
    this.writeStatus();
    this.emit('frames', [id]);
  }

  readSidecar(png) {
    const f = png.slice(0, -4) + '.json';
    try {
      const m = JSON.parse(fs.readFileSync(f, 'utf8'));
      fs.unlinkSync(f); // so a later redraw never carries an old note
      return m && typeof m === 'object' ? m : {};
    } catch {
      return {};
    }
  }

  readAgents() {
    const dir = path.join(this.sdir, 'agents');
    const out = [];
    try {
      for (const f of fs.readdirSync(dir)) {
        if (!f.endsWith('.json') || f.startsWith('.')) continue;
        try {
          const a = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
          out.push({ agent: String(a.agent || f.slice(0, -5)), doing: String(a.doing || ''), at: a.at || null });
        } catch {
          /* half-written status file: next change fixes it */
        }
      }
    } catch {
      /* no agents yet */
    }
    out.sort((a, b) => String(b.at).localeCompare(String(a.at)));
    this.agents = out;
    this.emit('agents', out);
  }

  // ---------- verdicts, rounds, lock ----------

  /** items: [{frame, v}]. A verdict names the version that was seen; a newer version refuses it. */
  verdict({ items, verdict, reason = '', autoSend = false }) {
    if (!['approved', 'rejected', 'cleared'].includes(verdict)) throw new Error('verdict must be approved, rejected or cleared');
    reason = String(reason || '').trim();
    if (verdict === 'rejected' && !reason) throw new Error('A reject needs a reason');
    const applied = [];
    const stale = [];
    const lines = [];
    const seen = new Set();
    for (const it of items || []) {
      const s = this.states.get(it.frame);
      if (!s || seen.has(it.frame)) continue;
      seen.add(it.frame);
      if (!s.v || Number(it.v) !== s.v) {
        stale.push({ frame: it.frame, v: Number(it.v), current: s.v });
        continue;
      }
      lines.push({ type: 'verdict', frame: it.frame, v: s.v, verdict, reason: verdict === 'rejected' ? reason : undefined, by: 'sourabh' });
      applied.push(it.frame);
    }
    if (lines.length) this.append(lines);
    for (const id of applied) this.recompute(id);
    let round = null;
    if (autoSend && verdict === 'rejected' && applied.length) round = this.sendRound(applied, false);
    if (lines.length) {
      this.writeStatus();
      this.emit('frames', applied);
    }
    return { applied, stale, round };
  }

  /** Rejects saved but not sent go to the fixer as one round (rejects.json). */
  sendRound(only = null, emit = true) {
    const frames = [];
    for (const [id, s] of this.states) if (s.slotted && s.status === 'rejected' && !s.sent && (!only || only.includes(id))) frames.push(id);
    if (!frames.length) return null;
    const n = (this.rounds.at(-1)?.n || 0) + 1;
    this.append([{ type: 'round', n, frames }]);
    for (const id of frames) this.recompute(id);
    this.writeStatus();
    if (emit) this.emit('frames', frames);
    return { n, frames };
  }

  // ---------- hold ----------

  readHold() {
    try {
      const h = JSON.parse(fs.readFileSync(this.holdFile, 'utf8'));
      return { hold: h.hold === true, note: String(h.note || ''), at: h.at || null };
    } catch {
      return { hold: false, note: '', at: null }; // no file (never held) or unreadable: not held
    }
  }

  /** The page's Hold button: write hold.json (what drawers read), one line in the history, tell the pages. */
  setHold(hold, note = '', by = 'sourabh') {
    const h = { hold: !!hold, note: hold ? String(note || '').trim() : '', at: now() };
    writeAtomic(this.holdFile, JSON.stringify({ ...h, by }) + '\n');
    this.noteHold(h, by);
    return this.hold;
  }

  /** hold.json changed on disk (`cli.mjs hold`, or our own write coming back): record it once. */
  onHoldFile() {
    const h = this.readHold();
    let by = 'cli';
    try {
      by = JSON.parse(fs.readFileSync(this.holdFile, 'utf8')).by || 'cli';
    } catch {
      /* gone */
    }
    this.noteHold(h, by);
  }

  noteHold(h, by) {
    if (h.hold === this.hold.hold && h.note === this.hold.note) {
      this.hold = h;
      return;
    }
    this.hold = h;
    this.append([{ type: 'hold', hold: h.hold, note: h.note || undefined, by }]);
    this.emit('hold', h);
  }

  lock() {
    if (!this.canLock()) throw new Error('Not every frame is drawn and approved');
    this.append([{ type: 'lock', by: 'sourabh' }]);
    this.writeStatus();
    this.emit('frames', []);
  }

  /** The story file konte.json points at (text only, inside the repo). */
  storyText() {
    if (!this.konte.story) return null;
    const f = path.resolve(this.dir, this.konte.story);
    if (!/\.(md|txt)$/.test(f) || !f.startsWith(path.resolve(this.dir, '..', '..'))) return null;
    try {
      return fs.readFileSync(f, 'utf8');
    } catch {
      return null;
    }
  }

  /** Paths for /media: thumbnail (webp) or the full version (png). Makes a missing thumbnail again. */
  async mediaPath(id, file) {
    const m = String(file).match(/^v(\d{3,})\.(webp|png)$/);
    if (!m || !FRAME_ID.test(id)) return null;
    const png = path.join(this.sdir, 'versions', id, `v${m[1]}.png`);
    if (m[2] === 'png') return fs.existsSync(png) ? png : null;
    const webp = path.join(this.cacheDir, id, `v${m[1]}.webp`);
    if (fs.existsSync(webp)) return webp;
    if (!fs.existsSync(png)) return null;
    const { thumb } = await decodeAndThumb(fs.readFileSync(png));
    writeAtomic(webp, thumb);
    return webp;
  }
}
