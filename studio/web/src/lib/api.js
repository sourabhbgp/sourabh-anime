// The only place the page talks to the server.
async function call(method, url, body) {
  const res = await fetch(url, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || `Server said ${res.status}`);
  return data;
}

const b = (id) => `/api/boards/${encodeURIComponent(id)}`;

export const api = {
  boards: () => call('GET', '/api/boards'),
  addBoard: (path) => call('POST', '/api/boards', { path }),
  setCurrent: (id) => call('POST', '/api/boards/current', { id }),
  board: (id) => call('GET', b(id)),
  story: (id) => call('GET', `${b(id)}/story`),
  verdict: (id, body) => call('POST', `${b(id)}/verdicts`, body),
  send: (id) => call('POST', `${b(id)}/send`),
  lock: (id) => call('POST', `${b(id)}/lock`),
  hold: (id, hold, note = '') => call('POST', `${b(id)}/hold`, { hold, note }),
  settings: (id, patch) => call('POST', `${b(id)}/settings`, patch),
};

const pad = (v) => `v${String(v).padStart(3, '0')}`;
export const thumbUrl = (board, id, v) => `/media/${encodeURIComponent(board)}/${encodeURIComponent(id)}/${pad(v)}.webp`;
export const fullUrl = (board, id, v) => `/media/${encodeURIComponent(board)}/${encodeURIComponent(id)}/${pad(v)}.png`;
