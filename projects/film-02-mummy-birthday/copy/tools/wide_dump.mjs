// Load each converted composition standalone in headless Chrome, build its timeline and dump what the 16:9 shim
// mapped (every Ken Burns origin and x/y drift, with the old value) plus any JS error.
// Usage (from copy/): node tools/wide_dump.mjs s1 s3 ...   -> todo/<sid>.runtime.json
// Uses the puppeteer-core and headless Chrome that hyperframes@0.8.78 already installed (no download).
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { createRequire } from "node:module";

const COPY = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const npx = path.join(os.homedir(), ".npm/_npx");
const hf = fs.readdirSync(npx).map((d) => path.join(npx, d, "node_modules")).find((d) => {
  try { return JSON.parse(fs.readFileSync(path.join(d, "hyperframes/package.json"))).version === "0.8.78" && fs.existsSync(path.join(d, "puppeteer-core")); } catch { return false; }
});
const puppeteer = createRequire(path.join(hf, "x.js"))("puppeteer-core");
const chromeRoot = path.join(os.homedir(), ".cache/hyperframes/chrome/chrome-headless-shell");
const exe = fs.readdirSync(chromeRoot).sort().reverse().map((v) => path.join(chromeRoot, v, "chrome-headless-shell-mac-arm64/chrome-headless-shell")).find(fs.existsSync);

const browser = await puppeteer.launch({ executablePath: exe, headless: true, args: ["--allow-file-access-from-files"] });
for (const sid of process.argv.slice(2)) {
  const src = fs.readFileSync(path.join(COPY, "video/wide", sid + ".html"), "utf8");
  const tpl = src.slice(src.indexOf("<template>") + 10, src.lastIndexOf("</template>"));
  const page_html = `<!doctype html><html><head><meta charset="UTF-8"><base href="file://${path.join(COPY, "video")}/">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden}#host{position:relative;width:1920px;height:1080px}</style></head>
<body><div id="host">${tpl}</div></body></html>`;
  const tmp = path.join(os.tmpdir(), `wide-dump-${sid}.html`);
  fs.writeFileSync(tmp, page_html);
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  await page.setViewport({ width: 1920, height: 1080 });
  await page.goto("file://" + tmp, { waitUntil: "load" });
  const out = await page.evaluate(() => ({ log: window.__wideLog || [], tl: !!(window.__timelines || {})[Object.keys(window.__timelines || {})[0]] }));
  out.errors = errors;
  fs.writeFileSync(path.join(COPY, "todo", sid + ".runtime.json"), JSON.stringify(out, null, 1));
  console.log(sid, "log", out.log.length, "timeline", out.tl, "errors", errors.length, errors.slice(0, 2).join(" | "));
  await page.close();
}
await browser.close();
