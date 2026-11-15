// Reads BOARD/konte.json into the shape the page uses. Read only: Studio never writes konte.json.
import fs from 'node:fs';
import crypto from 'node:crypto';
import { FRAME_ID } from './paths.js';

const ASPECTS = { '9:16': [9, 16], '16:9': [16, 9], '1:1': [1, 1], '4:5': [4, 5], '3:4': [3, 4], '4:3': [4, 3] };

function parseAspect(a) {
  if (!a) return [9, 16];
  if (Array.isArray(a) && a.length === 2) return a.map(Number);
  const m = String(a).match(/^(\d+(?:\.\d+)?)\s*[:/x]\s*(\d+(?:\.\d+)?)$/);
  if (m) return [Number(m[1]), Number(m[2])];
  return ASPECTS[a] || [9, 16];
}

/**
 * The slot a panel's img names: any PNG inside the board. frames/S1-03b.png -> {id: S1-03b, dir: frames}.
 * New boards use frames/; older ones keep their folder (ekonte/, frames-ek/). Null when there is no slot.
 */
export function slotOf(img) {
  if (typeof img !== 'string' || !img.endsWith('.png')) return null;
  const parts = img.split('/');
  if (parts.some((x) => !x || x === '.' || x === '..' || x.startsWith('.')) || img.startsWith('/')) return null;
  const id = parts.pop().slice(0, -4);
  return FRAME_ID.test(id) ? { id, dir: parts.join('/') || '.' } : null;
}

const prefixOf = (id) => String(id || '').match(/^(S\d+)/i)?.[1].toUpperCase() || '';

/** The cut's scene; a cut without one keeps the scene of the cut before it (same S1/S2 prefix). */
function sceneOf(cut, prev) {
  if (cut.scene) return asText(cut.scene);
  if (prev && prefixOf(prev.id) === prefixOf(cut.id)) return prev.scene;
  const p = prefixOf(cut.id);
  return p ? `Scene ${p.slice(1)}` : 'Scene';
}

/** Text fields may be objects in older boards ({note, layers}); the page shows text only. */
function asText(v) {
  if (v == null) return '';
  if (typeof v === 'string') return v;
  if (typeof v === 'number') return String(v);
  if (Array.isArray(v)) return v.map(asText).filter(Boolean).join(' ');
  if (typeof v === 'object') return asText(v.note ?? v.text ?? v.line ?? '');
  return '';
}

function asList(v) {
  if (v == null || v === '') return [];
  return (Array.isArray(v) ? v : [v]).map(asText).filter(Boolean);
}

export function loadKonte(file) {
  const raw = fs.readFileSync(file, 'utf8');
  const data = JSON.parse(raw);
  const rev = crypto.createHash('sha1').update(raw).digest('hex').slice(0, 12);
  const cuts = [];
  const slots = new Map(); // frameId -> [{cut, panel}]
  const files = new Map(); // frameId -> its path inside the board (frames/S1-03b.png)
  const dirs = new Set(); // the folders konte.json names
  const warnings = [];
  let t = 0;
  for (const c of data.cuts || []) {
    const secs = Number(c.secs) || 0;
    const start = typeof c.t === 'number' ? c.t : t;
    t = start + secs;
    const panels = (c.panels || []).map((p, i) => {
      const slot = slotOf(p.img);
      let frame = slot?.id || null;
      if (slot && files.has(frame) && files.get(frame) !== p.img) {
        warnings.push(`${p.img}: the name ${frame} is already used by ${files.get(frame)}`);
        frame = null;
      }
      if (frame) {
        files.set(frame, p.img);
        dirs.add(slot.dir);
        if (!slots.has(frame)) slots.set(frame, []);
        slots.get(frame).push({ cut: c.id, panel: i });
      }
      return { n: i + 1, img: p.img || null, frame, note: asText(p.note), box: p.box || null, end: p.end || null, arrows: p.arrows || null };
    });
    cuts.push({
      id: String(c.id),
      scene: sceneOf(c, cuts[cuts.length - 1]),
      secs,
      start,
      shot: asText(c.shot),
      action: asText(c.action || c.picture),
      camera: asText(c.camera),
      dialogue: asList(c.dialogue),
      sound: asText(c.sound),
      motion: asText(c.motion),
      ledger: c.ledger && typeof c.ledger === 'object' ? c.ledger : null,
      panels,
    });
  }
  return { title: asText(data.title), aspect: parseAspect(data.aspect), note: asText(data.note), cuts, slots, files, dirs: [...dirs], warnings, story: typeof data.story === 'string' ? data.story : null, rev };
}
