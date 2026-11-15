#!/usr/bin/env node
// Phase 4 checks: the agent loop. Fixtures only (copies of studio/fixtures/loop), port 4757, never Codex quota.
//   STUDIO_TMP=<scratch> node studio/tools/test-phase4.mjs
// 1. codex_image.py --fake --board draws all 10 slots (atomic writes, notes, agent status, hold check in dry-run).
// 2. 2 rejected via the API and sent: `cli.mjs wait` wakes with exactly those 2; a wait started after still sees it.
// 3. A fake fixer redraws them with codex_image.py --fake (no --force: they are in rejects.json); an approved frame
//    is refused without --force. Studio shows them redrawn with the old reason. Hold in the page (H, top bar, menu,
//    agents popover) and from the CLI; wait wakes on each change. Approve the 2: wait says all_approved.
// 4. Hold during a 10-job fake run: running jobs finish, no new job starts, exit 3.
// 5. prune lists, refuses an unlocked board, and on a locked one leaves frames/ and events.jsonl only.
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { api, BASE, check, copyBoard, needBuild, readEvents, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { sleep } from './lib.mjs';

needBuild();
const REPO = path.resolve(STUDIO, '..');
const CLI = path.join(STUDIO, 'cli.mjs');
const CODEX = path.join(REPO, 'scripts/codex_image.py');
const SHOTS = path.join(STUDIO, 'fixtures/shots');
fs.mkdirSync(SHOTS, { recursive: true });
const out = {};

const { root, dir } = copyBoard('loop', { tag: 'phase4' });
const env = { ...process.env, STUDIO_CACHE: path.join(root, '.cache'), CODEX_IMAGE_FAKE_SECS: '0.3' };

/** Run a command; resolves {code, out, lines:[{t, text}]}. onLine sees each stdout line as it comes. */
function run(cmd, args, { onLine, extraEnv } = {}) {
  const child = spawn(cmd, args, { env: { ...env, ...extraEnv }, stdio: ['ignore', 'pipe', 'pipe'] });
  const lines = [];
  let buf = '';
  let err = '';
  child.stdout.on('data', (d) => {
    buf += d;
    let i;
    while ((i = buf.indexOf('\n')) >= 0) {
      const text = buf.slice(0, i);
      buf = buf.slice(i + 1);
      lines.push({ t: Date.now(), text });
      onLine?.(text, child);
    }
  });
  child.stderr.on('data', (d) => (err += d));
  const done = new Promise((r) => child.on('exit', (code) => r({ code, out: lines.map((l) => l.text).join('\n') + buf, lines, err, end: Date.now() })));
  return Object.assign(done, { child });
}
const cli = (...args) => run(process.execPath, [CLI, ...args]);
const codex = (jobsFile, extra = [], extraEnv) => run('python3', [CODEX, '--jobs', jobsFile, '--fake', ...extra], { extraEnv });
/** A `wait` started now; .line is the parsed JSON it printed. */
function waitFor(board, ...args) {
  const p = cli('wait', board, ...args);
  return Object.assign(
    p.then((r) => ({ ...r, line: r.out.trim() ? JSON.parse(r.out.trim().split('\n').pop()) : null })),
    { child: p.child },
  );
}
const running = (p) => p.child.exitCode === null;

function jobsFor(board, ids, { note = 'first draw', file = 'jobs.json' } = {}) {
  const f = path.join(path.dirname(board), file);
  fs.writeFileSync(f, JSON.stringify({ board, defaults: { aspect: '9:16', note }, jobs: ids.map((id) => ({ id, prompt: `test picture ${id}`, out: path.join(board, 'frames', `${id}.png`) })) }, null, 1));
  return f;
}
const slotIds = (board) => {
  const k = JSON.parse(fs.readFileSync(path.join(board, 'konte.json'), 'utf8'));
  return k.cuts.flatMap((c) => c.panels.map((p) => p.img.slice(7, -4)));
};
async function until(fn, ms = 8000) {
  const t0 = Date.now();
  for (;;) {
    const v = await fn();
    if (v || Date.now() - t0 > ms) return v;
    await sleep(80);
  }
}

let srv = await startServer(root);
const { id } = await api('POST', '/api/boards', { path: dir });
const B = `/api/boards/${id}`;
const state = () => api('GET', B);
const ids = slotIds(dir);
const readJ = (f) => JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
let b = null;

try {
  // ---------- 1. draw all 10 ----------
  const jobs = jobsFor(dir, ids);
  const dry = await codex(jobs, ['--dry-run']);
  check('dry-run shows the hold check and the slot of every job', dry.code === 0 && /hold check before each job: .*hold\.json -> not held/.test(dry.out) && ids.every((f) => dry.out.includes(`slot: ${f} (frames/${f}.png`)), dry.out.split('\n')[2]);
  check('dry-run writes nothing', fs.readdirSync(path.join(dir, 'frames')).length === 0);

  const seen = [];
  const fw = fs.watch(path.join(dir, 'frames'), (ev, name) => name && seen.push(name));
  const t0 = Date.now();
  const draw = await codex(jobs);
  fw.close();
  check('codex_image.py --fake --board draws all 10 (exit 0)', draw.code === 0 && /10\/10 done/.test(draw.out), `exit ${draw.code}, ${Date.now() - t0} ms`);
  let s = await until(async () => {
    const x = await state();
    return ids.every((f) => x.frames[f]?.v === 1) && x;
  });
  check('Studio has all 10 as version 1, to review', !!s && s.counts.needs_approval === 10, JSON.stringify(s?.counts));
  const ev1 = readEvents(dir).filter((e) => e.type === 'version');
  check('each version carries the note: by codex_image, the job note, source Codex image_gen', ev1.length === 10 && ev1.every((e) => e.by === 'codex_image' && e.note === 'first draw' && e.source === 'Codex image_gen'));
  check('writes went through .<id>.tmp.png and a rename (the contract)', ids.every((f) => seen.includes(`.${f}.tmp.png`)), `${seen.filter((n) => n.includes('.tmp.png')).length} tmp names seen`);
  check('notes are gone after ingest; no tmp file left', fs.readdirSync(path.join(dir, 'frames')).every((f) => f.endsWith('.png') || f === 'codex-images.jsonl') && !fs.readdirSync(path.join(dir, 'frames')).some((f) => f.startsWith('.')));
  const health = await api('GET', '/api/health');
  check('Studio never read a half-written picture', health.ingest[id].badDecode === 0 && health.ingest[id].retries === 0, JSON.stringify(health.ingest[id]));
  const ag = readJ('studio/agents/codex_image.json');
  check('studio/agents/codex_image.json says what it did', ag.agent === 'codex_image' && /finished 10 of 10/.test(ag.doing), ag.doing);
  check('Studio lists codex_image as an agent', s.agents.some((a) => a.agent === 'codex_image'));

  // ---------- 2. reject 2, send, wait wakes ----------
  const bad = [ids[2], ids[7]];
  const reason = { [bad[0]]: 'eyes look right; must look left at him', [bad[1]]: 'saree must be the green one' };
  const w1 = waitFor(dir, '--timeout', '60');
  await sleep(1000);
  check('wait blocks while nothing happened', running(w1));
  s = await state();
  await api('POST', `${B}/verdicts`, { verdict: 'approved', items: ids.filter((f) => !bad.includes(f)).map((f) => ({ frame: f, v: 1 })) });
  for (const f of bad) await api('POST', `${B}/verdicts`, { verdict: 'rejected', reason: reason[f], items: [{ frame: f, v: 1 }] });
  await sleep(800);
  check('wait still blocks for approvals and unsent rejects', running(w1));
  const tSend = Date.now();
  const sent = await api('POST', `${B}/send`);
  const r1 = await w1;
  out.waitWakeMs = r1.end - tSend;
  check('Send: wait wakes with exactly those 2 frames, round 1', r1.line?.event === 'round' && r1.line.round === 1 && JSON.stringify([...r1.line.frames].sort()) === JSON.stringify([...bad].sort()) && sent.round.n === 1, `${JSON.stringify(r1.line)} after ${out.waitWakeMs} ms`);
  check('its rejects path points at the board', r1.line?.rejects === `${dir}/studio/rejects.json` && fs.existsSync(r1.line.rejects));

  const tw2 = Date.now();
  const w2 = await waitFor(dir, '--since', '0', '--timeout', '5');
  check('a wait started after the event (--since 0) returns it at once', w2.line?.event === 'round' && w2.line.round === 1 && w2.end - tw2 < 1500, `${JSON.stringify(w2.line)} in ${w2.end - tw2} ms`);
  const w3 = await waitFor(dir, '--timeout', '1');
  check('the next wait does not repeat it (.wait-state)', w3.line?.event === 'timeout', JSON.stringify(w3.line));

  const rj = await cli('rejects', dir);
  check('cli rejects: frame, version, reason, redraw path, old version path', bad.every((f) => rj.out.includes(`${f}  v1  round 1`) && rj.out.includes(reason[f]) && rj.out.includes(`${dir}/frames/${f}.png`) && rj.out.includes(`${dir}/studio/versions/${f}/v001.png`)), rj.out.split('\n')[0]);
  const st = await cli('status', dir);
  check('cli status: one line of counts', st.out.trim().split('\n').length === 1 && /10 slots, 0 to draw, 0 to review, 8 approved, 2 rejected \(2 sent, 0 not sent\)/.test(st.out), st.out.trim().replace(dir, 'BOARD'));

  // ---------- 3. the fixer ----------
  const guard = await codex(jobsFor(dir, [ids[0]], { file: 'jobs-guard.json', note: 'should not land' }));
  await sleep(500);
  check('an approved frame is never overwritten without --force (exit 1, still v1)', guard.code === 1 && /exists \(use --force\)/.test(guard.out) && (await state()).frames[ids[0]].v === 1, `exit ${guard.code}`);

  const fixAgentCmd = await cli('agent', dir, 'fake-fixer', `fixing ${bad.join(' ')}`);
  check('cli agent writes studio/agents/<name>.json', fixAgentCmd.code === 0 && readJ('studio/agents/fake-fixer.json').doing === `fixing ${bad.join(' ')}`);
  const fix = await codex(jobsFor(dir, bad, { file: 'jobs-fix.json', note: 'fixed as asked' }));
  check('the fixer redraws the 2 rejects without --force (they are in rejects.json)', fix.code === 0 && (fix.out.match(/redraw of a reject/g) || []).length === 2, `exit ${fix.code}`);
  s = await until(async () => {
    const x = await state();
    return bad.every((f) => x.frames[f].v === 2) && x;
  });
  check('Studio: both are v2, to review, marked redrawn with the old reason', !!s && bad.every((f) => s.frames[f].status === 'needs_approval' && s.frames[f].redrawn?.v === 1 && s.frames[f].redrawn.reason === reason[f]));
  const rj2 = await until(() => readJ('studio/rejects.json').rejects.length === 0, 3000);
  check('rejects.json is empty again', !!rj2);

  b = await openBrowser({ port: 9416 });
  const { page } = b;
  page.on('pageerror', (e) => console.log('PAGE ERROR', e.message));
  await page.goto(`${BASE}/?debug=1`);
  await page.waitForFunction(() => document.querySelectorAll('[data-cut-row]').length > 0);
  await sleep(700);
  await page.keyboard.press('1');
  await sleep(500);
  const view = await page.evaluate(() => [...document.querySelectorAll('figure[data-status="needs_approval"][data-dim="0"]')].map((f) => ({ id: f.dataset.frame, look: f.dataset.look, text: f.innerText })));
  check('the page: To review shows exactly the 2, redrawn, with "was: <reason>"', JSON.stringify(view.map((v) => v.id).sort()) === JSON.stringify([...bad].sort()) && view.every((v) => v.look === 'redrawn' && v.text.includes(`was: ${reason[v.id]}`)), view.map((v) => `${v.id}:${v.look}`).join(' '));
  await page.screenshot({ path: path.join(SHOTS, 'phase4-redrawn.png') });

  // Hold from the page: H, a note, Enter.
  const w4 = waitFor(dir, '--timeout', '30');
  await sleep(400);
  await page.keyboard.press('h');
  await page.waitForSelector('[data-hold-box] input');
  await sleep(150);
  await page.keyboard.type('wrong saree colour in all of scene 1');
  await page.screenshot({ path: path.join(SHOTS, 'phase4-hold-box.png') });
  await page.keyboard.press('Enter');
  const r4 = await w4;
  const hj = readJ('studio/hold.json');
  check('H + note + Enter: hold.json held with the note', hj.hold === true && hj.note === 'wrong saree colour in all of scene 1');
  check('wait wakes with the hold and its note', r4.line?.event === 'hold' && r4.line.hold === true && r4.line.note === hj.note, JSON.stringify(r4.line));
  await page.waitForSelector('[data-held]', { timeout: 3000 });
  const bar = await page.evaluate(() => ({ text: document.querySelector('[data-held]').innerText, color: getComputedStyle(document.querySelector('[data-held]')).color, msg: document.querySelector('[data-status-line]').innerText }));
  check('top bar shows "Drawing held" (amber); the message slot says how to release', bar.text === 'Drawing held' && /H releases/.test(bar.msg), `${bar.color}`);
  await page.screenshot({ path: path.join(SHOTS, 'phase4-held.png') });

  // A job runner started now starts nothing.
  const heldRun = await codex(jobsFor(dir, [ids[0]], { file: 'jobs-held.json' }), ['--force']);
  check('codex_image.py while held: starts nothing, exit 3, lists the job', heldRun.code === 3 && /held: 1 job not started: S1-01a/.test(heldRun.out) && !/\] start/.test(heldRun.out), `exit ${heldRun.code}`);

  // Release by clicking "Drawing held".
  const w5 = waitFor(dir, '--timeout', '30');
  await sleep(300);
  await page.click('[data-held]');
  const r5 = await w5;
  check('click "Drawing held": released, wait wakes with hold false', readJ('studio/hold.json').hold === false && r5.line?.event === 'hold' && r5.line.hold === false, JSON.stringify(r5.line));
  check('"Drawing held" is gone', await until(() => page.evaluate(() => !document.querySelector('[data-held]')), 3000));

  // Hold from the CLI: the page follows (Studio watches hold.json).
  await cli('hold', dir, 'orchestrator stop');
  const shown = await until(() => page.evaluate(() => document.querySelector('[data-held]')?.title || ''), 3000);
  check('cli hold: the page shows Drawing held with the note', /orchestrator stop/.test(shown), shown);
  // Release from the menu row.
  await page.click('[data-menu]');
  await page.waitForSelector('[data-menu-hold]');
  const rowText = await page.evaluate(() => document.querySelector('[data-menu-hold]').innerText.replace(/\s+/g, ' ').trim());
  await page.click('[data-menu-hold]');
  check('menu row "Release drawing H" releases', rowText === 'Release drawing H' && (await until(() => readJ('studio/hold.json').hold === false, 3000)), rowText);
  // The agents popover has the Hold button (it opens the note box).
  await page.waitForSelector('[data-drawing]', { timeout: 3000 });
  await page.click('[data-drawing]');
  await page.waitForSelector('[data-agents-hold]');
  await page.screenshot({ path: path.join(SHOTS, 'phase4-agents-hold.png') });
  await page.click('[data-agents-hold]');
  await page.waitForSelector('[data-hold-box] input');
  await sleep(200);
  const focusedInput = await page.evaluate(() => document.activeElement?.closest('[data-hold-box]') != null);
  await page.keyboard.type('from the popover');
  await page.keyboard.press('Enter');
  check('agents popover: Hold drawing opens the box, typing goes to it, Enter holds', focusedInput && (await until(() => readJ('studio/hold.json').note === 'from the popover', 3000)));
  await page.keyboard.press('h');
  check('H again releases', await until(() => readJ('studio/hold.json').hold === false, 3000));
  // Esc cancels the box without holding. (Wait for the page to show the release first: a late "held" stream message
  // could otherwise make this H a release instead of opening the box.)
  await until(async () => !(await page.$('[data-held]')), 3000);
  await sleep(600); // a late stream message corrects itself within ~100 ms
  await until(async () => !(await page.$('[data-held]')), 3000);
  await page.keyboard.press('h');
  await page.waitForSelector('[data-hold-box] input');
  await sleep(150);
  await page.keyboard.press('Escape');
  await sleep(300);
  check('Esc closes the box without holding', readJ('studio/hold.json').hold === false && !(await page.$('[data-hold-box]')));
  const holdEvents = readEvents(dir).filter((e) => e.type === 'hold');
  check('every hold change is one line in events.jsonl (page and cli)', holdEvents.length === 6 && holdEvents.some((e) => e.by === 'cli') && holdEvents.some((e) => e.by === 'sourabh'), holdEvents.map((e) => `${e.hold ? 'hold' : 'release'}:${e.by}`).join(' '));

  // Approve the 2: all approved.
  const w6 = waitFor(dir, '--timeout', '30');
  await sleep(400);
  check('wait blocks while 2 wait for review', running(w6));
  await page.keyboard.press('1');
  await sleep(300);
  for (let i = 0; i < 2; i++) {
    await page.keyboard.press('a');
    await sleep(250);
  }
  const r6 = await w6;
  check('approve the 2 in the page: wait returns all_approved', r6.line?.event === 'all_approved', JSON.stringify(r6.line));
  const w7 = await waitFor(dir, '--timeout', '1');
  check('all_approved is reported once', w7.line?.event === 'timeout');

  // ---------- 5. prune (this board) ----------
  const notLockedYes = await cli('prune', dir, '--yes');
  check('prune --yes refuses a board that is not locked', notLockedYes.code === 2 && /not locked/.test(notLockedYes.err) && fs.existsSync(path.join(dir, 'studio/versions')));
  await api('POST', `${B}/lock`);
  await sleep(400);
  await b.close();
  b = null;
  await srv.stop();
  const list = await cli('prune', dir);
  check('prune lists versions, derived files and thumbnails, deletes nothing', /studio\/versions\/\s+\(12 files\)/.test(list.out) && /status\.json/.test(list.out) && /\.cache/.test(list.out) && fs.existsSync(path.join(dir, 'studio/versions')), list.out.split('\n').length + ' lines');
  out.pruneList = list.out.replaceAll(root, 'ROOT');
  const del = await cli('prune', dir, '--yes');
  const left = fs.readdirSync(path.join(dir, 'studio'));
  check('prune --yes on the locked board: studio/ keeps only events.jsonl, frames/ untouched, thumbnails gone', del.code === 0 && JSON.stringify(left) === '["events.jsonl"]' && ids.every((f) => fs.existsSync(path.join(dir, 'frames', `${f}.png`))) && !fs.existsSync(path.join(root, '.cache', id)), left.join(','));

  // ---------- 4. Hold during a 10-job run ----------
  srv = await startServer(root);
  const h = copyBoard('loop', { tag: 'phase4-hold' });
  await api('POST', '/api/boards', { path: h.dir });
  let starts = 0;
  let holdAt = null;
  const holdRun = run('python3', [CODEX, '--jobs', jobsFor(h.dir, ids), '--fake', '--max-parallel', '2'], {
    extraEnv: { CODEX_IMAGE_FAKE_SECS: '1.5' },
    onLine: (line) => {
      if (/\] start/.test(line) && ++starts === 2 && !holdAt) {
        holdAt = Date.now();
        run(process.execPath, [CLI, 'hold', h.dir, 'stop mid batch']);
      }
    },
  });
  const hr = await holdRun;
  const started = hr.lines.filter((l) => /\] start/.test(l.text)).map((l) => l.text.match(/\[(.+?)\]/)[1]);
  const done = hr.lines.filter((l) => /\] done/.test(l.text)).map((l) => l.text.match(/\[(.+?)\]/)[1]);
  const pngs = fs.readdirSync(path.join(h.dir, 'frames')).filter((f) => f.endsWith('.png')).map((f) => f.slice(0, -4));
  const notStarted = ids.filter((f) => !started.includes(f));
  const heldLine = hr.out.match(/held: (\d+) jobs? not started: (.*)/);
  out.holdRun = { started, done, notStarted, exit: hr.code };
  check('Hold mid-run: exit 3', hr.code === 3, `exit ${hr.code}`);
  check('every job that started finished (and only those wrote a picture)', started.length >= 2 && JSON.stringify([...done].sort()) === JSON.stringify([...started].sort()) && JSON.stringify([...pngs].sort()) === JSON.stringify([...started].sort()), `${started.length} started, ${done.length} done, ${pngs.length} pictures`);
  check('no job started after the hold; the log lists the ones not started', notStarted.length === 10 - started.length && notStarted.length >= 6 && heldLine && Number(heldLine[1]) === notStarted.length && notStarted.every((f) => heldLine[2].split(' ').includes(f)), heldLine?.[0]);
  const ag2 = JSON.parse(fs.readFileSync(path.join(h.dir, 'studio/agents/codex_image.json'), 'utf8'));
  check('its agent status says it is held', /^held: \d+ jobs? not started$/.test(ag2.doing), ag2.doing);
  const hs = await until(async () => {
    const x = await api('GET', `/api/boards/${(await api('GET', '/api/boards')).boards.find((x) => x.rel === h.dir).id}`);
    return x.hold.hold && Object.values(x.frames).filter((f) => f.v).length === started.length && x;
  });
  check('Studio shows the hold and exactly the pictures that were drawn', !!hs, hs ? `${started.length} drawn, held: ${hs.hold.note}` : '');
} finally {
  await b?.close();
  await srv.stop();
}

out.results = results;
fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-phase4.json'), JSON.stringify(out, null, 1));
const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
