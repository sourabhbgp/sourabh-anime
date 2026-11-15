#!/usr/bin/env node
// Ingest test, no browser. For each write mode (atomic, cp, chunks): burst 20 frames in 2 s, then
// redraw 5. Checks: exactly one version per picture, every stored version decodes and matches its
// hash, no broken picture, time from "write finished" to the page message under 2 s.
//   STUDIO_TMP=<scratch> node studio/tools/test-ingest.mjs
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import sharp from 'sharp';
import { burst } from './burst.mjs';
import { redraw } from './redraw.mjs';
import { api, check, copyBoard, listen, readEvents, results, startServer } from './testenv.mjs';
import { sleep } from './lib.mjs';

async function waitFor(fn, ms = 8000) {
  const t0 = Date.now();
  while (!fn()) {
    if (Date.now() - t0 > ms) return false;
    await sleep(25);
  }
  return true;
}

for (const mode of ['atomic', 'cp', 'chunks', 'stall']) {
  console.log(`\n== mode ${mode}`);
  const { root, dir, pool } = copyBoard('synth', { tag: `ingest-${mode}` });
  const srv = await startServer(root);
  const { id } = await api('POST', '/api/boards', { path: dir });
  const seen = new Map(); // "frame:v" -> arrival ms
  const stop = listen(id, 0, (ev, data, _id, at) => {
    if (ev !== 'frames') return;
    for (const [f, s] of Object.entries(data.frames)) if (s.v && !seen.has(`${f}:${s.v}`)) seen.set(`${f}:${s.v}`, at);
  });
  await sleep(200);

  const recs = await burst({ board: dir, n: 20, secs: 2, mode, pool });
  await waitFor(() => recs.every((r) => seen.has(`${r.frame}:1`)));
  const lat = recs.map((r) => (seen.get(`${r.frame}:1`) ?? Infinity) - r.done);
  check(`${mode}: burst 20 in 2 s, all 20 reach the page`, recs.every((r) => seen.has(`${r.frame}:1`)), `${[...seen.keys()].length} seen`);
  check(`${mode}: each under 2 s after its write finished`, Math.max(...lat) < 2000, `max ${Math.max(...lat)} ms, median ${lat.sort((a, b) => a - b)[10]} ms`);

  const rd = await redraw({ board: dir, k: 5, mode, note: 'eyes only, pasted back' });
  await waitFor(() => rd.every((r) => seen.has(`${r.frame}:2`)));
  const rlat = rd.map((r) => (seen.get(`${r.frame}:2`) ?? Infinity) - r.done);
  check(`${mode}: redraw 5, each a new version`, rd.every((r) => seen.has(`${r.frame}:2`)), `max ${Math.max(...rlat)} ms`);
  await sleep(800); // let any late duplicate show up

  const ev = readEvents(dir).filter((e) => e.type === 'version');
  const keys = ev.map((e) => `${e.frame}:${e.v}`);
  check(`${mode}: exactly 25 versions in events.jsonl, no duplicate`, ev.length === 25 && new Set(keys).size === 25, `${ev.length} lines`);
  let bad = 0;
  for (const e of ev) {
    const f = path.join(dir, 'studio', 'versions', e.frame, `v${String(e.v).padStart(3, '0')}.png`);
    const buf = fs.readFileSync(f);
    const sha = crypto.createHash('sha256').update(buf).digest('hex');
    try {
      await sharp(buf, { failOn: 'truncated' }).raw().toBuffer();
    } catch {
      bad++;
      continue;
    }
    if (sha !== e.sha) bad++;
  }
  check(`${mode}: every stored version decodes and matches its hash`, bad === 0, `${bad} bad`);
  const withNote = ev.filter((e) => e.v === 2 && e.note === 'eyes only, pasted back' && e.by === 'fixer').length;
  check(`${mode}: sidecar note read with the redraw and deleted`, withNote === 5 && !fs.readdirSync(path.join(dir, 'frames')).some((f) => f.endsWith('.json')), `${withNote} of 5`);
  // The page's picture URLs: the thumbnail is WebP (from the dot folder .cache), the full version PNG.
  const f0 = recs[0].frame;
  const th = await fetch(`http://127.0.0.1:${process.env.STUDIO_TEST_PORT || 4757}/media/${id}/${f0}/v001.webp`);
  const full = await fetch(`http://127.0.0.1:${process.env.STUDIO_TEST_PORT || 4757}/media/${id}/${f0}/v001.png`);
  const tb = Buffer.from(await th.arrayBuffer());
  check(
    `${mode}: thumbnail URL returns image/webp, full URL image/png, cached forever`,
    th.status === 200 && th.headers.get('content-type') === 'image/webp' && tb.subarray(8, 12).toString() === 'WEBP' && full.status === 200 && full.headers.get('content-type') === 'image/png' && /immutable/.test(th.headers.get('cache-control')),
    `${th.status} ${th.headers.get('content-type')}, ${full.status} ${full.headers.get('content-type')}`,
  );
  const health = await api('GET', '/api/health');
  const st = health.ingest[id];
  console.log(`      ${mode}: ingest retries ${st.retries}, half files refused ${st.badDecode}, gave up ${st.gaveUp}`);
  if (mode === 'stall') check('stall: the half-written file was read, refused and retried (never shown)', st.badDecode > 0 && st.gaveUp === 0, `${st.badDecode} refused`);
  stop();
  await srv.stop();
  fs.rmSync(root, { recursive: true, force: true });
}

const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
