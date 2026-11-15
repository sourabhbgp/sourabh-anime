#!/usr/bin/env node
// Server memory with a fixture board: RSS before, during and after the ingest of every frame.
//   STUDIO_TMP=<scratch> node studio/tools/rss.mjs totli|intro-opening
import { api, copyBoard, startServer } from './testenv.mjs';
import { sleep } from './lib.mjs';
const name = process.argv[2] || 'totli';
const { root, dir } = copyBoard(name, { withFrames: true, tag: `rss-${name}` });
const srv = await startServer(root);
const idle = srv.rss();
const t0 = Date.now();
const { id } = await api('POST', '/api/boards', { path: dir });
let peak = 0, done = 0;
for (;;) {
  peak = Math.max(peak, srv.rss());
  const b = await api('GET', `/api/boards/${id}`);
  const n = Object.values(b.frames).filter((f) => f.v).length;
  if (n === done && n > 0 && Date.now() - t0 > 3000) break;
  done = n;
  await sleep(300);
}
const ingestMs = Date.now() - t0;
await sleep(5000);
const after = srv.rss();
console.log(JSON.stringify({ board: name, frames: done, idleMB: +(idle / 1e6).toFixed(0), peakMB: +(peak / 1e6).toFixed(0), settledMB: +(after / 1e6).toFixed(0), ingestMs }));
await srv.stop();
