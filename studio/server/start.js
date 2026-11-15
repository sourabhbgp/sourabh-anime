// npm start: build the page once if there is no build (or the source is newer), then serve.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { DIST_DIR, STUDIO } from './paths.js';

function newest(dir) {
  let t = 0;
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    t = Math.max(t, e.isDirectory() ? newest(p) : fs.statSync(p).mtimeMs);
  }
  return t;
}

const built = path.join(DIST_DIR, 'index.html');
const stale = !fs.existsSync(built) || newest(path.join(STUDIO, 'web')) > fs.statSync(built).mtimeMs;
if (stale) {
  console.log('[studio] building the page');
  execFileSync(process.execPath, [path.join(STUDIO, 'node_modules/vite/bin/vite.js'), 'build', '--logLevel', 'warn'], { cwd: STUDIO, stdio: 'inherit' });
}
await import('./index.js');
