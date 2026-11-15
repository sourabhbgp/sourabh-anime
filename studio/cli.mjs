#!/usr/bin/env node
// Studio from the terminal, for the orchestrator and the agents (studio/CONTRACT.md). Plain file reads and
// writes under BOARD/studio/: no Studio server is needed, and nothing here needs studio/node_modules.
//
//   node studio/cli.mjs wait BOARD [--timeout S] [--since ROUND]
//       Blocks until a round of rejects is sent, Hold changes, a gated scene opens, every slot is approved, or the
//       timeout. Prints ONE line of JSON and exits 0:
//         {"event":"round","round":3,"frames":["S1-03b","S1-07"],"rejects":"BOARD/studio/rejects.json"}
//         {"event":"hold","hold":true,"note":"..."}      {"event":"refs_approved","scenes":["S1"]}
//         {"event":"all_approved"}      {"event":"timeout"}
//       What it already reported is kept in BOARD/studio/.wait-state (last round, hold, open scenes, all approved),
//       so a wait started AFTER an event still sees it, and the next wait never repeats it. --since ROUND overrides
//       the round. Order: hold, round, refs_approved, all_approved.
//   node studio/cli.mjs rejects BOARD          the fixer's work list, readable (frame, version, reason, old file)
//   node studio/cli.mjs status BOARD           one line of counts (and the refs and gated scenes)
//   node studio/cli.mjs open BOARD [--port 4747]   show this board's project in the running Studio
//   node studio/cli.mjs hold BOARD "note"      hold drawing (the same hold.json the Hold button writes)
//   node studio/cli.mjs release BOARD
//   node studio/cli.mjs agent BOARD <name> "<doing>"     BOARD/studio/agents/<name>.json
//   node studio/cli.mjs prune BOARD [--yes] [--force]
//       Lists what reel close deletes (old versions, derived files, thumbnails); --yes deletes it (only on a
//       locked board unless --force). Keeps frames/ (every picture folder) and studio/events.jsonl.
import fs from 'node:fs';
import path from 'node:path';
import { CACHE_DIR, boardIdOf } from './server/paths.js';

const NAME = /^[A-Za-z0-9._-]+$/;

function die(msg, code = 2) {
  process.stderr.write(`studio cli: ${msg}\n`);
  process.exit(code);
}

/** Local time with its offset, like the contract's examples (2026-11-16T10:14:05+05:30). */
export function isoLocal(d = new Date()) {
  const off = -d.getTimezoneOffset();
  const p = (n) => String(Math.floor(Math.abs(n))).padStart(2, '0');
  const local = new Date(d.getTime() + off * 60000).toISOString().slice(0, 19);
  return `${local}${off >= 0 ? '+' : '-'}${p(off / 60)}:${p(off % 60)}`;
}

/** tmp file in the same folder, then rename: a reader never sees half a file. */
function writeAtomic(file, text) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  const tmp = path.join(path.dirname(file), `.${path.basename(file)}.${process.pid}.tmp`);
  fs.writeFileSync(tmp, text);
  fs.renameSync(tmp, file);
}

function readJson(file, fallback = null) {
  try {
    return JSON.parse(fs.readFileSync(file, 'utf8'));
  } catch {
    return fallback;
  }
}

function boardOf(arg) {
  if (!arg) die('give the board folder (the one that holds konte.json)');
  const dir = path.resolve(arg);
  if (!fs.existsSync(path.join(dir, 'konte.json'))) die(`no konte.json in ${arg}`);
  return { arg: arg.replace(/\/+$/, ''), dir, sdir: path.join(dir, 'studio') };
}

function flag(args, name, def = null) {
  const i = args.indexOf(`--${name}`);
  if (i < 0) return def;
  const v = args[i + 1];
  args.splice(i, 2);
  return v;
}
function has(args, name) {
  const i = args.indexOf(`--${name}`);
  if (i >= 0) args.splice(i, 1);
  return i >= 0;
}

const readHold = (sdir) => {
  const h = readJson(path.join(sdir, 'hold.json'), {});
  return { hold: h?.hold === true, note: String(h?.note || '') };
};
const readRejects = (sdir) => readJson(path.join(sdir, 'rejects.json'), { rejects: [] })?.rejects || [];
const readStatus = (sdir) => readJson(path.join(sdir, 'status.json'), null);
const allApproved = (st) => !!st && st.counts?.total > 0 && st.counts.approved === st.counts.total;
/** Scenes that have refs gating them (status.json "gates" with a non-empty "by") and are open now. */
const openGated = (st) =>
  Object.entries(st?.gates || {})
    .filter(([, g]) => g.open && g.by?.length)
    .map(([k]) => k);

// ---------- wait ----------

