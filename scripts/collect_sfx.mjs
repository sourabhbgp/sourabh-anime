// Collect the sound cues every Console scene registers on window.__sfx while
// its timeline is built, and merge them with the hand-written <id>.sfx.json
// cue files of the motion-graphic scenes. Prints one JSON map scene -> cues.
// Usage: node scripts/collect_sfx.mjs projects/<reel>/video
import fs from 'node:fs';
import path from 'node:path';
import puppeteer from 'puppeteer-core';
const dir = path.resolve(process.argv[2], 'compositions');
const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
const p = await b.newPage();
const cache = new URL('./node_modules/.cache-gsap.js', import.meta.url);
if (!fs.existsSync(cache)) fs.writeFileSync(cache, await (await fetch('https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js')).text());
const gsap = fs.readFileSync(cache, 'utf8');
const out = {};
for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort()) {
  const id = f.replace('.html', '');
  const side = path.join(dir, id + '.sfx.json');
  if (fs.existsSync(side)) { out[id] = JSON.parse(fs.readFileSync(side, 'utf8')); continue; }
  const inner = fs.readFileSync(path.join(dir, f), 'utf8').split('<template>')[1].split('</template>')[0];
  await p.setContent(`<html><head><script>${gsap}</script></head><body>${inner}</body></html>`);
  out[id] = await p.evaluate(id => (window.__sfx || {})[id] || [], id);
}
await b.close();
console.log(JSON.stringify(out));
