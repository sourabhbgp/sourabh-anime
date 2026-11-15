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
  await sleep(500);
  fs.mkdirSync(path.join(STUDIO, 'fixtures/shots'), { recursive: true });
  await b.page.screenshot({ path: path.join(STUDIO, 'fixtures/shots', `${arg('out', `look-${name}`)}.png`) });
  // --cuts S1-01,S1-02: one shot per cut card
  for (const c of (arg('cuts') || '').split(',').filter(Boolean)) {
    await b.page.evaluate((id) => {
      const el = document.getElementById(`cut-${id}`);
      const top = document.getElementById('sticky').getBoundingClientRect().bottom;
      window.scrollTo(0, window.scrollY + el.getBoundingClientRect().top - top - 8);
    }, c);
    await sleep(500);
    await b.page.screenshot({ path: path.join(STUDIO, 'fixtures/shots', `${arg('out', `look-${name}`)}-${c}.png`) });
  }
} finally {
  await b.close();
  await srv.stop();
}