/** The one thing to report now (or null), given what was reported before. Hold first, then a round, then done. */
function nextEvent(b, state) {
  const h = readHold(b.sdir);
  if (h.hold !== state.hold || (h.hold && h.note !== state.note)) {
    return { line: { event: 'hold', hold: h.hold, note: h.note }, state: { ...state, hold: h.hold, note: h.note } };
  }
  const fresh = readRejects(b.sdir).filter((r) => Number(r.round) > state.round);
  if (fresh.length) {
    const round = Math.max(...fresh.map((r) => Number(r.round)));
    const line = { event: 'round', round, frames: fresh.map((r) => r.frame), rejects: `${b.arg}/studio/rejects.json` };
    return { line, state: { ...state, round } };
  }
  const st = readStatus(b.sdir);
  const openNow = openGated(st);
  const was = state.open || [];
  // A scene that closed again leaves the list, so its next opening reports.
  const kept = was.filter((k) => openNow.includes(k));
  const opened = openNow.filter((k) => !was.includes(k));
  if (opened.length) return { line: { event: 'refs_approved', scenes: opened }, state: { ...state, open: [...kept, ...opened] } };
  if (kept.length !== was.length) state.open = kept; // saved by the caller
  const all = allApproved(st);
  if (all && !state.all) return { line: { event: 'all_approved' }, state: { ...state, all: true } };
  if (!all && state.all) state.all = false; // something reopened: the next "all approved" counts again
  return null;
}

async function wait(args) {
  const timeout = Number(flag(args, 'timeout', 0)) || 0;
  const since = flag(args, 'since', null);
  const b = boardOf(args[0]);
  fs.mkdirSync(b.sdir, { recursive: true });
  const stateFile = path.join(b.sdir, '.wait-state');
  const saved = readJson(stateFile, null);
  // First wait on a board: Hold counts as "not held", round 0, not all approved, so anything already true reports.
  const state = { round: 0, hold: false, note: '', all: false, open: [], ...(saved || {}) };
  if (since != null) state.round = Number(since) || 0;

  const finish = (line, next) => {
    if (next) writeAtomic(stateFile, JSON.stringify({ ...next, at: isoLocal() }) + '\n');
    process.stdout.write(JSON.stringify(line) + '\n');
    process.exit(0);
  };
  const check = () => {
    const before = JSON.stringify(state.open);
    const e = nextEvent(b, state);
    if (e) return finish(e.line, e.state);
    // a gated scene closed again: remember it now, so its next opening reports even after a timeout
    if (JSON.stringify(state.open) !== before) writeAtomic(stateFile, JSON.stringify({ ...state, at: isoLocal() }) + '\n');
  };

  // Watch first, then look: an event that lands between the two is still seen.
  let timer = null;
  const watcher = fs.watch(b.sdir, (ev, name) => {
    if (name && name.startsWith('.')) return; // tmp files and our own .wait-state
    clearTimeout(timer);
    timer = setTimeout(check, 40); // Studio writes rejects.json and status.json together; let both land
  });
  watcher.on('error', (e) => die(`watching ${b.sdir} failed: ${e.message}`));
  check();
  if (timeout > 0) setTimeout(() => finish({ event: 'timeout' }, null), timeout * 1000);
}

// ---------- the other commands ----------

function rejects(args) {
  const b = boardOf(args[0]);
  const list = readRejects(b.sdir);
  const h = readHold(b.sdir);
  if (h.hold) console.log(`Drawing is HELD${h.note ? `: ${h.note}` : ''}. Draw nothing until it is released.\n`);
  if (!list.length) return console.log(`No rejects waiting on ${b.arg}`);
  const rounds = [...new Set(list.map((r) => r.round))].sort((x, y) => x - y);
  console.log(`${list.length} ${list.length === 1 ? 'reject' : 'rejects'} on ${b.arg} (round ${rounds.join(', ')})\n`);
  for (const r of list) {
    console.log(`${r.frame}  v${r.version}  round ${r.round}${r.cuts?.length ? `  cut ${r.cuts.join(', ')}` : ''}`);
    console.log(`  reason:  ${r.reason}`);
    console.log(`  redraw:  ${b.arg}/${r.file}`);
    console.log(`  old:     ${b.arg}/${r.old}`);
    console.log('');
  }
}

function status(args) {
  const b = boardOf(args[0]);
  const st = readStatus(b.sdir);
  const h = readHold(b.sdir);
  if (!st) return console.log(`${b.arg}: Studio has not read this board yet (no studio/status.json)${h.hold ? `; HELD: ${h.note}` : ''}`);
  const c = st.counts || {};
  const waiting = readRejects(b.sdir).length;
  const parts = [`${c.total} slots`, `${c.todo} to draw`, `${c.needs_approval} to review`, `${c.approved} approved`, `${c.rejected} rejected (${waiting} sent, ${c.unsent || 0} not sent)`];
  if (h.hold) parts.push(`HELD${h.note ? `: ${h.note}` : ''}`);
  if (st.locked) parts.push('locked');
  let line = `${b.arg}: ${parts.join(', ')}`;
  const refs = Object.entries(st.refs || {});
  if (refs.length) {
    const ok = refs.filter(([, r]) => r.status === 'approved').length;
    const gated = Object.entries(st.gates || {})
      .filter(([, g]) => !g.open)
      .map(([k, g]) => `${k} (waits for ${g.waits.map((id) => st.refs[id]?.name || id).join(', ')})`);
    line += `; refs ${ok} of ${refs.length} approved; ${gated.length ? `gated: ${gated.join(', ')}` : 'no scene gated'}`;
  }
  console.log(line);
}

