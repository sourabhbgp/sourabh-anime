// Round 3: match the master face. Maps the master image (public/ref/master.png, 623x623) onto our front view.
// Landmarks are pixel positions in the master image (x right, y down). Refine them if they are off; the
// orthographic 'match' camera is solved so the master's eye centres land on our FACE.eyeX / FACE.eyeY.
import { FACE } from './spec.js';

export const REF = {
  size: 623,
  eyeGold: [247, 282], // iris centre, picture left (character's right eye) (head agent, round 3: was 243,283)
  eyeBrown: [386, 282], // iris centre, picture right (was 388,283)
  chin: [318, 458],
};

/** Ortho frame (metres) for the match view: { cx, cy, half } so the image covers [cx-half, cx+half]. */
export function matchFrame() {
  const pxSpacing = REF.eyeBrown[0] - REF.eyeGold[0];
  const mPerPx = (2 * FACE.eyeX) / pxSpacing;
  const half = (REF.size / 2) * mPerPx;
  const midX = (REF.eyeGold[0] + REF.eyeBrown[0]) / 2;
  const midY = (REF.eyeGold[1] + REF.eyeBrown[1]) / 2;
  // image centre relative to the eye midpoint, in metres (y flipped)
  const cx = (REF.size / 2 - midX) * mPerPx;
  const cy = FACE.eyeY - (REF.size / 2 - midY) * mPerPx;
  return { cx, cy, half, mPerPx };
}

// Body reference (public/ref/body-front.png = model-sheet-v3 front view, padded). Scaled so the collar top and shorts hem line up with ours;
// the sheet head is larger than ours (5.5 vs 7.5 heads), so compare torso, tee and arms, not the head. Tune the pixels if off.
export const REF_BODY = { w: 660, h: 1170, soleY: 1167, topY: 35, midX: 330, topWorld: 1.72 };
export function matchBodyFrame() {
  const r = REF_BODY;
  const mPerPx = r.topWorld / (r.soleY - r.topY);
  return { cx: (r.w / 2 - r.midX) * mPerPx, cy: (r.soleY - r.h / 2) * mPerPx, halfX: (r.w / 2) * mPerPx, halfY: (r.h / 2) * mPerPx, mPerPx };
}
