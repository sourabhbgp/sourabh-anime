// Load each converted composition standalone in headless Chrome, build its timeline and dump what the 16:9 shim
// mapped (every Ken Burns origin and x/y drift, with the old value) plus any JS error.
// Usage (from copy/): node tools/wide_dump.mjs s1 s3 ...   -> todo/<sid>.runtime.json
// Uses the puppeteer-core and headless Chrome that hyperframes@0.8.78 already installed (no download).
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { createRequire } from "node:module";

const COPY = path.resolve(path.dirname(new URL(import.meta.url).pathname), "../../..");
const npx = path.join(os.homedir(), ".npm/_npx");
const hf = fs.readdirSync(npx).map((d) => path.join(npx, d, "node_modules")).find((d) => {
  try { return JSON.parse(fs.readFileSync(path.join(d, "hyperframes/package.json"))).version === "0.8.78" && fs.existsSync(path.join(d, "puppeteer-core")); } catch { return false; }
});
const puppeteer = createRequire(path.join(hf, "x.js"))("puppeteer-core");
const chromeRoot = path.join(os.homedir(), ".cache/hyperframes/chrome/chrome-headless-shell");
const exe = fs.readdirSync(chromeRoot).sort().reverse().map((v) => path.join(chromeRoot, v, "chrome-headless-shell-mac-arm64/chrome-headless-shell")).find(fs.existsSync);

// snap (motion): seek a converted scene in headless Chrome and screenshot frames, for quick looks before a render.
// Usage (from copy/): node new/derived/motion/snap.mjs <sid> <t0> [count] [step] [outdir]  -> <outdir>/<sid>-<t>.png
const [sid, t0s, cnt = "1", stp = "0.0333333", outd = path.join(COPY, "render/motion/snap")] = process.argv.slice(2);
fs.mkdirSync(outd, { recursive: true });
const browser = await puppeteer.launch({ executablePath: exe, headless: true, args: ["--allow-file-access-from-files"] });
const src = fs.readFileSync(path.join(COPY, "video/wide", sid + ".html"), "utf8");
const tpl = src.slice(src.indexOf("<template>") + 10, src.lastIndexOf("</template>"));
const page_html = `<!doctype html><html><head><meta charset="UTF-8"><base href="file://${path.join(COPY, "video")}/">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#000}#host{position:relative;width:1920px;height:1080px}${process.env.NOMO ? '.mo,.mfl{display:none!important}' : ''}</style></head>
<body><div id="host">${tpl}</div></body></html>`;
const tmp = path.join(os.tmpdir(), `motion-snap-${sid}.html`);
fs.writeFileSync(tmp, page_html);
const page = await browser.newPage();
page.on("pageerror", (e) => console.log("ERR", String(e)));
await page.setViewport({ width: 1920, height: 1080 });
await page.goto("file://" + tmp, { waitUntil: "networkidle0" });
for (let k = 0; k < +cnt; k++) {
  const t = +t0s + k * +stp;
  await page.evaluate((s, t) => { window.__timelines[s].seek(t, false); }, sid, t);
  await page.screenshot({ path: path.join(outd, `${sid}-${t.toFixed(3)}.png`) });
}
await browser.close();
console.log("ok", sid, cnt);
