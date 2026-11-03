// OWNER: brows agent. Brow placement, patch, drawing and expression state (bend; the height offset is the
// object's position.y, driven by expressions.js). head.js only calls buildBrow(side).
// R = character's right = -X = picture LEFT in the front view (gold eye). L = +X (brown eye).
import { FACE } from '../../spec.js';
import { REF } from '../../refAlign.js';
import { makeCanvasTex, conformPatch, decal, toLocalY, INK } from './decal.js';

// Round 3: the brow outline is traced from the master (brand/characters/lead/master-face-phase2.png, 623 px) in
// MASTER PIXELS relative to that side's iris centre: dx = outward from the face centre, dy = up.
// One master pixel = M metres (the match view is solved on the eye spacing, see refAlign.js).
const M = (2 * FACE.eyeX) / (REF.eyeBrown[0] - REF.eyeGold[0]);

// Brown-eye brow (picture right), the fully visible one. Thick, low; the bottom edge is a straight line rising
// outward, the top edge rises to a flat peak at ~2/3 toward the outer end, then a short downward taper to a
// rounded tip. Inner end is a blunt wedge pointing down-inward.
const TOP = [[-47, 37], [-41, 41], [-35, 44], [-26, 48], [-16, 50.5], [-5, 54], [4, 56.5], [13, 58], [22, 59],
  [28, 59], [34, 56.2], [39.5, 53.2], [43.5, 50.5]];
const TIP = [46.5, 48.8];
const BOT = [[41.5, 48.3], [34, 49], [28, 49.5], [22, 49], [13, 47], [4, 44], [-5, 41], [-16, 38], [-26, 35],
  [-35, 32], [-41, 30.5]];
const INNER = [-47.5, 28.5];

// Gold-eye brow (picture left): in the master it sits a little lower and flatter and is a touch thinner (and a
// fringe strand crosses it; the hair agent draws that). Applied as a per-side reshape of the same outline.
const SIDE = {
  L: { dropIn: 0, dropOut: 0, thick: 1, innerTrim: 0 },
  R: { dropIn: 3.5, dropOut: 6.5, thick: 0.85, innerTrim: 3 },
};

// Patch: centred over the eye, tall enough for the expression bends.
const C_DY = 44; // patch centre, master px above the iris centre
export const BROW_PATCH = { w: 0.085, h: 0.06 };
export const BROW_PLACE = {
  x: FACE.eyeX,
  y: toLocalY(FACE.eyeY) + C_DY * M,
};

const IN_DX = INNER[0], OUT_DX = TIP[0];
const innerness = (dx) => Math.min(1, Math.max(0, (OUT_DX - dx) / (OUT_DX - IN_DX)));

/** Outline in master px for one side and expression. bend > 0 lifts the inner end (sad), < 0 lowers it (angry). */
function outline(side, bend, arch = 0, lift = 0) {
  const s = SIDE[side];
  const mid = (dx) => { // centre line of the brow at dx (for the thickness scale)
    const t = innerness(dx);
    return 33 + (53 - 33) * (1 - t);
  };
  const shape = ([dx, dy]) => {
    const t = innerness(dx);
    // per-side reshape (thickness about the centre line, drop lerped inner -> outer)
    const c = mid(dx);
    let y = c + (dy - c) * s.thick - (s.dropIn * t + s.dropOut * (1 - t));
    let x = dx + s.innerTrim * t * t;
    // expression: angry lowers the inner end along a straight slant (a frown) and pulls it a touch inward;
    // sad lifts the inner end above the outer one (the brow tilts the other way) and drops the tail a little;
    // arch (surprise, from the lift) bows the middle up.
    if (bend < 0) { y += bend * 11 * Math.pow(t, 1.3); x += bend * 2 * t; }
    else if (bend > 0) y += Math.pow(bend, 1.6) * (30 * Math.pow(t, 1.6) - 6 * (1 - t)); // small bends (happy) stay subtle
    y += arch * 6 * Math.sin(Math.PI * Math.min(1, t * 1.15)) + lift / M;
    return [x, y];
  };
  return {
    top: [INNER, ...TOP].map(shape),
    tip: shape(TIP),
    bot: [...BOT, INNER].map(shape),
  };
}

/** Draws the brow. Canvas: outer end LEFT, inner end RIGHT; mirror for the L side. */
export function drawBrow(ctx, { side = 'R', mirror = false, bend = 0, arch = 0, lift = 0 } = {}) {
  const W = ctx.canvas.width, Hh = ctx.canvas.height;
  ctx.clearRect(0, 0, W, Hh);
  ctx.save();
  if (mirror) { ctx.translate(W, 0); ctx.scale(-1, 1); }
  // master px -> canvas px
  const P = ([dx, dy]) => [(0.5 - (dx * M) / BROW_PATCH.w) * W, (0.5 - ((dy - C_DY) * M) / BROW_PATCH.h) * Hh];
  const o = outline(side, bend, arch, lift);
  // smooth open curve through the points, exact (sharp) at both ends
  const run = (pts) => {
    for (let i = 1; i < pts.length - 1; i++) {
      const a = P(pts[i]), b = P(pts[i + 1]);
      ctx.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2);
    }
    ctx.lineTo(...P(pts[pts.length - 1]));
  };
  ctx.fillStyle = INK;
  ctx.beginPath();
  ctx.moveTo(...P(o.top[0]));
  run([...o.top, o.tip]);
  run([o.tip, ...o.bot]);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

/** One brow decal. userData.set({ bend, arch }). expressions.js sets position.y (lift) before calling set();
 *  when arch is not passed it follows the lift (a raised brow also bows, as in surprise). */
export function buildBrow(side) {
  const R = side === 'R';
  const x = (R ? -1 : 1) * BROW_PLACE.x;
  const t = makeCanvasTex(512, 360);
  const st = { side, mirror: !R, bend: 0, arch: 0, lift: 0 };
  drawBrow(t.ctx, st);
  const geo = conformPatch(x, BROW_PLACE.y, BROW_PATCH.w, BROW_PATCH.h, 24, 14, 0.0008);
  const m = decal('brow' + side, geo, t.tex, 2);
  m.userData.set = (o = {}) => {
    Object.assign(st, o);
    // Lift is drawn INTO the texture, not done by moving the mesh: a mesh raised off its conformed spot sinks
    // into the brow ridge and the skin clips the brow's lower edge. So position.y (set by expressions.js) is
    // read as the lift, then reset to 0. Callers may also pass { lift } directly (metres).
    if (!('lift' in o)) st.lift = m.position.y;
    m.position.y = 0;
    if (!('arch' in o)) st.arch = Math.min(1, Math.max(0, ((st.lift || 0) - 0.002) / 0.004));
    drawBrow(t.ctx, st);
    t.tex.needsUpdate = true;
  };
  return m;
}
