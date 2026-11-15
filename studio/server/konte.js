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

/** The frame id a panel's img names: frames/S1-03b.png -> S1-03b. Null when the panel has no slot. */
export function frameIdOf(img) {
  if (typeof img !== 'string' || !img.endsWith('.png')) return null;
  const parts = img.split('/');
  if (parts.length !== 2 || parts[0] !== 'frames') return null;
  const id = parts[1].slice(0, -4);
  return FRAME_ID.test(id) ? id : null;
}

function sceneOf(cut) {
  if (cut.scene) return String(cut.scene);
  const m = String(cut.id || '').match(/^(S\d+)/i);
  return m ? `Scene ${m[1].slice(1)}` : 'Scene';
}

function asList(v) {
  if (v == null || v === '') return [];
  return Array.isArray(v) ? v.filter((x) => x != null && x !== '').map(String) : [String(v)];
}

export function loadKonte(file) {
  const raw = fs.readFileSync(file, 'utf8');
  const data = JSON.parse(raw);
  const rev = crypto.createHash('sha1').update(raw).digest('hex').slice(0, 12);
  const cuts = [];
  const slots = new Map(); // frameId -> [{cut, panel}]
  let t = 0;
  for (const c of data.cuts || []) {
    const secs = Number(c.secs) || 0;
    const start = typeof c.t === 'number' ? c.t : t;
    t = start + secs;
    const panels = (c.panels || []).map((p, i) => {
      const frame = frameIdOf(p.img);
      if (frame) {
        if (!slots.has(frame)) slots.set(frame, []);
        slots.get(frame).push({ cut: c.id, panel: i });
      }
      return { n: i + 1, img: p.img || null, frame, note: p.note || '', box: p.box || null, end: p.end || null, arrows: p.arrows || null };
    });
    cuts.push({
      id: String(c.id),
      scene: sceneOf(c),
      secs,
      start,
      shot: c.shot || '',
      action: c.action || c.picture || '',
      camera: c.camera || '',
      dialogue: asList(c.dialogue),
      sound: c.sound || '',
      panels,
    });
  }
  return { title: data.title || '', aspect: parseAspect(data.aspect), note: data.note || '', cuts, slots, rev };
}
