#!/usr/bin/env node
// Builds the three fixture boards in studio/fixtures/ (pictures are git-ignored). Never writes into projects/.
//   synth/board          made up: 40 cuts, 100 slots, frames/ empty; a picture pool in synth/pool/
//   totli/board          reel 8's real konte.json (72 cuts, 135 slots, 133 files) with placeholder pictures
//   intro-opening/board  a COPY of projects/youtube-01-intro/board-opening (cuts.json + top-level frames),
//                        converted with cuts-to-konte.mjs
//   node studio/tools/make-fixtures.mjs [synth|totli|intro]...
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { makePicture } from './lib.mjs';

const STUDIO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const REPO = path.resolve(STUDIO, '..');
const FX = path.join(STUDIO, 'fixtures');
const want = process.argv.slice(2).length ? process.argv.slice(2) : ['synth', 'totli', 'intro'];
const fresh = (d) => {
  fs.rmSync(d, { recursive: true, force: true });
  fs.mkdirSync(d, { recursive: true });
};

async function pool(ids, dir, size, opts) {
  fs.mkdirSync(dir, { recursive: true });
  for (let i = 0; i < ids.length; i += 8) {
    await Promise.all(ids.slice(i, i + 8).map(async (id) => fs.writeFileSync(path.join(dir, `${id}.png`), await makePicture(id, 1, size, opts))));
  }
}

if (want.includes('synth')) {
  const board = path.join(FX, 'synth', 'board');
  fresh(path.join(FX, 'synth'));
  fs.mkdirSync(path.join(board, 'frames'), { recursive: true });
  const cuts = [];
  let t = 0;
  for (let s = 1; s <= 4; s++) {
    for (let c = 1; c <= 10; c++) {
      const id = `S${s}-${String(c).padStart(2, '0')}`;
      const n = c % 2 ? 3 : 2; // 20 cuts of 3 + 20 cuts of 2 = 100 slots
      const secs = 1 + ((s * 7 + c * 3) % 10) / 4;
      cuts.push({
        id,
        scene: `Scene ${s}`,
        t: Math.round(t * 100) / 100,
        secs,
        shot: ['wide', 'medium', 'close', 'two-shot'][(s + c) % 4],
        panels: Array.from({ length: n }, (_, i) => ({ img: `frames/${id}${'abc'[i]}.png`, note: `picture ${i + 1} of ${id}` })),
        action: `Made-up action for ${id}.`,
        camera: c % 3 ? 'Fixed.' : 'Slow push in.',
        dialogue: c % 2 ? [`MUMMY (calm): line for ${id}`] : [],
        sound: 'Room tone.',
      });
      t += secs;
    }
  }
  fs.writeFileSync(path.join(board, 'konte.json'), JSON.stringify({ title: 'Fixture: made-up board (40 cuts, 100 slots)', aspect: '9:16', cuts }, null, 1) + '\n');
  const ids = cuts.flatMap((c) => c.panels.map((p) => p.img.slice(7, -4)));
  await pool(ids, path.join(FX, 'synth', 'pool'), [720, 1280]);
  console.log(`synth: ${cuts.length} cuts, ${ids.length} slots, pool ready`);
}

if (want.includes('totli')) {
  const board = path.join(FX, 'totli', 'board');
  fresh(path.join(FX, 'totli'));
  const k = JSON.parse(fs.readFileSync(path.join(REPO, 'projects/everyday-ai-totli-zabaan-hi/board/konte.json'), 'utf8'));
  // Reel 8 names most pictures ekonte/<id>.png (an older folder). In this COPY they become frames/<id>.png,
  // the contract's slot; first check no id sits under both folders.
  const byBase = new Map();
  for (const c of k.cuts) for (const p of c.panels) {
    const [dirName, base] = p.img.split('/');
    if (byBase.has(base) && byBase.get(base) !== dirName) throw new Error(`${base} is under both ${byBase.get(base)}/ and ${dirName}/`);
    byBase.set(base, dirName);
    p.img = `frames/${base}`;
  }
  fs.mkdirSync(path.join(board, 'frames'), { recursive: true });
  fs.writeFileSync(path.join(board, 'konte.json'), JSON.stringify(k, null, 1) + '\n');
  const ids = [...byBase.keys()].map((b) => b.slice(0, -4));
  await pool(ids, path.join(board, 'frames'), [720, 1280], { noise: false });
  console.log(`totli: ${k.cuts.length} cuts, ${k.cuts.reduce((n, c) => n + c.panels.length, 0)} slots, ${ids.length} placeholder files`);
}

if (want.includes('intro')) {
  const src = path.join(REPO, 'projects/youtube-01-intro/board-opening');
  const board = path.join(FX, 'intro-opening', 'board');
  fresh(path.join(FX, 'intro-opening'));
  fs.mkdirSync(path.join(board, 'frames'), { recursive: true });
  fs.copyFileSync(path.join(src, 'cuts.json'), path.join(board, 'cuts.json'));
  let n = 0;
  for (const f of fs.readdirSync(path.join(src, 'frames'))) {
    const p = path.join(src, 'frames', f);
    if (f.endsWith('.png') && !f.startsWith('.') && fs.statSync(p).isFile()) {
      fs.copyFileSync(p, path.join(board, 'frames', f));
      n++;
    }
  }
  execFileSync(process.execPath, [path.join(STUDIO, 'tools/cuts-to-konte.mjs'), board], { stdio: 'inherit' });
  console.log(`intro: copied ${n} top-level frames (subfolders left out)`);
}
