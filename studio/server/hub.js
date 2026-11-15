// Server-sent events: the page only listens; verdicts are normal POSTs. A burst is grouped into one
// message per 100 ms. Each message carries the board's last event number as its SSE id, so a page that
// reconnects says where it was and gets every frame that changed since (or "resync").

const FLUSH_MS = 100;

export class Hub {
  constructor(registry) {
    this.registry = registry;
    this.clients = new Map(); // boardId -> Set(res)
    this.pending = new Map(); // boardId -> {frames:Set, konte, agents}
    registry.onBoard((b) => {
      b.on('frames', (ids) => this.queue(b, 'frames', ids));
      b.on('konte', (k) => this.queue(b, 'konte', k));
      b.on('agents', (a) => this.queue(b, 'agents', a));
      b.on('hold', (h) => this.queue(b, 'hold', h));
    });
    setInterval(() => {
      for (const set of this.clients.values()) for (const res of set) res.write(': ping\n\n');
    }, 15000).unref();
  }

  queue(b, kind, data) {
    if (!this.clients.get(b.id)?.size) return;
    let p = this.pending.get(b.id);
    if (!p) {
      p = { frames: new Set(), konte: null, agents: null, hold: null };
      this.pending.set(b.id, p);
      setTimeout(() => this.flush(b), FLUSH_MS);
    }
    if (kind === 'frames') for (const id of data) p.frames.add(id);
    else p[kind] = data;
  }

  flush(b) {
    const p = this.pending.get(b.id);
    this.pending.delete(b.id);
    if (!p) return;
    if (p.konte) this.send(b.id, 'konte', p.konte);
    if (p.agents) this.send(b.id, 'agents', p.agents);
    if (p.hold) this.send(b.id, 'hold', p.hold);
    this.send(b.id, 'frames', this.framesMsg(b, p.frames), b.seq);
  }

  framesMsg(b, ids) {
    const frames = {};
    for (const id of ids) if (b.states.has(id)) frames[id] = b.states.get(id);
    return { seq: b.seq, frames, counts: b.counts(), locked: b.locked(), canLock: b.canLock(), gates: b.gates() };
  }

  send(boardId, event, data, id) {
    const body = `${id != null ? `id: ${id}\n` : ''}event: ${event}\ndata: ${JSON.stringify(data)}\n\n`;
    for (const res of this.clients.get(boardId) || []) res.write(body);
  }

  /** GET /api/boards/:id/stream. Last-Event-ID (or ?since=) = the last event number the page has. */
  connect(b, req, res) {
    res.writeHead(200, { 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-cache, no-transform', Connection: 'keep-alive', 'X-Accel-Buffering': 'no' });
    res.write('retry: 1000\n\n');
    const sinceRaw = req.headers['last-event-id'] ?? req.query.since;
    const since = sinceRaw == null || sinceRaw === '' ? null : Number(sinceRaw);
    res.write(`event: hello\ndata: ${JSON.stringify({ seq: b.seq, konteRev: b.konte.rev, agents: b.agents, hold: b.hold })}\n\n`);
    if (since != null && Number.isFinite(since)) {
      if (since > b.seq) {
        res.write(`id: ${b.seq}\nevent: resync\ndata: {}\n\n`); // the history the page knew is gone
      } else if (since < b.seq) {
        const { ids } = b.changedSince(since);
        res.write(`id: ${b.seq}\nevent: frames\ndata: ${JSON.stringify(this.framesMsg(b, ids))}\n\n`);
      }
    }
    if (!this.clients.has(b.id)) this.clients.set(b.id, new Set());
    this.clients.get(b.id).add(res);
    req.on('close', () => this.clients.get(b.id)?.delete(res));
  }
}
