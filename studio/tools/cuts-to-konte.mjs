#!/usr/bin/env node
// Turns an older board's cuts.json (one picture per cut, frames/<id>.png) into a konte.json.
//   node studio/tools/cuts-to-konte.mjs <board folder>
// Run it on a COPY: it writes <board folder>/konte.json and never touches anything else.
import fs from 'node:fs';
import path from 'node:path';

const dir = process.argv[2];
if (!dir) {
  console.error('usage: cuts-to-konte.mjs <board folder with cuts.json>');
  process.exit(1);
}
const src = JSON.parse(fs.readFileSync(path.join(dir, 'cuts.json'), 'utf8'));
// Some fields are objects in cuts.json ({note, layers}); the sheet keeps their note.
const text = (v) => (v && typeof v === 'object' ? v.note || '' : v || '');
let t = 0;
const cuts = (src.cuts || []).map((c) => {
  const secs = Number(c.secs) || 0;
  const cut = {
    id: c.id,
    scene: c.scene || undefined,
    t: Math.round(t * 100) / 100,
    secs,
    shot: [c.shot, c.place].filter(Boolean).join(', '),
    panels: [{ img: `frames/${c.id}.png`, note: text(c.edit) }],
    action: text(c.picture),
    camera: text(c.motion),
    dialogue: c.line ? [c.line] : [],
    sound: text(c.sound),
  };
  t += secs;
  return cut;
});
const out = { title: src.title || path.basename(path.resolve(dir)), aspect: src.aspect || '16:9', fps: 30, cuts, note: 'Made by studio/tools/cuts-to-konte.mjs from cuts.json' };
fs.writeFileSync(path.join(dir, 'konte.json'), JSON.stringify(out, null, 1) + '\n');
console.log(`konte.json: ${cuts.length} cuts, ${cuts.length} panels, aspect ${out.aspect}`);
