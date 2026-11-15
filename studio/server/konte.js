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

/** A ref panel's scenes: a list of scene keys or names; null = every scene (also an empty list). */
function scenesOf(v) {
  const list = (Array.isArray(v) ? v : v == null || v === '' ? [] : [v]).map((x) => String(x).trim()).filter(Boolean);
  return list.length ? list : null;
}

/** The key a scene is known by: the cut id prefix S1, S2 (upper case), else the scene name. Refs: "refs". */
export function sceneKeyOf(cut) {
  if (cut.refs) return 'refs';
  return prefixOf(cut.id) || cut.scene;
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
  let refsCut = null; // every "refs": true cut, merged in file order, shown first
  let t = 0;
  for (const c of data.cuts || []) {
    const isRefs = c.refs === true;
    const secs = isRefs ? 0 : Number(c.secs) || 0;
    const start = typeof c.t === 'number' ? c.t : t;
    if (!isRefs) t = start + secs;
    const cutId = isRefs && refsCut ? refsCut.id : String(c.id);
    const first = isRefs && refsCut ? refsCut.panels.length : 0;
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
        slots.get(frame).push({ cut: cutId, panel: first + i });
      }
      const out = { n: first + i + 1, img: p.img || null, frame, note: asText(p.note), box: p.box || null, end: p.end || null, arrows: p.arrows || null };
      if (isRefs) {
        let kind = String(p.kind || 'character').toLowerCase();
        if (kind !== 'character' && kind !== 'place') {
          warnings.push(`${p.img || cutId}: kind "${p.kind}" is not character or place; shown as a character`);
          kind = 'character';
        }
        if (!frame) warnings.push(`${cutId}: a ref ${p.name ? `("${asText(p.name)}") ` : ''}has no picture named; it gates nothing`);
        Object.assign(out, { name: asText(p.name) || frame || '', kind, scenes: scenesOf(p.scenes), aspect: p.aspect ? parseAspect(p.aspect) : null });
      }
      return out;
    });
    if (isRefs && refsCut) {
      refsCut.panels.push(...panels);
      continue;
    }
    const cut = {
      id: String(c.id),
      scene: isRefs ? 'Characters and places' : sceneOf(c, cuts.filter((x) => !x.refs).at(-1)),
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
    };
    if (isRefs) {
      cut.refs = true;
      refsCut = cut;
    }
    cut.sceneKey = sceneKeyOf(cut);
    cuts.push(cut);
  }
  // Refs are shown first, whatever their place in the file.
  if (refsCut) cuts.splice(cuts.indexOf(refsCut), 1), cuts.unshift(refsCut);
  // A ref's scenes that name no scene on the sheet: it gates nothing there now (and gates it once it is added).
  if (refsCut) {
    const keys = new Set(cuts.filter((c) => !c.refs).map((c) => c.sceneKey.toUpperCase()));
    const names = new Set(cuts.filter((c) => !c.refs).map((c) => c.scene));
    for (const p of refsCut.panels) for (const sc of p.scenes || []) if (!keys.has(sc.toUpperCase()) && !names.has(sc)) warnings.push(`${p.frame || refsCut.id}: scene "${sc}" is not on the sheet`);
  }
  return { title: asText(data.title), aspect: parseAspect(data.aspect), note: asText(data.note), cuts, slots, files, dirs: [...dirs], warnings, story: typeof data.story === 'string' ? data.story : null, rev };
}

/**
 * The gates (studio-cast-places-ux.md 5). A ref gates the scenes its `scenes` names (a key S1, any case, or the
 * scene's exact name); without `scenes` it gates every scene. A scene is open when every ref that gates it is
 * approved at its current version. No refs: no gates ({}).
 *   statusOf(frameId) -> 'approved' | ...
 *   returns {S1: {open, waits: [ref frame ids not approved], by: [ref frame ids that gate it]}}
 */
export function gatesOf(konte, statusOf) {
  const refsCut = konte.cuts.find((c) => c.refs);
  const refs = (refsCut?.panels || []).filter((p) => p.frame);
  if (!refs.length) return {};
  const scenes = [];
  for (const c of konte.cuts) if (!c.refs && !scenes.some((x) => x.key === c.sceneKey)) scenes.push({ key: c.sceneKey, names: new Set() });
  for (const c of konte.cuts) if (!c.refs) scenes.find((x) => x.key === c.sceneKey).names.add(c.scene);
  // a ref frame that is also a scene panel is the ref (shared-picture rule): it never gates its own scene
  const out = {};
  for (const sc of scenes) {
    const by = refs
      .filter((p) => !p.scenes || p.scenes.some((x) => x.toUpperCase() === String(sc.key).toUpperCase() || sc.names.has(x)))
      .map((p) => p.frame);
    const uniq = [...new Set(by)];
    const waits = uniq.filter((id) => statusOf(id) !== 'approved');
    out[sc.key] = { open: waits.length === 0, waits, by: uniq };
  }
  return out;
}
