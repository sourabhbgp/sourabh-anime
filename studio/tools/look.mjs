#!/usr/bin/env node
// Opens a fixture board (a COPY) on the test server and takes screenshots. For eyeballing the page.
//   STUDIO_TMP=<scratch> node studio/tools/look.mjs intro-opening [--scroll 1200] [--out name]
import fs from 'node:fs';
import path from 'node:path';
import { api, BASE, copyBoard, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { arg, sleep } from './lib.mjs';

const name = process.argv[2] || 'intro-opening';
const { root, dir } = copyBoard(name, { withFrames: true, tag: `look-${name}` });
const srv = await startServer(root);
const { id } = await api('POST', '/api/boards', { path: dir });
// wait until the startup ingest has settled, so the page opens on the whole board
for (let last = -1, same = 0; same < 4; ) {
  const n = Object.values((await api('GET', `/api/boards/${id}`)).frames).filter((f) => f.v).length;
  same = n === last ? same + 1 : 0;
  last = n;
  await sleep(400);
}
const b = await openBrowser({ port: 9412 });
try {
  b.page.on('pageerror', (e) => console.log('PAGEERROR', e.message));
  b.page.on('console', (m) => m.type() === 'error' && console.log('CONSOLE', m.text()));
  await b.page.goto(`${BASE}/?debug=1${arg('theme') ? `&theme=${arg('theme')}` : ''}`);
  await b.page.waitForSelector('[data-box]', { timeout: 8000 }).catch(async () => console.log(await b.page.evaluate(() => document.body.innerText.slice(0, 500))));
  await sleep(2500);
  const n = await b.page.evaluate(() => ({ rows: document.querySelectorAll('[data-cut-row]').length, boxes: document.querySelectorAll('[data-box]').length, imgs: [...document.querySelectorAll('[data-box] img')].filter((i) => i.complete && i.naturalWidth).length }));
  console.log(id, n, 'rss', Math.round(srv.rss() / 1e6), 'MB');
  await b.page.evaluate((y) => window.scrollTo(0, y), Number(arg('scroll', 0)));
  // --keys "4,Enter,t": keys pressed before the shot (comma separated, Playwright names)
  for (const k of (arg('keys') || '').split(',').filter(Boolean)) {
    await b.page.keyboard.press(k);
    await sleep(350);
  }
  await sleep(500);
  fs.mkdirSync(path.join(STUDIO, 'fixtures/shots'), { recursive: true });
  await b.page.screenshot({ path: path.join(STUDIO, 'fixtures/shots', `${arg('out', `look-${name}`)}.png`) });
  // --cuts S1-01,S1-02: one shot per cut card
  for (const c of (arg('cuts') || '').split(',').filter(Boolean)) {
    await b.page.evaluate((id) => {
      const el = document.getElementById(`cut-${id}`);
      const top = document.querySelector('header').getBoundingClientRect().bottom;
      window.scrollTo(0, window.scrollY + el.getBoundingClientRect().top - top - 8);
    }, c);
    await sleep(500);
    await b.page.screenshot({ path: path.join(STUDIO, 'fixtures/shots', `${arg('out', `look-${name}`)}-${c}.png`) });
  }
} finally {
  await b.close();
  await srv.stop();
}
