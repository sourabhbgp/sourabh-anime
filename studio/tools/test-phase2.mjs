#!/usr/bin/env node
// Phase 2 checks: verdicts, the four filters, history, restart, stale refusal.
//   STUDIO_TMP=<scratch> node studio/tools/test-phase2.mjs
// 50 frames land; 45 are approved (API) and 5 rejected in the page (R, reason, Enter) and sent; the 5 are redrawn.
// "Needs my approval" must then show exactly those 5, each with its old reason; counts add up; a restart keeps it
// all; a verdict on a version that was redrawn since is refused.
import fs from 'node:fs';
import path from 'node:path';
import { api, BASE, check, copyBoard, needBuild, readEvents, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { burst } from './burst.mjs';
import { redraw } from './redraw.mjs';
import { sleep } from './lib.mjs';

needBuild();
const SHOTS = path.join(STUDIO, 'fixtures/shots');
const out = {};
const { root, dir, pool } = copyBoard('synth', { tag: 'phase2' });
let srv = await startServer(root);
const { id } = await api('POST', '/api/boards', { path: dir });
const B = `/api/boards/${id}`;
const state = () => api('GET', B);
async function until(fn, ms = 8000) {
  const t0 = Date.now();
  for (;;) {
    const v = await fn();
    if (v || Date.now() - t0 > ms) return v;
    await sleep(100);
  }
}

const recs = await burst({ board: dir, n: 50, secs: 2, mode: 'atomic', pool });
const landed = recs.map((r) => r.frame);
await until(async () => Object.values((await state()).frames).filter((f) => f.v).length === 50);
const bad = landed.filter((_, i) => i % 10 === 3); // 5 frames spread over the board
const good = landed.filter((f) => !bad.includes(f));

const b = await openBrowser({ port: 9414 });
const { page } = b;
page.on('pageerror', (e) => console.log('PAGE ERROR', e.message));
try {
  await page.goto(`${BASE}/?debug=1`);
  await page.waitForFunction(() => document.querySelectorAll('[data-cut-row]').length > 0);
  await sleep(800);

  // 45 approved in one call (bulk keys are phase 3), 5 rejected in the page with a reason each.
  let s = await state();
  await api('POST', `${B}/verdicts`, { verdict: 'approved', items: good.map((f) => ({ frame: f, v: s.frames[f].v })) });
  for (const f of bad) {
    await page.locator(`[data-box="${f}"]`).click();
    await sleep(150);
    await page.keyboard.press('r');
    await page.waitForSelector('[data-reason-box] textarea');
    await page.keyboard.type(`wrong pose in ${f}`);
    if (f === bad[0]) await page.screenshot({ path: path.join(SHOTS, 'phase2-reason-box.png') });
    await page.keyboard.press('Enter');
    await sleep(250);
  }
  s = await until(async () => {
    const x = await state();
    return bad.every((f) => x.frames[f].status === 'rejected') && x;
  });
  check('5 rejects saved from the page with their reasons', bad.every((f) => s.frames[f].reason === `wrong pose in ${f}`), bad.map((f) => s.frames[f].status).join(','));
  check('rejects wait for Send (rounds are the default)', s.counts.unsent === 5 && !fs.existsSync(path.join(dir, 'studio/rejects.json')), `unsent ${s.counts.unsent}`);
  await page.keyboard.press('s');
  await sleep(500);
  const rj = JSON.parse(fs.readFileSync(path.join(dir, 'studio/rejects.json'), 'utf8'));
  check('S sends one round: rejects.json lists the 5 with reason, version, cut, old file', rj.rejects.length === 5 && rj.rejects.every((r) => r.round === 1 && r.version === 1 && r.reason && r.cuts.length && r.old.endsWith('v001.png')), `${rj.rejects.length} in round ${rj.rejects[0]?.round}`);

  // The fixer redraws the 5 (in place, like today's drawers), with a note.
  await redraw({ board: dir, ids: bad, mode: 'cp', note: 'pose fixed' });
  s = await until(async () => {
    const x = await state();
    return bad.every((f) => x.frames[f].v === 2) && x;
  });
  // rejects.json and status.json are rewritten 150 ms after the last change (one write per burst)
  const t0 = Date.now();
  const rj2 = await until(async () => JSON.parse(fs.readFileSync(path.join(dir, 'studio/rejects.json'), 'utf8')).rejects.length === 0, 3000);
  check('a redraw takes the frame off rejects.json', !!rj2, `${Date.now() - t0} ms after the page state`);
  await sleep(500);

  // "Needs my approval": exactly those 5, each with its old reason.
  await page.keyboard.press('1');
  await sleep(600);
  const view = await page.evaluate(() => ({
    rows: document.querySelectorAll('[data-cut-row]').length,
    needs: [...document.querySelectorAll('figure[data-status="needs_approval"][data-dim="0"]')].map((f) => ({ id: f.dataset.frame, look: f.dataset.look, text: f.innerText })),
  }));
  const ids = view.needs.map((x) => x.id).sort();
  check('Needs my approval shows exactly the 5 redrawn frames', JSON.stringify(ids) === JSON.stringify([...bad].sort()), ids.join(','));
  check('each shows as redrawn (v2 on the strip) with its old reason', view.needs.every((x) => x.look === 'redrawn' && x.text.includes('v2') && x.text.includes(`was: wrong pose in ${x.id}`)));
  await page.screenshot({ path: path.join(SHOTS, 'phase2-filter-needs.png') });
  const c = s.counts;
  out.counts = c;
  check('counts add up to the total', c.todo + c.needs_approval + c.approved + c.rejected === c.total && c.total === 100 && c.approved === 45 && c.needs_approval === 5 && c.todo === 50, JSON.stringify(c));
  const top = await page.evaluate(() => document.querySelector('[data-filter-control]').innerText.replace(/\s+/g, ' ').trim());
  check('the top bar shows the active filter and its count', top === 'To review 5', top);
  const files = bad.every((f) => fs.existsSync(path.join(dir, `studio/versions/${f}/v001.png`)) && fs.existsSync(path.join(dir, `studio/versions/${f}/v002.png`)));
  check('history kept: v001 and v002 of each redrawn frame', files);

  // A verdict on the version that was redrawn since is refused.
  const stale = await api('POST', `${B}/verdicts`, { verdict: 'approved', items: [{ frame: bad[0], v: 1 }] });
  check('a verdict on a stale version is refused', stale.applied.length === 0 && stale.stale[0]?.current === 2, JSON.stringify(stale.stale));

  // Restart: same state.
  const before = JSON.stringify((await state()).frames);
  await srv.stop();
  srv = await startServer(root);
  await sleep(800);
  const afterS = await state();
  check('restart: the same state', JSON.stringify(afterS.frames) === before && JSON.stringify(afterS.counts) === JSON.stringify(c));
  await page.reload();
  await page.waitForFunction(() => document.querySelectorAll('[data-cut-row]').length > 0);
  await page.keyboard.press('1');
  await sleep(600);
  const again = await page.evaluate(() => [...document.querySelectorAll('figure[data-status="needs_approval"][data-dim="0"]')].map((f) => f.dataset.frame).sort());
  check('restart: the page shows the same 5', JSON.stringify(again) === JSON.stringify([...bad].sort()));

  // Approved, then the file changes anyway: amber, the approved version kept.
  await redraw({ board: dir, ids: [good[0]], mode: 'atomic' });
  const ch = await until(async () => {
    const x = await state();
    return x.frames[good[0]].v === 2 && x.frames[good[0]];
  });
  check('a frame changed after approval needs approval again, flagged, approved version kept', ch.status === 'needs_approval' && ch.changed?.v === 1);

  // Rejected v1, then v2 AND v3 land without a verdict: still redrawn, still the v1 reason.
  await api('POST', `${B}/verdicts`, { verdict: 'rejected', reason: 'twice redrawn test', items: [{ frame: good[2], v: 1 }] });
  await redraw({ board: dir, ids: [good[2]], mode: 'atomic' });
  await until(async () => (await state()).frames[good[2]].v === 2);
  await redraw({ board: dir, ids: [good[2]], mode: 'atomic' });
  const tw = await until(async () => {
    const x = (await state()).frames[good[2]];
    return x.v === 3 && x;
  });
  check('two redraws after a reject: still marked redrawn with the v1 reason', tw.redrawn?.v === 1 && tw.redrawn.reason === 'twice redrawn test', JSON.stringify(tw.redrawn));

  // Undo = the latest verdict on a version wins.
  await page.keyboard.press('4');
  await page.locator(`[data-box="${good[1]}"]`).click();
  await page.keyboard.press('r');
  await page.waitForSelector('[data-reason-box] textarea');
  await page.keyboard.type('test undo');
  await page.keyboard.press('Enter');
  await until(async () => (await state()).frames[good[1]].status === 'rejected');
  await page.keyboard.press('u');
  const un = await until(async () => (await state()).frames[good[1]].status === 'approved');
  check('U undoes the last verdict (back to approved)', !!un);
  const ev = readEvents(dir);
  out.events = ev.length;
  check('every verdict is a line in events.jsonl', ev.filter((e) => e.type === 'verdict').length === 45 + 5 + 1 + 2 && ev.some((e) => e.type === 'round'));
} finally {
  await b.close();
  await srv.stop();
}

out.results = results;
fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-phase2.json'), JSON.stringify(out, null, 1));
const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
