// Status is never stored: it is worked out from the history (events.jsonl), so it cannot go out of step.

/**
 * The state of one frame for the page.
 * versions: [{v, sha, t, by, note, w, h}], verdicts: [{seq, v, verdict, reason, t}], rounds: [{seq, n, frames, t}]
 */
export function deriveFrame(id, { versions = [], verdicts = [], slotted, cuts, rounds = [] }) {
  const byV = new Map(); // v -> latest verdict event on that version
  for (const e of verdicts) byV.set(e.v, e);
  const verdictOf = (v) => {
    const e = byV.get(v);
    return e && e.verdict !== 'cleared' ? e : null;
  };
  const hist = versions.map((x) => {
    const e = verdictOf(x.v);
    return { v: x.v, t: x.t, by: x.by || '', note: x.note || '', w: x.w, h: x.h, verdict: e ? e.verdict : null, reason: e?.reason || '' };
  });
  const last = versions[versions.length - 1];
  const base = { id, slotted, cuts, versions: hist, v: last ? last.v : 0, w: last?.w || 0, h: last?.h || 0 };
  if (!last) return { ...base, status: 'todo' };

  const cur = verdictOf(last.v);
  // The most recent EARLIER version that has a verdict (v2 and v3 may both land after the reject of v1).
  const prevVersion = [...versions].reverse().slice(1).find((x) => verdictOf(x.v));
  const prev = prevVersion ? verdictOf(prevVersion.v) : null;
  const out = { ...base, status: cur ? cur.verdict : 'needs_approval' };
  if (cur?.verdict === 'rejected') {
    out.reason = cur.reason || '';
    const round = rounds.find((r) => r.seq > cur.seq && r.frames.includes(id));
    out.sent = round ? { round: round.n, at: round.t } : null;
    out.rejectedSeq = cur.seq;
  }
  if (prev?.verdict === 'rejected') out.redrawn = { v: prevVersion.v, reason: prev.reason || '' };
  // An approved picture that changed anyway: the approved version is kept and shown beside the new one.
  if (!cur && prev?.verdict === 'approved') out.changed = { v: prevVersion.v };
  return out;
}

export function countsOf(states) {
  const c = { todo: 0, needs_approval: 0, approved: 0, rejected: 0, total: 0, drawn: 0, unsent: 0, unplaced: 0 };
  for (const s of states) {
    if (!s.slotted) {
      if (s.v) c.unplaced++;
      continue;
    }
    c.total++;
    c[s.status]++;
    if (s.v) c.drawn++;
    if (s.status === 'rejected' && !s.sent) c.unsent++;
  }
  return c;
}