function hold(args, on) {
  const b = boardOf(args[0]);
  const note = on ? String(args[1] || '').trim() : '';
  writeAtomic(path.join(b.sdir, 'hold.json'), JSON.stringify({ hold: on, note, at: isoLocal(), by: 'cli' }) + '\n');
  console.log(on ? `Held ${b.arg}${note ? `: ${note}` : ''}` : `Released ${b.arg}`);
}

function agent(args) {
  const b = boardOf(args[0]);
  const name = args[1];
  if (!name || !NAME.test(name)) die('agent name: letters, digits, dot, dash, underscore');
  const doing = String(args[2] || '').trim();
  writeAtomic(path.join(b.sdir, 'agents', `${name}.json`), JSON.stringify({ agent: name, doing, at: isoLocal() }) + '\n');
}

function sizeOf(p) {
  const st = fs.statSync(p);
  if (!st.isDirectory()) return { files: 1, bytes: st.size };
  let files = 0;
  let bytes = 0;
  for (const f of fs.readdirSync(p)) {
    const s = sizeOf(path.join(p, f));
    files += s.files;
    bytes += s.bytes;
  }
  return { files, bytes };
}

function prune(args) {
  const yes = has(args, 'yes');
  const force = has(args, 'force');
  const b = boardOf(args[0]);
  const targets = [];
  if (fs.existsSync(b.sdir)) {
    for (const f of fs.readdirSync(b.sdir)) if (f !== 'events.jsonl') targets.push(path.join(b.sdir, f));
  }
  // Leftover tmp files of drawers in the picture folders (a writer killed between write and rename).
  for (const d of fs.readdirSync(b.dir, { withFileTypes: true })) {
    if (!d.isDirectory() || d.name === 'studio') continue;
    for (const f of fs.readdirSync(path.join(b.dir, d.name))) if (f.startsWith('.') && f.includes('.tmp')) targets.push(path.join(b.dir, d.name, f));
  }
  const cache = path.join(CACHE_DIR, boardIdOf(b.dir));
  if (fs.existsSync(cache)) targets.push(cache);
  if (!targets.length) return console.log(`Nothing to prune in ${b.arg}`);
  let total = 0;
  console.log(`${yes ? 'Deleting' : 'Would delete'} (keeps every picture folder and studio/events.jsonl):`);
  for (const t of targets) {
    const s = sizeOf(t);
    total += s.bytes;
    const rel = t.startsWith(b.dir + path.sep) ? `${b.arg}/${path.relative(b.dir, t)}` : t;
    console.log(`  ${rel}${s.files > 1 || fs.statSync(t).isDirectory() ? `/  (${s.files} files)` : ''}  ${(s.bytes / 1e6).toFixed(1)} MB`);
  }
  console.log(`  total ${(total / 1e6).toFixed(1)} MB`);
  if (!yes) return console.log('\nRun again with --yes to delete.');
  const st = readStatus(b.sdir);
  if (!st?.locked && !force) die('the board is not locked: lock it in Studio first (or add --force)');
  for (const t of targets) fs.rmSync(t, { recursive: true, force: true });
  console.log('Done.');
}

/** Show this board's project in the running Studio (POST /api/boards): the page follows to it. */
async function open(args) {
  const port = Number(flag(args, 'port', process.env.STUDIO_PORT || 4747));
  const b = boardOf(args[0]);
  let r;
  try {
    r = await fetch(`http://127.0.0.1:${port}/api/boards`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ path: b.dir }) });
  } catch {
    die('Studio is not running', 1);
  }
  const data = await r.json().catch(() => ({}));
  if (!r.ok) die(data.error || `Studio said ${r.status}`, 1);
  console.log(`http://127.0.0.1:${port}/`);
}

// ---------- main ----------

const [cmd, ...rest] = process.argv.slice(2);
const srcLines = fs.readFileSync(new URL(import.meta.url), 'utf8').split('\n').slice(1);
const HELP = srcLines.slice(0, srcLines.findIndex((l) => !l.startsWith('//'))).map((l) => l.replace(/^\/\/ ?/, '')).join('\n');
switch (cmd) {
  case 'wait':
    await wait(rest);
    break;
  case 'rejects':
    rejects(rest);
    break;
  case 'status':
    status(rest);
    break;
  case 'hold':
    hold(rest, true);
    break;
  case 'release':
    hold(rest, false);
    break;
  case 'agent':
    agent(rest);
    break;
  case 'open':
    await open(rest);
    break;
  case 'prune':
    prune(rest);
    break;
  default:
    console.log(HELP);
    process.exit(cmd && cmd !== 'help' && cmd !== '--help' ? 2 : 0);
}
