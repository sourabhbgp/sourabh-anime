// One Node process on 127.0.0.1:4747: the built page, the API, the event stream and the pictures.
import express from 'express';
import fs from 'node:fs';
import path from 'node:path';
import { DIST_DIR, HOST, PORT } from './paths.js';
import { Registry } from './registry.js';
import { Hub } from './hub.js';

const t0 = Date.now();
const registry = new Registry().start();
const hub = new Hub(registry);
const app = express();
app.use(express.json({ limit: '1mb' }));

const board = (req, res) => {
  const b = registry.boards.get(req.params.id);
  if (!b) res.status(404).json({ error: 'Unknown board' });
  return b;
};
const fail = (res, e, code = 400) => res.status(code).json({ error: e.message || String(e) });

app.get('/api/health', (req, res) =>
  res.json({ ok: true, rss: process.memoryUsage().rss, up: process.uptime(), ingest: Object.fromEntries([...registry.boards].map(([id, b]) => [id, b.stats])) }),
);

app.get('/api/boards', (req, res) => {
  const boards = registry.list();
  // Studio opens on the real board with the most recent activity (else the last one opened).
  const recent = boards.filter((b) => !b.test && b.lastActivity).sort((a, b) => b.lastActivity - a.lastActivity)[0];
  res.json({ boards, current: registry.state.current, recent: recent?.id || null, candidates: registry.candidates() });
});

app.post('/api/boards', (req, res) => {
  try {
    const b = registry.add(String(req.body?.path || ''));
    res.json({ id: b.id });
  } catch (e) {
    fail(res, e);
  }
});

app.post('/api/boards/current', (req, res) => {
  try {
    registry.setCurrent(String(req.body?.id || ''));
    res.json({ ok: true });
  } catch (e) {
    fail(res, e);
  }
});

app.get('/api/boards/:id', (req, res) => {
  const b = board(req, res);
  if (b) res.json({ ...b.snapshot(), rel: b.rel, settings: registry.settings(b.id) });
});

app.get('/api/boards/:id/story', (req, res) => {
  const b = board(req, res);
  if (b) res.json({ text: b.storyText() });
});

app.get('/api/boards/:id/stream', (req, res) => {
  const b = board(req, res);
  if (b) hub.connect(b, req, res);
});

app.post('/api/boards/:id/verdicts', (req, res) => {
  const b = board(req, res);
  if (!b) return;
  try {
    const { items, verdict, reason } = req.body || {};
    const out = b.verdict({ items, verdict, reason, autoSend: registry.settings(b.id).autoSend });
    res.json({ ...out, counts: b.counts() });
  } catch (e) {
    fail(res, e);
  }
});

app.post('/api/boards/:id/send', (req, res) => {
  const b = board(req, res);
  if (b) res.json({ round: b.sendRound(), counts: b.counts() });
});

// Hold drawing: {hold: true, note} or {hold: false}. Writes BOARD/studio/hold.json, which drawers read.
app.post('/api/boards/:id/hold', (req, res) => {
  const b = board(req, res);
  if (b) res.json({ hold: b.setHold(req.body?.hold === true, req.body?.note) });
});

app.post('/api/boards/:id/lock', (req, res) => {
  const b = board(req, res);
  if (!b) return;
  try {
    b.lock();
    res.json({ locked: b.locked() });
  } catch (e) {
    fail(res, e);
  }
});

app.post('/api/boards/:id/settings', (req, res) => {
  const b = board(req, res);
  if (!b) return;
  const patch = {};
  if (typeof req.body?.autoSend === 'boolean') patch.autoSend = req.body.autoSend;
  const settings = registry.setSettings(b.id, patch);
  // Turning "send each reject at once" on also sends what is waiting.
  if (patch.autoSend) b.sendRound();
  res.json({ settings });
});

// Every version has its own URL, so the browser may keep it forever.
app.get('/media/:id/:frame/:file', async (req, res) => {
  const b = board(req, res);
  if (!b) return;
  try {
    const p = await b.mediaPath(req.params.frame, req.params.file);
    if (!p) return res.status(404).end();
    res.setHeader('Cache-Control', 'public, max-age=31536000, immutable');
    res.sendFile(p, { dotfiles: 'allow' });
  } catch (e) {
    fail(res, e, 500);
  }
});

// The built page.
if (fs.existsSync(DIST_DIR)) {
  app.use(express.static(DIST_DIR, { index: false, maxAge: '1h' }));
  app.get(/^\/(?!api|media).*/, (req, res) => res.sendFile(path.join(DIST_DIR, 'index.html')));
}

const server = app.listen(PORT, HOST, () => {
  console.log(`[studio] http://${HOST}:${PORT}  ready in ${Date.now() - t0} ms, ${registry.boards.size} board(s)`);
});
server.on('error', (e) => {
  console.error(`[studio] ${e.message}`);
  process.exit(1);
});

const bye = async () => {
  for (const b of registry.boards.values()) await b.stop();
  process.exit(0);
};
process.on('SIGINT', bye);
process.on('SIGTERM', bye);
