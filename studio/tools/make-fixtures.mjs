#!/usr/bin/env node
// Builds the three fixture boards in studio/fixtures/ (pictures are git-ignored). Never writes into projects/.
//   synth/board          made up: 40 cuts, 100 slots, frames/ empty; a picture pool in synth/pool/
//   totli/board          reel 8's real konte.json (72 cuts, 135 slots, 133 files), unchanged, placeholder pictures
//   do-thaliyan/board    Do Thaliyan scene 1 (42 cuts, 105 panels): konte.json from its branch + a copy of frames-ek/
//   intro-opening/board  a COPY of projects/youtube-01-intro/board-opening (cuts.json + top-level frames),
//                        converted with cuts-to-konte.mjs
//   loop/board, fixer/board   10 slots each (6 cuts), frames/ empty: the agent loop (phase 4); only when named
//   refs/board           characters and places: 3 real refs (2 sheets, 1 place) + 2 scenes, gated; only when named
//   node studio/tools/make-fixtures.mjs [synth|totli|intro|dothaliyan|big|loop|fixer|refs]...
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { makePicture } from './lib.mjs';

const STUDIO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const REPO = path.resolve(STUDIO, '..');
const FX = path.join(STUDIO, 'fixtures');
const want = process.argv.slice(2).length ? process.argv.slice(2) : ['synth', 'totli', 'intro', 'dothaliyan'];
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

// The agent loop (phase 4): 10 slots, drawn by `codex_image.py --fake`. loop/ for test-phase4, fixer/ for the
// real-agent check (an agent in a herdr pane fixes its rejects).
for (const name of ['loop', 'fixer']) {
  if (!want.includes(name)) continue;
  const board = path.join(FX, name, 'board');
  fresh(path.join(FX, name));
  fs.mkdirSync(path.join(board, 'frames'), { recursive: true });
  const shape = [2, 1, 2, 2, 1, 2]; // 6 cuts, 10 slots
  const cuts = shape.map((n, i) => {
    const id = `S1-${String(i + 1).padStart(2, '0')}`;
    return {
      id,
      scene: 'Scene 1',
      secs: 2,
      shot: ['wide', 'medium', 'close'][i % 3],
      panels: Array.from({ length: n }, (_, k) => ({ img: `frames/${id}${n > 1 ? 'ab'[k] : ''}.png`, note: `picture ${k + 1} of ${id}` })),
      action: `Made-up action for ${id}: Mummy at the kitchen window, evening light.`,
      camera: 'Fixed.',
      dialogue: [],
      sound: 'Room tone.',
    };
  });
  fs.writeFileSync(path.join(board, 'konte.json'), JSON.stringify({ title: `Fixture: agent loop (${name}, 10 slots)`, aspect: '9:16', cuts }, null, 1) + '\n');
  console.log(`${name}: ${cuts.length} cuts, 10 slots`);
}

// Characters and places (studio-cast-places-ux.md): a refs cut with two 16:9 character sheets and one 9:16 place
// (the real Scene 1 refs from docs/plans/cast-places/), then two scenes. S1 is gated by "The girl, from behind" and
// "The gate, night" (scenes ["S1"]) and by "Him, soaked" (no scenes: every scene); S2 only by "Him, soaked".
// frames/ empty; the pool has the 3 real refs and placeholder scene pictures. Only when named.
if (want.includes('refs')) {
  const root = path.join(FX, 'refs');
  const board = path.join(root, 'board');
  fresh(root);
  fs.mkdirSync(path.join(board, 'frames'), { recursive: true });
  const poolDir = path.join(root, 'pool');
  fs.mkdirSync(poolDir, { recursive: true });
  for (const f of ['S0-lead-wet', 'S0-girl-back', 'S0-gate']) fs.copyFileSync(path.join(REPO, 'docs/plans/cast-places', `${f}.png`), path.join(poolDir, `${f}.png`));
  const refs = {
    id: 'S0-REF',
    refs: true,
    secs: 0,
    panels: [
      { img: 'frames/S0-lead-wet.png', name: 'Him, soaked', kind: 'character', aspect: '16:9', note: 'The lead in the rain: wet hair, ringer tee soaked, a close-up and two standing views.' },
      { img: 'frames/S0-girl-back.png', name: 'The girl, from behind', kind: 'character', aspect: '16:9', scenes: ['S1'], note: 'Seen only from behind: hair, dupatta, bag.' },
      { img: 'frames/S0-gate.png', name: 'The gate, night', kind: 'place', aspect: '9:16', scenes: ['S1'], note: 'Her building gate at night, one street lamp, wet road.' },
    ],
  };
  const scene = (s, shape, name) =>
    shape.map((n, i) => {
      const id = `S${s}-${String(i + 1).padStart(2, '0')}`;
      return { id, scene: name, secs: 2, shot: 'medium', panels: Array.from({ length: n }, (_, k) => ({ img: `frames/${id}${n > 1 ? 'ab'[k] : ''}.png`, note: `picture ${k + 1} of ${id}` })), action: `Made-up action for ${id}.`, camera: 'Fixed.', dialogue: [], sound: '' };
    });
  const cuts = [refs, ...scene(1, [2, 1, 2], 'Scene 1: The gate'), ...scene(2, [1, 2], 'Scene 2: The walk home')];
  fs.writeFileSync(path.join(board, 'konte.json'), JSON.stringify({ title: 'Fixture: characters and places', aspect: '9:16', cuts }, null, 1) + '\n');
  const ids = cuts.slice(1).flatMap((c) => c.panels.map((p) => p.img.slice(7, -4)));
  await pool(ids, poolDir, [720, 1280]);
  console.log(`refs: 3 refs, ${cuts.length - 1} cuts, ${ids.length} scene slots, pool ready`);
}

