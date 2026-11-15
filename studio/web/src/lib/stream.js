// Live updates over SSE. The page remembers the last event number; on any reconnect (also after the
// server restarts) it says where it was and the server sends every frame that changed since.
import { patchFrames, setGates, setGlobal, getGlobal } from './store.js';

export function openStream(boardId, { since, konteRev, onReload }) {
  let es = null;
  let lastSeq = since;
  let rev = konteRev;
  let closed = false;
  let timer = null;

  const connect = () => {
    if (closed) return;
    es = new EventSource(`/api/boards/${encodeURIComponent(boardId)}/stream?since=${lastSeq}`);
    es.addEventListener('open', () => setGlobal({ live: 'live' }));
    es.addEventListener('hello', (e) => {
      const h = JSON.parse(e.data);
      setGlobal({ live: 'live', agents: h.agents, ...(h.hold ? { hold: h.hold } : {}) });
      if (h.konteRev !== rev) {
        rev = h.konteRev;
        onReload('konte');
      }
    });
    es.addEventListener('frames', (e) => {
      const m = JSON.parse(e.data);
      lastSeq = Math.max(lastSeq, m.seq);
      patchFrames(m.frames);
      if (m.gates) setGates(m.gates);
      setGlobal({ counts: m.counts, locked: m.locked, canLock: m.canLock, seq: lastSeq });
    });
    es.addEventListener('agents', (e) => setGlobal({ agents: JSON.parse(e.data) }));
    es.addEventListener('hold', (e) => setGlobal({ hold: JSON.parse(e.data) }));
    es.addEventListener('konte', (e) => {
      const k = JSON.parse(e.data);
      rev = k.rev;
      onReload('konte', k);
    });
    es.addEventListener('resync', () => onReload('resync'));
    es.addEventListener('error', () => {
      setGlobal({ live: 'reconnecting' });
      // A refused connection keeps retrying by itself; a closed one (server gone mid-start) we reopen.
      if (es.readyState === EventSource.CLOSED) {
        clearTimeout(timer);
        timer = setTimeout(() => {
          es.close();
          connect();
        }, 1000);
      }
    });
  };
  connect();
  return {
    close() {
      closed = true;
      clearTimeout(timer);
      es?.close();
    },
    get seq() {
      return lastSeq;
    },
    setRev(r) {
      rev = r;
    },
    live: () => getGlobal().live,
  };
}
