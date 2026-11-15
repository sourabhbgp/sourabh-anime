#!/usr/bin/env node
// Review fit check (docs/plans/studio-ux.md 12): every fixture cut fits the Review stage at 1440 x 813 with
// no scroll bar, pictures fully inside the stage, above the caption. Boards: Do Thaliyan (16:9, 1 to 4
// pictures, also with the text sheet open), reel 8 (9:16), the intro (16:9, one per cut), and the made-up
// board with two extra cuts of 5 and 1 pictures added to its COPY.
//   STUDIO_TMP=<scratch> node studio/tools/test-review-fit.mjs
import fs from 'node:fs';
import path from 'node:path';
import { api, BASE, check, copyBoard, needBuild, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { burst } from './burst.mjs';
import { sleep } from './lib.mjs';

needBuild();
const out = {};
const b = await openBrowser({ port: 9416 });
const { page } = b;
page.on('pageerror', (e) => console.log('PAGE ERROR', e.message));
await page.setViewportSize({ width: 1440, height: 813 });

async function settle(id) {
  for (let last = -1, same = 0; same < 4; ) {
    const n = Object.values((await api('GET', `/api/boards/${id}`)).frames).filter((f) => f.v).length;
    same = n === last ? same + 1 : 0;
    last = n;
    await sleep(300);
  }
}

async function walk(name, { sheet = false } = {}, boardId) {
  const snap = await api('GET', `/api/boards/${boardId}`);
  const want = snap.cuts.filter((c) => c.panels.some((p) => p.frame)).length;
  await page.goto(`${BASE}/?debug=1`);
  await page.waitForFunction(() => document.querySelectorAll('[data-cut-row]').length > 0);
  await sleep(500);
  await page.keyboard.press('4');
  await sleep(300);
  await page.keyboard.press('Home');
  await sleep(200);
  await page.keyboard.press('Enter');
  await sleep(500);
  // the sheet is remembered in this browser: set it to what this walk needs
  const isOpen = (await page.locator('[data-text-sheet]').count()) > 0;
  if (isOpen !== sheet) {
    await page.keyboard.press('t');
    await sleep(300);
  }
  // Review preloads the full pictures of the next and previous cut only
  if (!sheet && name.startsWith('Do Thaliyan')) {
    const snapB = await api('GET', `/api/boards/${boardId}`);
    const first = snapB.cuts.find((c) => c.panels.some((p) => p.frame));
    const next = snapB.cuts[snapB.cuts.indexOf(first) + 1];
    const pre = await page.evaluate(() => window.__studio.preloaded || []);
    const ids = pre.map((u) => decodeURIComponent(u.split('/')[3]));
    const want = [...new Set(next.panels.map((p) => p.frame).filter(Boolean))];
    check('Review preloads the full pictures of the next cut (and the previous) only', ids.length === want.length && ids.every((x) => want.includes(x)) && pre.every((u) => u.endsWith('.png')), `${ids.join(', ')}`);
  }
  const seen = [];
  const bad = [];
  let sizes = {};
  for (let i = 0; i < 200; i++) {
    const m = await page.evaluate(() => {
      const main = document.querySelector('main[data-view="review"]');
      const stage = document.querySelector('[data-stage]').getBoundingClientRect();
      const cap = document.querySelector('[data-caption]').getBoundingClientRect();
      const figs = [...document.querySelectorAll('[data-stage] figure')].map((f) => f.getBoundingClientRect());
      const doc = document.scrollingElement;
      return {
        cut: main.dataset.reviewCut,
        n: figs.length,
        w: Math.round(figs[0]?.width || 0),
        h: Math.round(document.querySelector('[data-stage] [data-box]')?.getBoundingClientRect().height || 0),
        scroll: doc.scrollHeight > window.innerHeight + 1 || doc.scrollWidth > window.innerWidth + 1,
        inside: figs.every((r) => r.top >= stage.top - 1 && r.bottom <= cap.top + 1 && r.left >= -1 && r.right <= window.innerWidth + 1),
      };
    });
    if (seen.includes(m.cut)) break; // the last cut: Down stays on it
    seen.push(m.cut);
    sizes[m.n] = `${m.w} x ${m.h}`;
    if (m.scroll || !m.inside) bad.push(`${m.cut} (${m.n} pictures${m.scroll ? ', scrolls' : ''}${m.inside ? '' : ', outside the stage'})`);
    await page.keyboard.press('ArrowDown');
    await sleep(140);
  }
  out[`${name}${sheet ? ' + sheet' : ''}`] = { cuts: seen.length, of: want, sizes };
  check(`Review fit, ${name}${sheet ? ' with the text sheet' : ''}: Down visits every cut, each fits at 1440 x 813, no scroll`, seen.length === want && !bad.length, `${seen.length} of ${want} cuts visited; picture sizes by count ${JSON.stringify(sizes)}${bad.length ? `; bad: ${bad.slice(0, 5).join(', ')}` : ''}`);
}

for (const [fx, name, opts] of [
  ['do-thaliyan', 'Do Thaliyan 16:9', [{}, { sheet: true }]],
  ['totli', 'reel 8 9:16', [{}]],
  ['intro-opening', 'intro 16:9', [{}]],
  ['synth', 'made-up 9:16 with 5 and 1 picture cuts', [{}]],
]) {
  const t = copyBoard(fx, { withFrames: fx !== 'synth', tag: `fit-${fx}` });
  if (fx === 'synth') {
    const k = JSON.parse(fs.readFileSync(path.join(t.dir, 'konte.json'), 'utf8'));
    k.cuts.unshift(
      { id: 'S0-01', scene: 'Scene 0', secs: 3, shot: 'wide', panels: [1, 2, 3, 4, 5].map((i) => ({ img: `frames/S0-01p${i}.png`, note: `state ${i} of 5` })), action: 'Five states.', camera: '', dialogue: [], sound: '' },
      { id: 'S0-02', scene: 'Scene 0', secs: 2, shot: 'close', panels: [{ img: 'frames/S0-02.png', note: 'one picture' }], action: 'One state.', camera: '', dialogue: [], sound: '' },
    );
    fs.writeFileSync(path.join(t.dir, 'konte.json'), JSON.stringify(k));
  }
  const srv = await startServer(t.root);
  try {
    const { id } = await api('POST', '/api/boards', { path: t.dir });
    if (fx === 'synth') await burst({ board: t.dir, n: 30, secs: 1, mode: 'atomic', pool: t.pool });
    await settle(id);
    for (const o of opts) await walk(name, o, id);
    if (fx === 'do-thaliyan') {
      await page.keyboard.press('Escape');
      await sleep(300);
    }
  } finally {
    await srv.stop();
  }
}
await b.close();

out.results = results;
fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-review-fit.json'), JSON.stringify(out, null, 1));
const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
