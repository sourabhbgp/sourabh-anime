// Test harness: a COPY of a fixture board in a temp folder, and a Studio server on a test port with its
// own state and cache. Never touches projects/, the fixtures themselves, or a server on 4747/4748.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync, spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { sleep } from './lib.mjs';

export const STUDIO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const PORT = Number(process.env.STUDIO_TEST_PORT || 4757);
export const BASE = `http://127.0.0.1:${PORT}`;
const TMP = process.env.STUDIO_TMP || os.tmpdir();

if ([4747, 4748].includes(PORT)) throw new Error('tests never use 4747 or 4748');

/** Copy fixtures/<name>/board (konte.json, and frames/ when withFrames) into a fresh temp folder. */
export function copyBoard(name, { withFrames = false, tag = name } = {}) {
  const root = path.join(TMP, `studio-test-${tag}`);
  fs.rmSync(root, { recursive: true, force: true });
  const dir = path.join(root, 'board');
  fs.mkdirSync(path.join(dir, 'frames'), { recursive: true });
  const src = path.join(STUDIO, 'fixtures', name, 'board');
  fs.copyFileSync(path.join(src, 'konte.json'), path.join(dir, 'konte.json'));
  if (withFrames) {
    // every picture folder of the fixture (frames/, ekonte/, frames-ek/), and a story folder beside the board
    for (const d of fs.readdirSync(src, { withFileTypes: true })) {
      if (!d.isDirectory() || d.name === 'studio') continue;
      fs.mkdirSync(path.join(dir, d.name), { recursive: true });
      for (const f of fs.readdirSync(path.join(src, d.name))) if (f.endsWith('.png')) fs.copyFileSync(path.join(src, d.name, f), path.join(dir, d.name, f));
    }
    if (fs.existsSync(path.join(src, '..', 'story'))) fs.cpSync(path.join(src, '..', 'story'), path.join(root, 'story'), { recursive: true });
  }
  return { root, dir, pool: path.join(STUDIO, 'fixtures', name, 'pool') };
}

export async function api(method, url, body) {
  const r = await fetch(BASE + url, { method, headers: body ? { 'Content-Type': 'application/json' } : {}, body: body ? JSON.stringify(body) : undefined });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) {
    const e = new Error(data.error || r.status);
    e.status = r.status;
    e.data = data;
    throw e;
  }
  return data;
}

/** Start (or restart) the test server. state/cache live next to the board copy. */
export async function startServer(root, { quiet = true } = {}) {
  const env = { ...process.env, STUDIO_PORT: String(PORT), STUDIO_STATE: path.join(root, 'state'), STUDIO_CACHE: path.join(root, '.cache') }; // a dot folder, like studio/.cache
  const child = spawn(process.execPath, [path.join(STUDIO, 'server/index.js')], { env, stdio: ['ignore', 'pipe', 'pipe'] });
  const log = [];
  child.stdout.on('data', (d) => (log.push(String(d)), quiet || process.stdout.write(d)));
  child.stderr.on('data', (d) => (log.push(String(d)), quiet || process.stderr.write(d)));
  const t0 = Date.now();
  for (;;) {
    try {
      await api('GET', '/api/health');
      break;
    } catch {
      if (Date.now() - t0 > 10000) throw new Error(`server did not start: ${log.join('')}`);
      await sleep(30);
    }
  }
  return {
    child,
    log,
    startMs: Date.now() - t0,
    kill: () => new Promise((r) => (child.once('exit', r), child.kill('SIGKILL'))),
    stop: () => new Promise((r) => (child.once('exit', r), child.kill('SIGTERM'))),
    rss: () => rssOf(child.pid),
  };
}

/** Make sure the dist build exists (the browser tests load the built page). */
export function needBuild() {
  if (!fs.existsSync(path.join(STUDIO, 'dist/index.html'))) throw new Error('run `npm --prefix studio run build` first');
}

/** A tiny SSE reader in Node: calls onEvent(name, data, id) for each message. */
export function listen(boardId, since, onEvent) {
  const ctrl = new AbortController();
  (async () => {
    const r = await fetch(`${BASE}/api/boards/${boardId}/stream?since=${since}`, { signal: ctrl.signal });
    const dec = new TextDecoder();
    let buf = '';
    for await (const chunk of r.body) {
      buf += dec.decode(chunk, { stream: true });
      let i;
      while ((i = buf.indexOf('\n\n')) >= 0) {
        const msg = buf.slice(0, i);
        buf = buf.slice(i + 2);
        let ev = 'message',
          data = '',
          id = null;
        for (const line of msg.split('\n')) {
          if (line.startsWith('event: ')) ev = line.slice(7);
          else if (line.startsWith('data: ')) data += line.slice(6);
          else if (line.startsWith('id: ')) id = line.slice(4);
        }
        if (data) onEvent(ev, JSON.parse(data), id, Date.now());
      }
    }
  })().catch(() => {});
  return () => ctrl.abort();
}

export function readEvents(dir) {
  const f = path.join(dir, 'studio', 'events.jsonl');
  if (!fs.existsSync(f)) return [];
  return fs.readFileSync(f, 'utf8').split('\n').filter(Boolean).map((l) => JSON.parse(l));
}

export function rssOf(pid) {
  return Number(execFileSync('ps', ['-o', 'rss=', '-p', String(pid)]).toString().trim()) * 1024;
}

export const results = [];
export function check(name, ok, detail = '') {
  results.push({ name, ok: !!ok, detail });
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? `  (${detail})` : ''}`);
  return ok;
}

/** Slot boxes and cut blocks in page coordinates, keyed by id (rendered ones only: the board is virtualized). */
export const boxes = (page) =>
  page.evaluate(() => {
    const m = {};
    for (const el of document.querySelectorAll('[data-box], [data-cut-row]')) {
      const r = el.getBoundingClientRect();
      const k = el.dataset.box ? `${el.dataset.box}@${el.closest('[data-cut-row]')?.dataset.cutRow || ''}` : `row:${el.dataset.cutRow}`;
      m[k] = [r.left, r.top + window.scrollY, r.width, r.height];
    }
    return m;
  });
/** The largest move of any box present in both snapshots, and how many were compared. */
export function moved(a, b) {
  const keys = Object.keys(a).filter((k) => k in b);
  return { px: Math.max(0, ...keys.map((k) => Math.max(...a[k].map((v, i) => Math.abs(v - b[k][i]))))), n: keys.length };
}
/** Frame ids in board order (from the server, not the DOM). */
export async function boardOrder(B, status = null) {
  const s = await api('GET', B);
  const out = [];
  for (const c of s.cuts) for (const p of c.panels) if (p.frame && !out.includes(p.frame) && (!status || s.frames[p.frame]?.status === status)) out.push(p.frame);
  return out;
}
