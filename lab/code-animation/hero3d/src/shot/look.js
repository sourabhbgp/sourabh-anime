// The LOOK of the anime-walk shot: look 07, "coloured lines with tinted shadows" (public/looks/07-coloured-line-tinted-shadow.png).
// Shot level only: the lab views keep the hero as built. Every colour and weight is a number in shotSpec.js (SHOT.look).
// - two flat tones a part, the shadow tone shifted toward violet; skin gets a third tone, a thin peach strip on the key side
// - ink per fill: dark red-brown on skin, navy on the tee, violet-black on hair and shorts, blue on the slippers. Never black.
// - only the lines a TV key would draw (the painted cloth folds, muscle and tendon lines are dropped)
// - face art and eye colours are never touched (master face locked: gold right eye, brown left eye)
import * as THREE from 'three';
import { outlineUniforms } from '../toon.js';
import { COLORS, LINE } from '../spec.js';
import { SHOT as S } from './shotSpec.js';

const HIDE = /^(teeFoldInk|teeHemStitch|cuffRibs[LR]|sleeveFold[LR]|elbowTick[LR]|armpitFold[LR])$/;
const KEEP_FOLDS = new Set([0, 1, 7, 8]); // of the tee's 11 painted fold shapes: the two long falls from the shoulders, front and back

export function styleLook(hero) {
  const L = S.look;
  const hex = (c) => new THREE.Color(c);
  const INK = Object.fromEntries(Object.entries(L).map(([k, v]) => [k, hex(v.ink)]));
  let teeShadow = null;
  const near = (c, h) => { const d = hex(h); return Math.abs(c.r - d.r) + Math.abs(c.g - d.g) + Math.abs(c.b - d.b) < 0.02; };
  const fillOf = (c) => c.getHex() === 0x2f2f35 ? 'shorts' /* legs.js paints the shorts from its own pair, a hair's breadth from the hair colour */ : near(c, COLORS.skin[0]) ? 'skin' : near(c, COLORS.tee[0]) ? 'tee' : near(c, COLORS.teeTrim[0]) ? 'trim' : near(c, COLORS.hair[0]) ? 'hair'
    : near(c, COLORS.shorts[0]) ? 'shorts' : near(c, COLORS.slipperSole[0]) ? 'sole' : near(c, COLORS.slipperStrap[0]) ? 'strap' : null;
  const inFace = (o) => { for (; o; o = o.parent) if (o.name === 'face') return true; return false; };
  const clones = new Map();
  let fold = 0;
  const folds = [], done = new Map();
  const report = { hidden: 0, shells: {}, flat: 0, fills: {}, shine: 0 };
  hero.traverse((o) => {
    if (!o.isMesh) return;
    if (HIDE.test(o.name)) { o.visible = false; report.hidden++; return; }
    if (o.name === 'teeFold') { if (!KEEP_FOLDS.has(fold++)) { o.visible = false; report.hidden++; } else folds.push(o); return; }
    const u = o.material?.userData?.uniforms;
    if (u) { // cel fill: one hard edge, no soft side gradient, the look's own lit and shadow tone
      if (done.has(o.material)) return; // a material shared by several meshes is styled once
      const kind = fillOf(u.uLit.value);
      done.set(o.material, kind);
      report.fills[kind] = (report.fills[kind] || 0) + 1;
      if (!u.uIsFace?.value) u.uSoft.value = 0.006;
      u.uSide.value = 0;
      const K = L[kind];
      if (!K) return;
      if (K.thresh != null && !u.uIsFace?.value) u.uThresh.value = K.thresh;
      if (K.lit != null) u.uLit.value.set(K.lit); // skin has no lit entry: the locked skin colour stays, the warmth comes from the key tint
      if (K.shadow != null) u.uShadow.value.set(K.shadow);
      else { const t = u.uLit.value.getRGB({}, THREE.SRGBColorSpace); u.uShadow.value.setRGB(t.r * K.shade[0], t.g * K.shade[1], t.b * K.shade[2], THREE.SRGBColorSpace); } // skin: lit times the look's rosy-violet shade, in display values
      if (kind === 'tee') teeShadow = u.uShadow.value;
      u.uMid.value.copy(u.uShadow.value);
      u.uHairCol.value.copy(u.uShadow.value);
      if (K.hi != null) { u.uHi.value = K.hiAmt ?? 1; u.uHiCol.value.set(K.hi); u.uHiEdge.value = K.hiEdge ?? 0.5; }
      if (K.band != null) { u.uBand.value.set(K.bandAmt ?? 1, K.bandEl ?? 0.6, K.bandW ?? 0.12, K.bandTeeth ?? 9); u.uBandCol.value.set(K.band); }
      return;
    }
    const m = o.material;
    if (!m?.isMeshBasicMaterial || inFace(o)) return;
    if (/:shine\d*$/.test(o.name)) { o.visible = false; report.shine++; return; } // the built band sits on the crown, out of this camera's sight: the look's band is in the cel (look.hair.band)
    if (/:outline$/.test(o.name)) { // ink shell: colour from the fill it wraps
      const pu = o.parent?.material?.userData?.uniforms;
      const kind = (pu && done.get(o.parent.material)) || (/skull|hand|finger|thumb|palm|toe|foot|ear|neck/i.test(o.name) ? 'skin' : near(m.color, COLORS.lineSkinOuter) ? 'skin' : /strap|slipper|sole/i.test(o.name) ? 'strap' : 'hair');
      const ink = INK[kind] || INK.hair;
      const key = m.uuid + ':' + kind;
      if (!clones.has(key)) { const c = m.clone(); c.onBeforeCompile = m.onBeforeCompile; c.customProgramCacheKey = m.customProgramCacheKey; c.color.copy(ink); clones.set(key, c); }
      o.material = clones.get(key);
      report.shells[kind] = (report.shells[kind] || 0) + 1;
      return;
    }
    // flat ink strokes on the body (seams, collar edge, neck, knuckles): same rule
    if (near(m.color, COLORS.line) && /^(tee|collar|sleeve)/.test(o.name)) { o.material = flatInk(m, INK.tee, clones); report.flat++; }
    else if (near(m.color, COLORS.lineSkinOuter) || near(m.color, COLORS.lineSkin)) { o.material = flatInk(m, INK.skin, clones); report.flat++; }
  });
  // the kept tee folds are the tee's one shadow tone
  if (teeShadow && folds.length) { const m = folds[0].material.clone(); m.color.copy(teeShadow); for (const o of folds) o.material = m; }
  // painted legs and shorts (legs.js: R and B channels are lines, G is the shadow shape)
  hero.traverse((o) => {
    const P = o.material?.userData?.paint;
    if (!P || P.styled) return;
    P.styled = true;
    const c = P.uPaint.value.image, g = c.getContext('2d');
    g.save(); g.globalCompositeOperation = 'multiply';
    if (done.get(o.material) === 'skin') {
      // legs: keep the knee arc and the ankle bones, drop the calf, tendon and Achilles lines (y 0.14 to 0.44 m)
      const row = (y) => (1 - (y - 0.03) / 0.77) * c.height;
      g.fillStyle = '#00ffff'; g.fillRect(0, row(0.44), c.width, row(0.14) - row(0.44));
      P.uColR.value.copy(INK.skin); P.uColB.value.copy(INK.skin); P.uColG.value.copy(o.material.userData.uniforms.uShadow.value);
    } else {
      // shorts: fold shapes stay as the one shadow tone, the thin ink (stitch, pockets, fly, seams) goes
      g.fillStyle = '#ffff00'; g.fillRect(0, 0, c.width, c.height);
      const sh = o.material.userData.uniforms.uShadow.value;
      P.uColR.value.copy(sh); P.uColG.value.copy(sh);
    }
    g.restore();
    P.uPaint.value.needsUpdate = true;
  });
  // line weight: the shared regime scales with (frame height / refH) ^ distExp. Thinner toward the key, heavier underneath.
  outlineUniforms.uInkRefH.value = LINE.refFrameH * Math.pow(1 / S.ink, 1 / LINE.distExp);
  outlineUniforms.uInkLight.value = S.inkLightThin ?? LINE.lightThin;
  outlineUniforms.uInkUnder.value = S.inkUnder ?? LINE.underBoost;
  if (typeof window !== 'undefined') window.__style = report;
}
function flatInk(m, ink, clones) {
  const key = m.uuid + ':' + ink.getHexString();
  if (!clones.has(key)) { const c = m.clone(); c.onBeforeCompile = m.onBeforeCompile; c.customProgramCacheKey = m.customProgramCacheKey; c.color.copy(ink); clones.set(key, c); }
  return clones.get(key);
}

