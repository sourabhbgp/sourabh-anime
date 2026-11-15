// A test Chrome that never takes focus (the ui-testing skill: ~/.claude/skills/ui-testing/bg-chrome.mjs).
// Playwright is NOT a Studio package: it is loaded from another project on this Mac (PLAYWRIGHT_DIR).
import os from 'node:os';
import path from 'node:path';
import fs from 'node:fs';
import { createRequire } from 'node:module';

const PW_DIR = process.env.PLAYWRIGHT_DIR || path.join(os.homedir(), 'Desktop/ecom-extract/node_modules/playwright');
const HELPER = path.join(os.homedir(), '.claude/skills/ui-testing/bg-chrome.mjs');

export async function openBrowser({ port = 9411, width = 1440, height = 900, headless = process.env.STUDIO_HEADLESS === '1' } = {}) {
  const playwright = createRequire(import.meta.url)(PW_DIR);
  const dir = path.join(process.env.STUDIO_TMP || os.tmpdir(), `studio-chrome-${port}`);
  fs.rmSync(dir, { recursive: true, force: true });
  if (headless) {
    const browser = await playwright.chromium.launch({ headless: true });
    const page = await browser.newPage({ viewport: { width, height } });
    return { browser, page, close: () => browser.close(), mode: 'headless' };
  }
  const { openBgChrome } = await import(HELPER);
  const b = await openBgChrome({ playwright, port, dir, width, height });
  return {
    ...b,
    mode: 'background window',
    close: async () => {
      await b.close();
      await new Promise((r) => setTimeout(r, 800));
      try {
        fs.rmSync(dir, { recursive: true, force: true, maxRetries: 5, retryDelay: 300 });
      } catch {
        /* Chrome still closing; the temp folder is in the scratch area */
      }
    },
  };
}

/** How many animation frames the page gets in one second, and whether it thinks it is visible. */
export async function frameRate(page) {
  return page.evaluate(
    () =>
      new Promise((res) => {
        let n = 0;
        const t0 = performance.now();
        const tick = () => {
          n++;
          if (performance.now() - t0 < 1000) requestAnimationFrame(tick);
          else res({ fps: n, visibility: document.visibilityState });
        };
        requestAnimationFrame(tick);
      }),
  );
}
