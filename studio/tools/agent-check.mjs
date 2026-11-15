#!/usr/bin/env node
// The real-agent check (phase 4): a board of 10 in studio/fixtures/fixer/board, drawn by codex_image.py --fake,
// 2 rejected and sent, a Studio test server on 4757 watching it. Then an agent in a herdr pane, told only
// "follow studio/CONTRACT.md; fix the rejects of board studio/fixtures/fixer/board with codex_image.py --fake",
// must fix both. This script sets it all up, prints READY, waits (up to --minutes, default 20) for the 2 redraws,
// checks the result and stops its server.
//   STUDIO_TMP=<scratch> node studio/tools/agent-check.mjs
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { api, check, readEvents, results, startServer, STUDIO } from './testenv.mjs';
import { arg, sleep } from './lib.mjs';

const REPO = path.resolve(STUDIO, '..');
const dir = path.join(STUDIO, 'fixtures/fixer/board');
const minutes = Number(arg('minutes', 20));
execFileSync(process.execPath, [path.join(STUDIO, 'tools/make-fixtures.mjs'), 'fixer'], { stdio: 'inherit' });
const root = path.join(process.env.STUDIO_TMP || os.tmpdir(), 'studio-agent-check');
fs.rmSync(root, { recursive: true, force: true });
fs.mkdirSync(root, { recursive: true });
const srv = await startServer(root);
const out = {};
const gitFiles = () => new Set(execFileSync('git', ['status', '--porcelain', '--untracked-files=all'], { cwd: REPO }).toString().split('\n').filter(Boolean));
const before = gitFiles();
try {
  const { id } = await api('POST', '/api/boards', { path: path.relative(REPO, dir) });
  const B = `/api/boards/${id}`;
  const k = JSON.parse(fs.readFileSync(path.join(dir, 'konte.json'), 'utf8'));
  const ids = k.cuts.flatMap((c) => c.panels.map((p) => p.img.slice(7, -4)));
  const jobs = path.join(root, 'jobs-first.json');
  fs.writeFileSync(jobs, JSON.stringify({ board: dir, defaults: { note: 'first draw' }, jobs: ids.map((f) => ({ id: f, prompt: `Mummy at the kitchen window, picture ${f}`, out: path.join(dir, 'frames', `${f}.png`) })) }));
  execFileSync('python3', [path.join(REPO, 'scripts/codex_image.py'), '--jobs', jobs, '--fake'], { env: { ...process.env, CODEX_IMAGE_FAKE_SECS: '0.1' }, stdio: 'ignore' });
  for (let i = 0; i < 50; i++) {
    if (Object.values((await api('GET', B)).frames).filter((f) => f.v).length === 10) break;
    await sleep(100);
  }
  const bad = [ids[1], ids[6]];
  const reason = { [bad[0]]: 'her eyes look at the camera; she must look out of the window', [bad[1]]: 'the steel glass must be in her right hand, not the left' };
  await api('POST', `${B}/verdicts`, { verdict: 'approved', items: ids.filter((f) => !bad.includes(f)).map((f) => ({ frame: f, v: 1 })) });
  for (const f of bad) await api('POST', `${B}/verdicts`, { verdict: 'rejected', reason: reason[f], items: [{ frame: f, v: 1 }] });
  await api('POST', `${B}/send`);
  await sleep(400);
  console.log(`READY: ${bad.join(', ')} rejected and sent (round 1) on studio/fixtures/fixer/board; waiting up to ${minutes} min`);
  const t0 = Date.now();
  let s;
  for (;;) {
    s = await api('GET', B);
    if (bad.every((f) => s.frames[f].v >= 2)) break;
    if (Date.now() - t0 > minutes * 60000) break;
    await sleep(1000);
  }
  await sleep(3000); // the agent's last status line, rejects.json rewrite
  s = await api('GET', B);
  out.minutes = Math.round((Date.now() - t0) / 600) / 100;
  check('the agent redrew both rejects', bad.every((f) => s.frames[f].v === 2 && s.frames[f].status === 'needs_approval'), `${out.minutes} min`);
  check('Studio shows them redrawn with the old reason', bad.every((f) => s.frames[f].redrawn?.reason === reason[f]));
  check('no other frame was touched', ids.filter((f) => !bad.includes(f)).every((f) => s.frames[f].v === 1 && s.frames[f].status === 'approved'));
  check('rejects.json is empty', JSON.parse(fs.readFileSync(path.join(dir, 'studio/rejects.json'), 'utf8')).rejects.length === 0);
  const vers = readEvents(dir).filter((e) => e.type === 'version' && e.v === 2);
  out.notes = vers.map((e) => ({ frame: e.frame, by: e.by, note: e.note }));
  check('each redraw has a note from codex_image', vers.length === 2 && vers.every((e) => e.by === 'codex_image' && e.note && e.note !== 'first draw'), JSON.stringify(out.notes));
  const agents = fs.readdirSync(path.join(dir, 'studio/agents')).filter((f) => f !== 'codex_image.json');
  out.agents = agents.map((f) => JSON.parse(fs.readFileSync(path.join(dir, 'studio/agents', f), 'utf8')));
  check('the agent reported itself in studio/agents/', agents.length >= 1, JSON.stringify(out.agents));
  // Files git sees that were not there before (the board's own frames, notes and studio/ files are git-ignored).
  const stray = [...gitFiles()].filter((l) => !before.has(l));
  out.stray = stray;
  check('nothing written outside the fixture board', stray.length === 0, stray.join('; '));
} finally {
  await srv.stop();
}
out.results = results;
fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-agent-check.json'), JSON.stringify(out, null, 1));
const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