if (want.includes('big')) {
  // A big made-up board for the scale test: 400 cuts, 1 to 4 pictures each, 1000 slots, 9:16.
  const board = path.join(FX, 'big', 'board');
  fresh(path.join(FX, 'big'));
  fs.mkdirSync(path.join(board, 'frames'), { recursive: true });
  const cuts = [];
  let t = 0;
  let slots = 0;
  for (let i = 0; slots < 1000; i++) {
    const sc = Math.floor(i / 40) + 1;
    const id = `S${sc}-${String((i % 40) + 1).padStart(2, '0')}`;
    const n = Math.min([1, 2, 3, 4, 2, 3][i % 6], 1000 - slots);
    slots += n;
    cuts.push({ id, scene: `Scene ${sc}`, t, secs: 2, shot: 'medium', panels: Array.from({ length: n }, (_, k) => ({ img: `frames/${id}${'abcd'[k]}.png`, note: `picture ${k + 1} of ${id}` })), action: `Made-up action for ${id}.`, camera: 'Fixed.', dialogue: i % 3 ? [] : [`MUMMY: line ${id}`], sound: '' });
    t += 2;
  }
  fs.writeFileSync(path.join(board, 'konte.json'), JSON.stringify({ title: 'Fixture: big board (400 cuts, 1000 slots)', aspect: '9:16', cuts }, null, 1) + '\n');
  const ids = cuts.flatMap((c) => c.panels.map((p) => p.img.slice(7, -4)));
  await pool(ids, path.join(FX, 'big', 'pool'), [720, 1280], { noise: false });
  console.log(`big: ${cuts.length} cuts, ${ids.length} slots, pool ready`);
}

if (want.includes('totli')) {
  const board = path.join(FX, 'totli', 'board');
  fresh(path.join(FX, 'totli'));
  fs.mkdirSync(board, { recursive: true });
  // Reel 8's real konte.json, unchanged: most pictures are named ekonte/<id>.png, two frames/<id>.png.
  const k = JSON.parse(fs.readFileSync(path.join(REPO, 'projects/everyday-ai-totli-zabaan-hi/board/konte.json'), 'utf8'));
  fs.writeFileSync(path.join(board, 'konte.json'), JSON.stringify(k, null, 1) + '\n');
  const files = [...new Set(k.cuts.flatMap((c) => c.panels.map((p) => p.img)))];
  for (const f of files) fs.mkdirSync(path.join(board, path.dirname(f)), { recursive: true });
  for (let i = 0; i < files.length; i += 8) {
    await Promise.all(files.slice(i, i + 8).map(async (f) => fs.writeFileSync(path.join(board, f), await makePicture(path.basename(f, '.png'), 1, [720, 1280], { noise: false }))));
  }
  console.log(`totli: ${k.cuts.length} cuts, ${k.cuts.reduce((n, c) => n + c.panels.length, 0)} slots, ${files.length} placeholder files`);
}

if (want.includes('dothaliyan')) {
  // Do Thaliyan scene 1 (the e-konte look reference): konte.json from its branch, frames-ek/ copied from the
  // local project folder, the short story beside it. Nothing is written in projects/.
  const root = path.join(FX, 'do-thaliyan');
  const board = path.join(root, 'board');
  fresh(root);
  fs.mkdirSync(path.join(board, 'frames-ek'), { recursive: true });
  const show = (p) => execFileSync('git', ['-C', REPO, 'show', `film/01-do-thaliyan:projects/film-01-do-thaliyan/${p}`]);
  fs.writeFileSync(path.join(board, 'konte.json'), show('board/konte.json'));
  fs.mkdirSync(path.join(root, 'story'), { recursive: true });
  fs.writeFileSync(path.join(root, 'story', 'STORY-SHORT.md'), show('story/STORY-SHORT.md'));
  const src = path.join(REPO, 'projects/film-01-do-thaliyan/board/frames-ek');
  let n = 0;
  for (const f of fs.readdirSync(src)) if (f.endsWith('.png') && !f.startsWith('.')) (fs.copyFileSync(path.join(src, f), path.join(board, 'frames-ek', f)), n++);
  console.log(`dothaliyan: konte.json + ${n} frames-ek pictures + story`);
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
