// OWNER: mouth agent. Mouth placement, patch, drawing ("atlas" cells drawn in code) and mouth/viseme state.
// head.js only calls buildMouth(); expressions.js picks a cell from MOUTH_CELLS and calls mouth.userData.set().
import { COLORS, FACE } from '../../spec.js';
import { makeCanvasTex, conformPatch, decal, toLocalY, hex, INK, SKIN_SH } from './decal.js';

// ---------------------------------------------------------------- placement (edit these to move the mouth)
export const MOUTH_PLACE = {
  x: 0.0024,                        // master: mouth centre slightly to picture right
  y: toLocalY(FACE.eyeY) - 0.0684,  // head-local y of the mouth line (master)
};
export const MOUTH_PATCH = { w: 0.09, h: 0.04 };

// Mouth cells (the "atlas"): parameters for drawMouth(), keyed by VRM preset name.
export const MOUTH_CELLS = {
  neutral: { smile: 0.55, open: 0, width: 1, round: 0 },
  aa: { smile: 0.1, open: 0.95, width: 0.8, round: 0.1 },
  ih: { smile: 0.25, open: 0.32, width: 1.0, round: 0 },
  ou: { smile: 0, open: 0.45, width: 0.5, round: 1 },
  ee: { smile: 0.35, open: 0.4, width: 1.05, round: 0 },
  oh: { smile: 0, open: 0.7, width: 0.62, round: 0.75 },
  happy: { smile: 1.1, open: 0, width: 1.05, round: 0 },
  sad: { smile: -0.55, open: 0, width: 0.85, round: 0 },
  angry: { smile: -0.3, open: 0, width: 0.8, round: 0 },
  relaxed: { smile: 0.75, open: 0, width: 1, round: 0 },
  surprised: { smile: 0, open: 0.5, width: 0.5, round: 0.9 },
};

/** Mouth. smile (negative = frown), open 0..1, width, round 0..1 (toward an O). */
export function drawMouth(ctx, { smile = 0.55, open = 0, width = 1, round = 0 } = {}) {
  const W = ctx.canvas.width, Hh = ctx.canvas.height;
  ctx.clearRect(0, 0, W, Hh);
  const cx = W / 2, cy = Hh * 0.42;
  const hw = W * (open > 0.05 ? 0.16 : 0.383) * width;
  const lift = Hh * 0.075 * smile; // negative smile = frown
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  if (open > 0.05) {
    // open mouth: dark interior with ink rim; round > 0 morphs toward an O (ou / oh)
    const rw = hw * (1 - 0.55 * round), depth = Hh * 0.46 * open;
    const P = new Path2D();
    P.moveTo(cx - rw, cy - lift * (1 - round));
    P.bezierCurveTo(cx - rw * 0.6, cy - depth * 0.35 * round, cx + rw * 0.6, cy - depth * 0.35 * round, cx + rw, cy - lift * (1 - round));
    P.bezierCurveTo(cx + rw * (0.9 - 0.2 * round), cy + depth, cx - rw * (0.9 - 0.2 * round), cy + depth, cx - rw, cy - lift * (1 - round));
    P.closePath();
    ctx.fillStyle = hex(COLORS.mouth[1]); ctx.fill(P);
    // tongue hint at the bottom
    ctx.save(); ctx.clip(P);
    ctx.fillStyle = hex(COLORS.mouth[0]);
    ctx.beginPath(); ctx.ellipse(cx, cy + depth * 0.95, rw * 0.6, depth * 0.45, 0, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    ctx.strokeStyle = INK; ctx.lineWidth = Hh * 0.045; ctx.stroke(P);
    return;
  }
  ctx.strokeStyle = INK;
  ctx.lineWidth = Hh * 0.055;
  ctx.beginPath();
  ctx.moveTo(cx - hw, cy - lift);
  ctx.quadraticCurveTo(cx - hw * 0.2, cy + lift * 0.9, cx + hw * 0.1, cy + lift * 0.55);
  ctx.quadraticCurveTo(cx + hw * 0.6, cy + lift * 0.1, cx + hw, cy - lift * 1.1);
  ctx.stroke();
  // lower lip: a small soft shadow shape below the centre (master)
  ctx.fillStyle = SKIN_SH;
  ctx.beginPath();
  ctx.moveTo(cx - W * 0.11, cy + Hh * 0.33);
  ctx.quadraticCurveTo(cx, cy + Hh * 0.27, cx + W * 0.11, cy + Hh * 0.33);
  ctx.quadraticCurveTo(cx, cy + Hh * 0.47, cx - W * 0.11, cy + Hh * 0.33);
  ctx.fill();
}

/** The mouth decal. userData.set({ smile, open, width, round }). */
export function buildMouth() {
  const t = makeCanvasTex(256, 128);
  const st = { ...MOUTH_CELLS.neutral };
  drawMouth(t.ctx, st);
  const geo = conformPatch(MOUTH_PLACE.x, MOUTH_PLACE.y, MOUTH_PATCH.w, MOUTH_PATCH.h, 28, 12, 0.0007);
  const m = decal('mouth', geo, t.tex, 0);
  m.userData.set = (o = {}) => { Object.assign(st, o); drawMouth(t.ctx, st); t.tex.needsUpdate = true; };
  return m;
}