// ?lookref=07 : the look target beside the live frame, both at the same size
const REFS = { '00': '00-current-render.png', '01': '01-clean-tv.png', '02': '02-soft-painted-film.png', '03': '03-shonen-contrast.png', '04': '04-pastel-light-novel.png',
  '05': '05-90s-cel.png', '06': '06-game-cel-3d.png', '07': '07-coloured-line-tinted-shadow.png', '08': '08-graphic-flat.png' };
export function mountLookRef(id) {
  const file = REFS[id];
  const canvas = document.getElementById('c');
  if (!file || !canvas || document.body.classList.contains('snap')) return;
  const css = document.createElement('style');
  css.textContent = `#lookrow{display:flex;gap:8px;align-items:flex-start;justify-content:center;flex-wrap:wrap}
  #lookrow figure{margin:0;text-align:center;color:#bbb;font-size:13px}
  body.shot #lookrow canvas, #lookrow img{width:min(calc(50vw - 16px), calc((100vh - 200px) * 16 / 9));height:auto;aspect-ratio:16 / 9;display:block;border-radius:6px;object-fit:cover}
  @media (max-width: 900px){ body.shot #lookrow canvas, #lookrow img{width:calc(100vw - 20px)} }`;
  document.head.append(css);
  const row = document.createElement('div'); row.id = 'lookrow';
  canvas.before(row);
  const a = document.createElement('figure'), b = document.createElement('figure');
  a.append(canvas); a.insertAdjacentHTML('beforeend', '<figcaption>live 3D hero</figcaption>');
  b.innerHTML = `<img src="/looks/${file}" alt="look ${id}"><figcaption>look ${id} (target)</figcaption>`;
  row.append(a, b);
}
