#!/usr/bin/env node
// Click-through of the paths the phase tests do not cover:
// konte.json edited while open (a cut added, then a half-saved file), "N drawing" from studio/agents/*.json,
// the board switcher and Add board, the send-at-once switch, Lock (off until all approved, then on),
// R and N inside Review, the stream down (verdict keys refuse), the key sheet, the menu, light look.
//   STUDIO_TMP=<scratch> node studio/tools/test-clickthrough.mjs
import fs from 'node:fs';
import path from 'node:path';
import { api, BASE, check, copyBoard, needBuild, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { burst } from './burst.mjs';
import { sleep } from './lib.mjs';

needBuild();
const SHOTS = path.join(STUDIO, 'fixtures/shots');
const g = (page) => page.evaluate(() => ({ f: window.__studio.focused, sel: window.__studio.selected || [] }));
const msg = (page) => page.locator('[data-message]').getAttribute('data-message');
async function until(fn, ms = 8000) {
  const t0 = Date.now();
  for (;;) {
    const v = await fn();
    if (v || Date.now() - t0 > ms) return v;
    await sleep(50);
  }
}

const t = copyBoard('synth', { tag: 'click' });
const t2 = copyBoard('intro-opening', { withFrames: true, tag: 'click-intro' });
let srv = await startServer(t.root);
const { id } = await api('POST', '/api/boards', { path: t.dir });
const B = `/api/boards/${id}`;
await burst({ board: t.dir, n: 100, secs: 2, mode: 'atomic', pool: t.pool });
await until(async () => (await api('GET', B)).counts.drawn === 100, 30000);
const b = await openBrowser({ port: 9417 });
const { page } = b;
page.on('pageerror', (e) => console.log('PAGE ERROR', e.message));
const key = async (k, wait = 200) => (await page.keyboard.press(k), await sleep(wait));
/** Close an open menu: Esc, and if it is still there, a click on empty page. */
async function closeMenu() {
  await page.keyboard.press('Escape');
  if (await until(async () => !(await page.locator('[role=menu]').count()), 800)) return;
  await page.mouse.click(8, 400);
  await until(async () => !(await page.locator('[role=menu]').count()), 1500);
}
try {
  await page.goto(`${BASE}/?debug=1`);
  await page.waitForFunction(() => document.querySelector('main')?.dataset.cutsTotal === '40');
  await sleep(500);

  // Lock: off while frames are open, in the menu with the reason
  await page.locator('[data-menu]').click();
  await sleep(300);
  const lockItem = page.getByRole('menuitem', { name: /Lock storyboard/ });
  check('Lock is off in the menu while frames are open, with the reason', (await lockItem.getAttribute('data-disabled')) !== null && (await lockItem.innerText()).includes('Every frame must be drawn and approved first'));
  await page.screenshot({ path: path.join(SHOTS, 'click-menu.png') });
  await closeMenu();

  // the send-at-once switch (menu)
  await page.locator('[data-menu]').click();
  await page.getByRole('menuitem', { name: /Send each reject at once/ }).click();
  await sleep(400);
  check('send-at-once switch turns on', (await api('GET', B)).settings.autoSend === true);
  await closeMenu();
  await key('Home');
  await key('r', 300);
  await page.keyboard.type('sent at once test');
  await key('Enter', 800);
  const rj = JSON.parse(fs.readFileSync(path.join(t.dir, 'studio/rejects.json'), 'utf8'));
  check('with the switch on, a reject goes to agents at once', rj.rejects.length === 1 && rj.rejects[0].reason === 'sent at once test');
  check('and the message says it was sent', /sent in round 1/.test((await msg(page)) || ''), await msg(page));
  await page.locator('[data-menu]').click();
  await page.getByRole('menuitem', { name: /Send each reject at once/ }).click();
  await sleep(300);
  await closeMenu();
  check('send-at-once switch turns off', (await api('GET', B)).settings.autoSend === false);

  // R and N inside Review
  await key('Home', 300);
  await key('j', 200);
  await key('Enter', 500);
  const inReview = (await page.locator('main[data-view="review"]').count()) === 1;
  await key('r', 300);
  await page.screenshot({ path: path.join(SHOTS, 'click-review-reason-box.png') });
  await page.keyboard.type('review reject');
  await key('Enter', 700);
  const s1 = await api('GET', B);
  check('R inside Review rejects the focused frame and moves on', inReview && Object.values(s1.frames).some((f) => f.reason === 'review reject') && (await page.locator('main[data-view="review"]').count()) === 1);
  const before = (await g(page)).f;
  await key('n', 400);
  const after = (await g(page)).f;
  check('N inside Review goes to the next frame to review', after !== before && s1.frames[after]?.status === 'needs_approval', `${before} -> ${after}`);
  await key('Escape', 400);

  // konte.json edited while the page is open: a cut added
  const kf = path.join(t.dir, 'konte.json');
  const k = JSON.parse(fs.readFileSync(kf, 'utf8'));
  k.cuts.push({ id: 'S4-11', scene: 'Scene 4', secs: 2, shot: 'wide', panels: [{ img: 'frames/S4-11a.png', note: 'added while open' }], action: 'A new cut.', camera: '', dialogue: [], sound: '' });
  fs.writeFileSync(kf, JSON.stringify(k));
  await key('4', 300);
  const added = await until(async () => (await page.locator('main').getAttribute('data-cuts-total')) === '41');
  check('konte.json edited while open: the new cut appears and the message says so', !!added && /Sheet changed: 1 cut added/.test((await msg(page)) || ''), await msg(page));
  // a half-saved konte.json keeps the last good sheet and says so
  fs.writeFileSync(kf, '{"cuts": [ {"id": "S1-0');
  await sleep(1200);
  await page.reload();
  await page.waitForSelector('[data-cut-row]');
  await sleep(500);
  await key('4', 400);
  const warn = await page.locator('text=konte.json could not be read').count();
  const rowsNow = Number(await page.locator('main').getAttribute('data-cuts-total'));
  check('a half-saved konte.json keeps the last good sheet, with one amber line', warn === 1 && rowsNow === 41, `${warn} warning, ${rowsNow} cuts`);
  fs.writeFileSync(kf, JSON.stringify(k));
  await sleep(800);

  // "N drawing" from studio/agents/*.json
  fs.writeFileSync(path.join(t.dir, 'studio/agents/drawer-s1.json'), JSON.stringify({ agent: 'drawer-s1', doing: 'drawing S2-04', at: new Date().toISOString() }));
  fs.writeFileSync(path.join(t.dir, 'studio/agents/fixer.json'), JSON.stringify({ agent: 'fixer', doing: 'redrawing S1-03b', at: new Date().toISOString() }));
  const drawing = await until(async () => (await page.locator('[data-drawing]').count()) === 1 && (await page.locator('[data-drawing]').innerText()));
  check('agents that reported in the last 2 minutes show as "2 drawing"', drawing === '2 drawing', drawing);
  await page.locator('[data-drawing]').click();
  await sleep(300);
  const pop = await page.getByRole('menu').innerText();
  check('a click lists each agent and what it is doing', pop.includes('drawer-s1') && pop.includes('drawing S2-04') && pop.includes('fixer'));
  await page.screenshot({ path: path.join(SHOTS, 'click-agents.png') });
  await closeMenu();
  fs.writeFileSync(path.join(t.dir, 'studio/agents/fixer.json'), JSON.stringify({ agent: 'fixer', doing: 'done', at: new Date(Date.now() - 600000).toISOString() }));
  await until(async () => (await page.locator('[data-drawing]').innerText().catch(() => '')) === '1 drawing');
  check('an agent quiet for 10 minutes drops out', (await page.locator('[data-drawing]').innerText()) === '1 drawing');

  // Lock: approve everything left, then the top bar offers Lock storyboard
  await api('POST', `${B}/verdicts`, { verdict: 'cleared', items: Object.values((await api('GET', B)).frames).filter((f) => f.status === 'rejected').map((f) => ({ frame: f.id, v: f.v })) });
  await burst({ board: t.dir, ids: ['S4-11a'], mode: 'atomic', pool: t.pool });
  await until(async () => (await api('GET', B)).frames['S4-11a']?.v === 1);
  const all = await api('GET', B);
  await api('POST', `${B}/verdicts`, { verdict: 'approved', items: Object.values(all.frames).filter((f) => f.v && f.status !== 'approved').map((f) => ({ frame: f.id, v: f.v })) });
  const lockBtn = await until(async () => (await page.getByRole('button', { name: 'Lock storyboard' }).count()) === 1);
  check('when every frame is drawn and approved the top bar offers Lock storyboard', !!lockBtn);
  await page.getByRole('button', { name: 'Lock storyboard' }).click();
  const locked = await until(async () => (await page.locator('header').innerText()).includes('Storyboard locked'));
  check('Lock: the top bar says Storyboard locked, the server agrees', !!locked && (await api('GET', B)).locked === true);
  await key('1', 400);
  check('To review empty: one centred line', (await page.locator('[data-empty]').innerText()).startsWith('All 101 approved'), await page.locator('[data-empty]').innerText());
  await page.screenshot({ path: path.join(SHOTS, 'click-all-approved.png') });

  // The stream down: verdict keys refuse and say so
  await key('4', 300);
  await srv.kill();
  await until(async () => (await page.locator('header').innerText()).includes('Reconnecting'));
  await key('a', 300);
  check('server down: Reconnecting shows, and A answers "Not saved: Studio is not running"', (await msg(page)) === 'Not saved: Studio is not running');
  srv = await startServer(t.root);
  await until(async () => !(await page.locator('header').innerText()).includes('Reconnecting'), 10000);
  check('server back: Reconnecting goes away by itself', !(await page.locator('header').innerText()).includes('Reconnecting'));

  // Picture size on the Board: = bigger (fewer columns), - smaller; remembered per board; focus kept in view
  await key('4', 300);
  await key('End', 900);
  const colsOf = () => page.evaluate(() => {
    const xs = new Set([...document.querySelectorAll('main[data-view="board"] [data-box]')].map((b) => Math.round(b.getBoundingClientRect().width)));
    return Math.round(Math.max(...xs));
  });
  const w0 = await colsOf();
  await key('=', 600);
  await key('=', 600);
  const w1 = await colsOf();
  const f = (await g(page)).f;
  const inView = await page.evaluate((id) => {
    const r = document.querySelector(`[data-box="${id}"]`)?.getBoundingClientRect();
    return !!r && r.top >= 40 && r.bottom <= innerHeight - 32;
  }, f);
  check('= makes the pictures bigger and keeps the focused frame in view', w1 > w0 && inView, `${w0} px -> ${w1} px wide, focus ${f} in view: ${inView}`);
  await key('-', 600);
  const w2 = await colsOf();
  check('- makes them smaller again', w2 < w1, `${w1} -> ${w2} px`);
  await page.locator('[data-size-control]').click();
  await sleep(300);
  await page.locator('[data-size-item="3"]').click();
  await sleep(600);
  const pref = await page.evaluate(() => Object.entries(localStorage).filter(([k]) => k.startsWith('studio.cols.')));
  check('the grid popover sets 3 columns, remembered for this board', pref.length === 1 && pref[0][1] === '3', JSON.stringify(pref));
  await page.screenshot({ path: path.join(SHOTS, 'click-size-3.png') });
  await page.locator('[data-size-control]').click();
  await page.locator('[data-size-item="auto"]').click();
  await sleep(400);

  // The board switcher and Add board
  await page.locator('[data-board-switcher]').click();
  await page.getByRole('menuitem', { name: 'Add board' }).click();
  await sleep(500);
  // the copy lives outside the repo, so the list shows repo boards; add the copy by its path through the API
  // the same way the dialog does, then switch with the menu
  const listed = await page.getByRole('dialog').innerText();
  check('Add board lists only projects/ boards', listed.includes('projects/') && !listed.includes('studio/fixtures'), listed.split('\n').slice(2).join(', '));
  await key('Escape', 300);
  const { id: id2 } = await api('POST', '/api/boards', { path: t2.dir });
  await until(async () => (await api('GET', `/api/boards/${id2}`)).counts.drawn === 47, 20000); // its startup ingest
  await sleep(1000);
  await page.reload();
  await page.waitForSelector('[data-cut-row]');
  await sleep(500);
  const title2 = await page.locator('[data-board-switcher]').innerText();
  // test boards (copies outside the repo here) are hidden until "Show test boards" is on
  await page.locator('[data-board-switcher]').click();
  await sleep(300);
  const hidden = (await page.locator('[data-board-item]').count()) === 0;
  await closeMenu();
  await page.locator('[data-menu]').click();
  await page.locator('[data-show-test]').click();
  await sleep(400);
  await closeMenu();
  await page.locator('[data-board-switcher]').click();
  await sleep(300);
  const items = await page.locator('[data-board-item]').allInnerTexts();
  check('test boards are hidden in the switcher until "Show test boards" is on, then listed with one line each', hidden && items.length === 2 && items.every((x) => /frames?, (\d+ to review|locked)/.test(x)), items.map((x) => x.replace(/\n/g, ' | ')).join(' / '));
  await closeMenu();
  await page.locator('[data-board-switcher]').click();
  await page.getByRole('menuitem', { name: /Fixture: made-up board/ }).click();
  const switched = await until(async () => (await page.locator('[data-board-switcher]').innerText()).includes('Fixture: made-up board'));
  check('the board switcher changes board', title2.includes('YouTube intro') && !!switched, `${title2} -> made-up`);
  // Another board gets new frames: a quiet "Title: N new" link in the top bar switches to it.
  await burst({ board: t2.dir, n: 3, secs: 0.3, mode: 'atomic' });
  const link = await until(async () => (await page.locator('[data-elsewhere]').count()) && (await page.locator('[data-elsewhere]').innerText()), 15000);
  check('another board gets frames: the top bar shows "Title: N new"', /YouTube intro.*: 3 new$/.test(link || ''), link);
  await page.locator('[data-elsewhere]').click();
  const went = await until(async () => (await page.locator('[data-board-switcher]').innerText()).includes('YouTube intro'));
  check('the link switches to that board and goes away', !!went && (await page.locator('[data-elsewhere]').count()) === 0);
  await until(async () => !(await page.locator('[role=menu]').count()), 2000);
  await sleep(400);

  // Keys sheet and light look
  await key('?', 400);
  const sheetText = await page.locator('[data-keys-sheet]').innerText();
  check('? opens the key sheet (Move, Judge, Select, See more)', ['Move', 'Judge', 'Select', 'See more'].every((x) => sheetText.includes(x)));
  await page.screenshot({ path: path.join(SHOTS, 'click-keys.png') });
  await key('Escape', 300);
  await page.locator('[data-menu]').click();
  await page.getByRole('menuitem', { name: 'Light look' }).click();
  await sleep(400);
  check('Light look switches the theme and is remembered', !(await page.evaluate(() => document.documentElement.classList.contains('dark'))) && (await page.evaluate(() => localStorage.getItem('studio.look'))) === 'light');
  await page.screenshot({ path: path.join(SHOTS, 'click-light.png') });
  await page.locator('[data-menu]').click();
  await page.getByRole('menuitem', { name: 'Light look' }).click();
  await sleep(300);
  await closeMenu();
} finally {
  await b.close();
  await srv.stop();
}

fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-clickthrough.json'), JSON.stringify({ results }, null, 1));
const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
