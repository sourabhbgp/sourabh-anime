#!/usr/bin/env node
// Characters and places, the gate, one project, the drawer (docs/plans/studio-cast-places-ux.md, section 10 checks).
// A COPY of studio/fixtures/refs (make-fixtures.mjs refs): 2 character sheets (16:9), 1 place (9:16), 2 scenes.
// S1 is gated by all three refs, S2 only by "Him, soaked" (no scenes). Port 4757, never Codex quota.
//   STUDIO_TMP=<scratch> node studio/tools/test-refs.mjs
// Screenshots go to docs/plans/cast-places/shots/.
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { api, BASE, PORT, check, copyBoard, needBuild, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { sleep, writeFrame } from './lib.mjs';

needBuild();
const REPO = path.resolve(STUDIO, '..');
const CLI = path.join(STUDIO, 'cli.mjs');
const CODEX = path.join(REPO, 'scripts/codex_image.py');
const SHOTS = path.join(REPO, 'docs/plans/cast-places/shots');
fs.mkdirSync(SHOTS, { recursive: true });
const REFS = ['S0-lead-wet', 'S0-girl-back', 'S0-gate'];
const S1 = ['S1-01a', 'S1-01b', 'S1-02', 'S1-03a', 'S1-03b'];
const S2 = ['S2-01', 'S2-02a', 'S2-02b'];

function run(cmd, args, extraEnv = {}) {
  const child = spawn(cmd, args, { env: { ...process.env, CODEX_IMAGE_FAKE_SECS: '0.2', ...extraEnv }, stdio: ['ignore', 'pipe', 'pipe'] });
  let out = '';
  let err = '';
  child.stdout.on('data', (d) => (out += d));
  child.stderr.on('data', (d) => (err += d));
  const p = new Promise((r) => child.on('exit', (code) => r({ code, out, err })));
  return Object.assign(p, { child });
}
const cli = (...a) => run(process.execPath, [CLI, ...a]);
async function until(fn, ms = 8000) {
  const t0 = Date.now();
  for (;;) {
    const v = await fn();
    if (v || Date.now() - t0 > ms) return v;
    await sleep(80);
  }
}

const t = copyBoard('refs', { tag: 'refs' });
const { root, dir, pool } = t;
const env = { STUDIO_CACHE: path.join(root, '.cache') };
const srv = await startServer(root);
const { id } = await api('POST', '/api/boards', { path: dir });
const B = `/api/boards/${id}`;
const state = () => api('GET', B);
const status = () => JSON.parse(fs.readFileSync(path.join(dir, 'studio/status.json'), 'utf8'));
const put = (ids) => Promise.all(ids.map((f) => writeFrame(path.join(dir, 'frames'), f, fs.readFileSync(path.join(pool, `${f}.png`)))));
const approveApi = async (ids, verdict = 'approved') => {
  const s = await state();
  return api('POST', `${B}/verdicts`, { verdict, items: ids.map((f) => ({ frame: f, v: s.frames[f].v })) });
};
function jobs(ids, file) {
  const f = path.join(root, file);
  fs.writeFileSync(f, JSON.stringify({ board: dir, defaults: { aspect: '9:16', note: 'test' }, jobs: ids.map((x) => ({ id: x, prompt: `test ${x}`, out: path.join(dir, 'frames', `${x}.png`) })) }));
  return f;
}

const b = await openBrowser({ port: 9419 });
const { page } = b;
const errors = [];
page.on('pageerror', (e) => (errors.push(e.message), console.log('PAGE ERROR', e.message)));
const key = async (k, wait = 250) => (await page.keyboard.press(k), await sleep(wait));
const msg = () => page.locator('[data-message]').getAttribute('data-message');
/** Picture boxes of the refs (rounded px). */
const refBoxes = () =>
  page.evaluate((ids) => {
    const o = {};
    for (const f of ids) {
      const r = document.querySelector(`[data-ref-row="${f}"] [data-box]`)?.getBoundingClientRect();
      if (r) o[f] = [Math.round(r.left), Math.round(r.top + window.scrollY), Math.round(r.width), Math.round(r.height)];
    }
    return o;
  }, REFS);
const near = (a, b) => Math.abs(a - b) <= 1; // the real sheets are 1672 x 941, a hair off 16:9
const sceneTile = () =>
  page.evaluate(() => {
    const r = document.querySelector('[data-cut-row="S2-01"] [data-box]')?.getBoundingClientRect(); // a one-picture cut: one column
    const xs = new Set([...document.querySelectorAll('[data-cut-row]')].map((e) => Math.round(e.getBoundingClientRect().top)));
    return r ? { w: Math.round(r.width), h: Math.round(r.height), rowTops: xs.size } : null;
  });
async function setNav(open) {
  const now = (await page.locator('[data-nav]').count()) > 0;
  if (now !== open) await key('\\', 500);
}
async function shot(name) {
  await page.mouse.move(700, 800); // the status line: no hover left on a drawer row
  await sleep(500);
  await page.screenshot({ path: path.join(SHOTS, `${name}.png`) });
}

try {
  // ---------- server: one project, refs, gates ----------
  const boards = await api('GET', '/api/boards');
  check('/api/boards: the open board\'s project only, no candidates, recent or test lists', boards.project?.name === 'Fixture: characters and places' && boards.boards.length === 1 && boards.current === id && !('candidates' in boards) && !('recent' in boards) && !('test' in boards.boards[0]), JSON.stringify(boards.project));
  const snap = await state();
  check('konte: the refs cut is first, scene "Characters and places", sceneKey refs; scene cuts get S1 and S2', snap.cuts[0].refs === true && snap.cuts[0].sceneKey === 'refs' && snap.cuts[0].scene === 'Characters and places' && snap.cuts.slice(1).every((c) => /^S[12]$/.test(c.sceneKey)));
  check('konte: ref fields name, kind, scenes, aspect pass through', JSON.stringify(snap.cuts[0].panels.map((p) => [p.name, p.kind, p.scenes, p.aspect])) === JSON.stringify([['Him, soaked', 'character', null, [16, 9]], ['The girl, from behind', 'character', ['S1'], [16, 9]], ['The gate, night', 'place', ['S1'], [9, 16]]]));
  const st0 = await until(() => fs.existsSync(path.join(dir, 'studio/status.json')) && status());
  check('status.json: gates, both scenes closed; S1 waits for 3 refs, S2 for "Him, soaked" only', !st0.gates.S1.open && st0.gates.S1.waits.length === 3 && !st0.gates.S2.open && JSON.stringify(st0.gates.S2.waits) === '["S0-lead-wet"]', JSON.stringify(st0.gates));
  check('status.json: refs with name and status, every frame has its scene', Object.keys(st0.refs).length === 3 && st0.refs['S0-gate'].name === 'The gate, night' && st0.frames['S0-gate'].scene === 'refs' && st0.frames['S2-02a'].scene === 'S2');

  // ---------- codex_image.py: the gate ----------
  const jScenes = jobs([...S1, ...S2], 'jobs-scenes.json');
  const dry = await run('python3', [CODEX, '--jobs', jScenes, '--fake', '--dry-run'], env);
  check('codex_image --dry-run prints the gate per job', dry.code === 0 && (dry.out.match(/gate: CLOSED \(S1 waits for: Him, soaked, The girl, from behind, The gate, night\)/g) || []).length === 5 && (dry.out.match(/gate: CLOSED \(S2 waits for: Him, soaked\)/g) || []).length === 3, dry.out.split('\n').find((l) => l.includes('gate:')));
  const gated = await run('python3', [CODEX, '--jobs', jScenes, '--fake'], env);
  check('codex_image: scene jobs while refs wait: nothing drawn, exit 4, one "gated:" line per scene', gated.code === 4 && /gated: 5 jobs not started \(S1 waits for: Him, soaked, The girl, from behind, The gate, night\): S1-01a S1-01b S1-02 S1-03a S1-03b/.test(gated.out) && /gated: 3 jobs not started \(S2 waits for: Him, soaked\)/.test(gated.out) && !fs.readdirSync(path.join(dir, 'frames')).some((f) => f.startsWith('S')), gated.out.trim().split('\n').slice(-2).join(' | '));

  // the real refs land (as a drawer writes them)
  await put(REFS);
  await until(async () => (await state()).counts.needs_approval === 3);

  // ---------- the page at 1440 x 813, drawer open (first run, window >= 1280) ----------
  await page.setViewportSize({ width: 1440, height: 813 });
  await page.goto(`${BASE}/?debug=1`);
  await page.waitForSelector('[data-ref-row="S0-gate"] [data-box] img', { timeout: 15000 });
  await sleep(800);
  check('first run at 1440: the drawer is open', (await page.locator('[data-nav]').count()) === 1);
  const title = await page.locator('[data-scene-line="refs"] h2').innerText();
  const groups = await page.locator('[data-ref-group]').allInnerTexts();
  check('Board: "Step 1: Characters and places" first, groups Characters then Places; "Scene 0" and "S0-REF" never show', title === 'Step 1: Characters and places' && groups.join(',') === 'Characters,Places' && !(await page.locator('main').innerText()).match(/Scene 0|S0-REF/), `${title}; ${groups}`);
  let bx = await refBoxes();
  check('1440, drawer open: sheets 570 x 321 two per row, place 315 x 560', bx['S0-lead-wet'][2] === 570 && bx['S0-lead-wet'][3] === 321 && bx['S0-girl-back'][1] === bx['S0-lead-wet'][1] && bx['S0-gate'][2] === 315 && bx['S0-gate'][3] === 560, JSON.stringify(bx));
  const label = await page.locator('[data-ref-row="S0-girl-back"]').innerText();
  check('each ref is labelled by name and the scenes that use it', label.includes('The girl, from behind') && label.includes('Scene 1') && (await page.locator('[data-ref-row="S0-lead-wet"]').innerText()).includes('every scene'));
  const fullImg = await page.locator('[data-ref-row="S0-lead-wet"] img').first().getAttribute('src');
  check('refs load the full PNG on the Board (sharp at the large size)', /v001\.png$/.test(fullImg || ''), fullImg);
  const s1Line = await page.locator('[data-scene-line="S1"]').innerText();
  check('S1, nothing drawn: collapses to its title and "Waits for" with the three names and their state', (await page.locator('[data-scene-line="S1"]').getAttribute('data-gated')) === 'collapsed' && /Waits for:\s*Him, soaked \(to review\); The girl, from behind \(to review\); The gate, night \(to review\)/.test(s1Line.replace(/\n/g, ' ')) && (await page.locator('[data-cut-row^="S1-"]').count()) === 0, s1Line.replace(/\n/g, ' '));
  const navText = await page.locator('[data-nav]').innerText();
  check('drawer: project name, step 1 with its count and "Approve before scenes", step 2 Scenes locked, scenes gated', navText.startsWith('Fixture: characters and places') && /1\s*Characters and places\s*Approve before scenes\s*3/.test(navText) && (await page.locator('[data-nav-step="scenes"]').getAttribute('data-nav-locked')) === '1' && (await page.locator('[data-nav-section="S1"]').getAttribute('data-nav-gated')) === '1' && (await page.locator('[data-nav-step="scenes"]').getAttribute('title')) === 'Opens when step 1 is approved', navText.replace(/\n/g, ' | '));
  await shot('board-1440-drawer-open-dark');
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await shot('board-1440-gated-scenes-dark');
  await page.evaluate(() => window.scrollTo(0, 0));

  // drawer closed
  await setNav(false);
  bx = await refBoxes();
  check('1440, drawer closed: sheets 690 x 388 two per row, place 315 x 560', bx['S0-lead-wet'][2] === 690 && bx['S0-lead-wet'][3] === 388 && bx['S0-girl-back'][1] === bx['S0-lead-wet'][1] && bx['S0-gate'][2] === 315, JSON.stringify(bx));
  check('drawer closed: the project name shows in the top bar; remembered as closed', (await page.locator('[data-project-name]').innerText()) === 'Fixture: characters and places' && (await page.evaluate(() => localStorage.getItem('studio.nav'))) === '0');
  await shot('board-1440-drawer-closed-dark');

  // 1280
  await page.setViewportSize({ width: 1280, height: 720 });
  await sleep(600);
  bx = await refBoxes();
  check('1280, drawer closed: sheets 610 x 343 two per row', bx['S0-lead-wet'][2] === 610 && bx['S0-lead-wet'][3] === 343 && bx['S0-girl-back'][1] === bx['S0-lead-wet'][1], JSON.stringify(bx));
  await shot('board-1280-drawer-closed-dark');
  await setNav(true);
  bx = await refBoxes();
  check('1280, drawer open: sheets 720 x 405, one per row', bx['S0-lead-wet'][2] === 720 && bx['S0-lead-wet'][3] === 405 && bx['S0-girl-back'][1] > bx['S0-lead-wet'][1], JSON.stringify(bx));
  await shot('board-1280-drawer-open-dark');

  // ---------- Review on a ref ----------
  await page.setViewportSize({ width: 1440, height: 813 });
  await sleep(400);
  await key('4');
  await key('Home');
  await key('Enter', 700);
  const rv = () =>
    page.evaluate(() => {
      const r = document.querySelector('[data-stage] [data-box]')?.getBoundingClientRect();
      return { ref: document.querySelector('[data-review-ref]')?.dataset.reviewRef, n: document.querySelectorAll('[data-stage] figure').length, w: Math.round(r?.width || 0), h: Math.round(r?.height || 0), line: document.querySelector('[data-review-ref]')?.innerText.replace(/\n/g, ' ') };
    });
  let r = await rv();
  check('Review on a ref shows that ref alone: 1047 x 589 at 1440 x 813 (drawer open)', r.ref === 'S0-lead-wet' && r.n === 1 && near(r.w, 1047) && near(r.h, 589), JSON.stringify(r));
  check('Review cut line: the name, then "Character, every scene"', /Him, soaked\s*Character, every scene/.test(r.line || ''), r.line);
  const where = await page.locator('[data-where]').innerText();
  check('status line: the name replaces the cut id (Him, soaked  S0-lead-wet  to review)', /Him, soaked\s*S0-lead-wet\s*to review/.test(where.replace(/\n/g, ' ')), where.replace(/\n/g, ' '));
  await shot('review-ref-sheet-1440-dark');
  await setNav(false);
  r = await rv();
  check('Review: the same size with the drawer closed (the height is the limit)', near(r.w, 1047) && near(r.h, 589), JSON.stringify(r));
  await key('ArrowDown', 500);
  await key('ArrowDown', 500);
  r = await rv();
  check('Review: Down goes ref by ref; the place is 331 x 589', r.ref === 'S0-gate' && near(r.w, 331) && near(r.h, 589), JSON.stringify(r));
  await shot('review-ref-place-1440-dark');
  await page.setViewportSize({ width: 1280, height: 720 });
  await sleep(500);
  r = await rv();
  check('Review at 1280 x 720: the place is 279 x 496', near(r.w, 279) && near(r.h, 496), JSON.stringify(r));
  await key('k', 400);
  await key('k', 400);
  r = await rv();
  check('Review at 1280 x 720: a sheet is 882 x 496', r.ref === 'S0-lead-wet' && near(r.w, 882) && near(r.h, 496), JSON.stringify(r));
  await setNav(true);
  await key('t', 500);
  r = await rv();
  const sheetText = await page.locator('[data-text-sheet]').innerText();
  check('text sheet and drawer open at 1280: the sheet is 672 x 378; T shows Kind, Used in, the note, Versions', near(r.w, 672) && near(r.h, 378) && ['Kind', 'Character', 'Used in', 'every scene', 'Versions of S0-lead-wet'].every((x) => sheetText.includes(x)), `${JSON.stringify(r)}`);
  await shot('review-ref-1280-sheet-drawer-dark');
  await key('t', 300);
  await key('Escape', 500);
  await page.setViewportSize({ width: 1440, height: 813 });
  await sleep(500);

  // G finds a ref by name
  await key('g', 300);
  await page.keyboard.type('gate');
  await sleep(200);
  await key('Enter', 400);
  check('G: typing a ref name goes to that ref', (await page.evaluate(() => window.__studio.focused)) === 'S0-gate');

  // ---------- wait: refs_approved; approving opens the scene without moving the refs ----------
  const w1 = cli('wait', dir, '--timeout', '30');
  await sleep(800);
  check('wait blocks while no gated scene is open', w1.child.exitCode === null);
  const before = await refBoxes();
  await key('Home', 300);
  await key('a', 800);
  const w1r = await w1;
  check('approving "Him, soaked" opens S2: wait prints {"event":"refs_approved","scenes":["S2"]}', w1r.out.trim() === '{"event":"refs_approved","scenes":["S2"]}', w1r.out.trim());
  await until(async () => (await page.locator('[data-scene-line="S2"]').getAttribute('data-gated')) === '0');
  await until(async () => /open for drawing/.test((await msg()) || ''), 3000);
  check('the page says "Scene 2: The walk home is open for drawing" (green); S2 shows its empty slots', (await msg()) === 'Scene 2: The walk home is open for drawing' && (await page.locator('[data-cut-row^="S2-"]').count()) === 2, await msg());
  check('the refs above did not move when the scene opened', JSON.stringify(await refBoxes()) === JSON.stringify(before));
  const ws = JSON.parse(fs.readFileSync(path.join(dir, 'studio/.wait-state'), 'utf8'));
  check('.wait-state keeps open: ["S2"]', JSON.stringify(ws.open) === '["S2"]', JSON.stringify(ws));

  // S2 now draws; S1 still refused
  const s2 = await run('python3', [CODEX, '--jobs', jobs(S2, 'jobs-s2.json'), '--fake'], env);
  check('codex_image: S2 jobs run once S2 is open (exit 0)', s2.code === 0, s2.out.trim().split('\n').pop());
  const force = await run('python3', [CODEX, '--jobs', jobs(['S1-02'], 'jobs-s1-force.json'), '--fake', '--force'], env);
  check('--force ignores the gate and says so', force.code === 0 && /gate ignored \(--force\): S1 waits for: The girl, from behind, The gate, night/.test(force.out), force.out.split('\n').find((l) => l.includes('gate')));
  await until(async () => (await page.locator('[data-scene-line="S1"]').getAttribute('data-gated')) === '1', 8000);
  check('a gated scene that has a picture shows in full with its "Waits for" line', (await page.locator('[data-scene-line="S1"]').getAttribute('data-gated')) === '1' && (await page.locator('[data-cut-row^="S1-"]').count()) === 3);
  const cs = await cli('status', dir);
  check('cli status adds the refs and the gated scenes', /refs 1 of 3 approved; gated: S1 \(waits for The girl, from behind, The gate, night\)/.test(cs.out), cs.out.trim());

  const w2 = cli('wait', dir, '--timeout', '30');
  await sleep(500);
  await approveApi(['S0-girl-back', 'S0-gate']);
  const w2r = await w2;
  check('approving the other two opens S1: {"event":"refs_approved","scenes":["S1"]}', w2r.out.trim() === '{"event":"refs_approved","scenes":["S1"]}', w2r.out.trim());
  await until(async () => (await page.locator('[data-nav-section="refs"]').getAttribute('data-nav-done')) === '1');
  const nav2 = await page.locator('[data-nav]').innerText();
  check('drawer: step 1 done (check, no sub-line), step 2 unlocked', !nav2.includes('Approve before scenes') && (await page.locator('[data-nav-step="scenes"]').getAttribute('data-nav-locked')) === '0', nav2.replace(/\n/g, ' | '));

  // the gate closes again: an approval undone
  const w3 = cli('wait', dir, '--timeout', '3');
  await approveApi(['S0-gate'], 'cleared');
  const w3r = await w3;
  await until(async () => /waits again/.test((await msg()) || ''));
  check('an approval undone closes S1 again: the page says so (amber); wait reports nothing new', /^Scene 1: The gate waits again: The gate, night \(to review\)$/.test((await msg()) || '') && w3r.out.trim() === '{"event":"timeout"}', `${await msg()} / ${w3r.out.trim()}`);
  const ws3 = JSON.parse(fs.readFileSync(path.join(dir, 'studio/.wait-state'), 'utf8'));
  check('.wait-state drops S1 when it closes again', JSON.stringify(ws3.open) === '["S2"]', JSON.stringify(ws3.open));
  const w4 = cli('wait', dir, '--timeout', '30');
  await sleep(400);
  await approveApi(['S0-gate']);
  const w4r = await w4;
  check('its next opening reports again', w4r.out.trim() === '{"event":"refs_approved","scenes":["S1"]}', w4r.out.trim());

  // the scenes drawn: they look as before
  await put(S1.filter((f) => f !== 'S1-02'));
  await until(async () => (await state()).counts.drawn === 11, 15000);
  await setNav(true);
  await key('4', 400);
  await page.evaluate(() => window.scrollTo(0, 0));
  await sleep(500);
  const tile = await sceneTile();
  check('scene tiles at 1440 with the drawer open: 7 columns, 154 x 274', near(tile?.w, 154) && near(tile?.h, 274), JSON.stringify(tile));
  await shot('board-1440-drawer-open-dark-scenes');
  await page.evaluate(() => window.scrollTo(0, 1200));
  await shot('board-1440-drawer-open-dark-scenes-scrolled');
  await setNav(false);
  const tile2 = await sceneTile();
  check('drawer closed: 8 columns, 164 x 291 (as today)', near(tile2?.w, 164) && near(tile2?.h, 291), JSON.stringify(tile2));
  await setNav(true);
  // drawer click: a scene
  await page.locator('[data-nav-section="S2"]').click();
  await sleep(500);
  check('drawer click on a scene focuses its first frame to review', (await page.evaluate(() => window.__studio.focused)) === 'S2-01');

  // light look
  await page.evaluate(() => window.scrollTo(0, 0));
  await page.locator('[data-menu]').click();
  await page.getByRole('menuitem', { name: 'Light look' }).click();
  await sleep(400);
  await shot('board-1440-drawer-open-light');
  await key('Enter', 600);
  await key('Home', 600);
  await shot('review-ref-sheet-1440-light');
  await key('Escape', 400);
  await page.locator('[data-menu]').click();
  await page.getByRole('menuitem', { name: 'Light look' }).click();
  await sleep(300);
  await key('Escape', 200);

  // ---------- one project: two boards of one project, then another project ----------
  const sib = path.join(root, 'board-b');
  fs.mkdirSync(path.join(sib, 'frames'), { recursive: true });
  const sibCuts = [['S1-01', 'Lead build options'], ['S2-01', 'Girl options'], ['S3-01', 'Gate options']].map(([cid, scene]) => ({ id: cid, scene, secs: 1, panels: [{ img: `frames/${cid}.png` }] }));
  fs.writeFileSync(path.join(sib, 'konte.json'), JSON.stringify({ title: 'Fixture: characters and places: character options', aspect: '9:16', cuts: sibCuts }));
  const { id: idSib } = await api('POST', '/api/boards', { path: sib });
  await api('POST', '/api/boards/current', { id });
  const two = await api('GET', '/api/boards');
  check('two boards under one folder: one project, named by the title the boards share, both listed', two.boards.length === 2 && two.project.name === 'Fixture: characters and places', JSON.stringify(two.project));
  await until(async () => (await page.locator('[data-nav-board]').count()) === 2, 8000);
  check('the drawer shows a "Boards" group with both', (await page.locator('[data-nav-board]').count()) === 2);

  // ---------- the drawer's hierarchy (docs/plans/studio-drawer-hierarchy-brief.md) ----------
  const look = () =>
    page.evaluate(() => {
      const q = (s) => document.querySelector(s);
      const h = q('[data-nav-heading]');
      const hs = h && getComputedStyle(h);
      const cur = q('[data-nav-current="1"]');
      const bar = cur && getComputedStyle(cur, '::before');
      const group = q('[data-nav-children="board"]');
      const scenes = q('[data-nav-children="scenes"]');
      const xOf = (s) => Math.round(q(s)?.getBoundingClientRect().left ?? -1);
      return {
        heading: h ? { text: h.innerText, size: hs.fontSize, upper: hs.textTransform, button: h.closest('button') != null } : null,
        boards: [...document.querySelectorAll('[data-nav-board]')].map((e) => [e.getAttribute('data-nav-current'), e.innerText.split('\n')[0]]),
        curFill: cur && getComputedStyle(cur).backgroundColor,
        bar: bar ? [bar.width, bar.backgroundColor] : null,
        guide: group ? [getComputedStyle(group).borderLeftWidth, xOf('[data-nav-children="board"]')] : null,
        stepsInBoard: !!group?.querySelector('[data-nav-step="scenes"]'),
        scenesGuide: scenes ? [getComputedStyle(scenes).borderLeftWidth, xOf('[data-nav-children="scenes"]')] : null,
        sceneRows: scenes ? [...scenes.querySelectorAll('[data-nav-section]')].map((e) => e.innerText.split('\n')[0]) : [],
        chevrons: document.querySelectorAll('[data-nav-chevron]').length,
        sectionFill: q('[data-nav-section="refs"]') && getComputedStyle(q('[data-nav-section="refs"]')).backgroundColor,
        stepNo: q('[data-nav-step="scenes"]')?.innerText.trim().split(/\s+/)[0],
        scroll: document.querySelector('[data-nav] nav').scrollWidth > document.querySelector('[data-nav] nav').clientWidth,
      };
    });
  await page.evaluate(() => window.scrollTo(0, 0));
  await key('Home', 400);
  let L = await look();
  check('drawer heading "Boards": 11 px uppercase, not a button', L.heading?.text.toUpperCase() === 'BOARDS' && L.heading.size === '11px' && L.heading.upper === 'uppercase' && !L.heading.button, JSON.stringify(L.heading));
  check('board rows: the open board first, the other shows "Character options" (project prefix dropped, capitalised)', JSON.stringify(L.boards) === JSON.stringify([['1', 'Fixture: characters and places'], ['0', 'Character options']]), JSON.stringify(L.boards));
  check('the open board row: accent fill and a 2 px bar on the left', !!L.curFill && L.curFill !== 'rgba(0, 0, 0, 0)' && L.bar?.[0] === '2px', JSON.stringify([L.curFill, L.bar]));
  check('the steps sit under the open board on a 1 px guide line; scenes under "Scenes" on a second guide line further in', L.stepsInBoard && L.guide?.[0] === '1px' && L.scenesGuide?.[0] === '1px' && L.scenesGuide[1] > L.guide[1] && L.sceneRows.join(',') === 'Scene 1: The gate,Scene 2: The walk home', JSON.stringify([L.guide, L.scenesGuide, L.sceneRows]));
  check('the focused section row (step 1) is lighter than the open board row; no sideways scroll', !!L.sectionFill && L.sectionFill !== L.curFill && !L.scroll, JSON.stringify([L.sectionFill, L.curFill]));
  check('parent rows carry a chevron: two boards and "Scenes"', L.chevrons === 3, String(L.chevrons));
  await shot('drawer-1440-refs-dark');
  await page.locator('[data-nav-step="scenes"]').click();
  await sleep(300);
  check('"Scenes" collapses its scenes and opens them again', (await page.locator('[data-nav-children="scenes"]').count()) === 0 && (await page.locator('[data-nav-step="scenes"]').getAttribute('aria-expanded')) === 'false');
  await page.locator('[data-nav-step="scenes"]').click();
  await sleep(300);
  check('"Scenes" open again (remembered per viewer)', (await page.locator('[data-nav-children="scenes"]').count()) === 1 && !(await page.evaluate(() => localStorage.getItem('studio.nav.closed'))).includes('scenes:'));
  await page.locator(`[data-nav-board="${id}"]`).click();
  await sleep(300);
  check('the open board row collapses its steps', (await page.locator('[data-nav-children="board"]').count()) === 0);
  await page.locator(`[data-nav-board="${id}"]`).click();
  await sleep(300);
  const lightOn = async () => {
    // "Light look" is one toggle row in the menu
    await page.locator('[data-menu]').click();
    await page.getByRole('menuitem', { name: 'Light look' }).click();
    await sleep(400);
    await key('Escape', 200);
  };
  await lightOn();
  await shot('drawer-1440-refs-light');
  // the board with no refs: its scenes still sit under a "Scenes" parent row, with no step number
  await page.locator(`[data-nav-board="${idSib}"]`).click();
  await until(async () => (await page.locator(`[data-nav-board="${idSib}"]`).getAttribute('data-nav-current')) === '1', 8000);
  await sleep(600);
  L = await look();
  check('board without refs: "Scenes" (no step number) under the board, its three scenes nested on a guide line', L.stepsInBoard && L.stepNo === 'Scenes' && L.sceneRows.join(',') === 'Lead build options,Girl options,Gate options' && L.scenesGuide?.[0] === '1px' && JSON.stringify(L.boards) === JSON.stringify([['0', 'Fixture: characters and places'], ['1', 'Character options']]), JSON.stringify([L.stepNo, L.sceneRows, L.boards]));
  await shot('drawer-1440-norefs-light');
  await lightOn();
  await shot('drawer-1440-norefs-dark');
  await page.locator(`[data-nav-board="${id}"]`).click();
  await until(async () => (await page.locator(`[data-nav-board="${id}"]`).getAttribute('data-nav-current')) === '1', 8000);
  const other = copyBoard('loop', { tag: 'refs-other' });
  const open = await cli('open', other.dir, '--port', String(PORT));
  check('cli open prints the URL', open.code === 0 && open.out.trim() === `http://127.0.0.1:${PORT}/`, open.out.trim() || open.err);
  const followed = await until(async () => (await page.locator('[data-nav-project]').innerText()) === 'Fixture: agent loop (loop, 10 slots)', 9000);
  const nav3 = await page.locator('[data-nav]').innerText();
  check('the page follows to the new project and shows nothing of the old one', !!followed && !nav3.includes('characters and places') && !nav3.includes('Character options') && (await page.locator('[data-board-switcher], [data-elsewhere], [data-show-test]').count()) === 0, nav3.split('\n')[0]);
  const dead = await cli('open', other.dir, '--port', '4799');
  check('cli open with no Studio: "Studio is not running", exit 1', dead.code === 1 && /Studio is not running/.test(dead.err), dead.err.trim());
  check('no page errors', errors.length === 0, errors.join(' | '));
} finally {
  await b.close();
  await srv.stop();
}

fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-refs.json'), JSON.stringify({ results }, null, 1));
const failed = results.filter((x) => !x.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
