// Load one sub-composition in headless Chrome and report script errors and
// what it registered. Usage: node scripts/check_scene.mjs <compositions/x.html>
import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless:'new', args:['--allow-file-access-from-files']});
const p = await b.newPage();
p.on('console', m => console.log('console:', m.type(), m.text().slice(0,300)));
p.on('pageerror', e => console.log('pageerror:', e.message.slice(0,400)));
const f = process.argv[2];
// load the composition file's template content into a page with gsap
await p.goto('about:blank');
const fs = await import('node:fs');
const src = fs.readFileSync(f,'utf8');
const inner = src.split('<template>')[1].split('</template>')[0];
await p.setContent(`<html><head><script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script></head><body>${inner}</body></html>`, {waitUntil:'networkidle0'});
console.log(await p.evaluate(() => JSON.stringify({tl: Object.keys(window.__timelines||{}), sfx: Object.fromEntries(Object.entries(window.__sfx||{}).map(([k,v])=>[k,v.length])) })));
await b.close();
