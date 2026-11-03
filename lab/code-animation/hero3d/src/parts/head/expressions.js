// Expression and viseme hooks named after the VRM 1.0 presets
// (https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md):
//   lip sync: aa ih ou ee oh   blink: blink blinkLeft blinkRight   emotion: happy angry sad relaxed surprised
//   gaze: lookUp lookDown lookLeft lookRight   neutral
// Phase 1: these drive the drawn features (mouth shape redraw = an "atlas" cell, eye open, brow height/bend).
// Phase 2 can add jaw/cheek morph targets under the same names without changing callers.
// Mouth is binary like anime (strongest viseme wins, held on 2s by the caller); emotions blend.

// Mouth cells (the "atlas"): parameters for drawMouth().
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
const VISEMES = ['aa', 'ih', 'ou', 'ee', 'oh'];
const EMOTIONS = ['happy', 'angry', 'sad', 'relaxed', 'surprised'];
// Emotion effects: eye open multiplier, brow lift (m), brow bend (inner up > 0)
const EMO = {
  happy: { eye: 0.55, lift: 0.002, bend: 0.2 },
  angry: { eye: 0.85, lift: -0.004, bend: -1.0 },
  sad: { eye: 0.8, lift: 0.001, bend: 1.0 },
  relaxed: { eye: 0.72, lift: 0, bend: 0 },
  surprised: { eye: 1.0, lift: 0.006, bend: 0.3 },
};

export const PRESETS = ['neutral', ...VISEMES, 'blink', 'blinkLeft', 'blinkRight', ...EMOTIONS,
  'lookUp', 'lookDown', 'lookLeft', 'lookRight'];

/** parts: { eyeL, eyeR, browL, browR, mouth } (objects with userData.set). Returns the API placed on head.userData. */
export function makeExpressionAPI(parts) {
  const w = Object.fromEntries(PRESETS.map((k) => [k, 0]));
  function apply() {
    // mouth: strongest viseme wins (binary), else strongest emotion, else neutral
    let cell = 'neutral', best = 0.3;
    for (const v of VISEMES) if (w[v] > best) { best = w[v]; cell = v; }
    if (cell === 'neutral') { best = 0.3; for (const e of EMOTIONS) if (w[e] > best) { best = w[e]; cell = e; } }
    parts.mouth.userData.set(MOUTH_CELLS[cell]);
    // eyes and brows: blended
    let eyeMul = 1, lift = 0, bend = 0;
    for (const e of EMOTIONS) {
      eyeMul *= 1 - w[e] * (1 - EMO[e].eye);
      lift += w[e] * EMO[e].lift; bend += w[e] * EMO[e].bend;
    }
    const gazeX = w.lookRight - w.lookLeft, gazeY = w.lookUp - w.lookDown;
    parts.eyeL.userData.set({ open: eyeMul * (1 - Math.max(w.blink, w.blinkLeft)), gazeX, gazeY });
    parts.eyeR.userData.set({ open: eyeMul * (1 - Math.max(w.blink, w.blinkRight)), gazeX, gazeY });
    for (const s of ['L', 'R']) {
      const b = parts['brow' + s];
      b.position.y = lift;
      b.userData.set({ bend });
    }
  }
  return {
    presets: PRESETS,
    weights: w,
    /** setExpression('aa', 1); setExpression('happy', 0.6) */
    setExpression(name, value) {
      if (!(name in w)) throw new Error('unknown expression ' + name);
      w[name] = Math.min(1, Math.max(0, value));
      apply();
    },
    reset() { for (const k in w) w[k] = 0; apply(); },
    apply,
  };
}
