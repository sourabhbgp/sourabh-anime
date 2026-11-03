// Procedural anime eye as a GLSL ShaderMaterial (resolution independent, blink and gaze are uniforms).
// Adapted from AnimuEyes by Francesco149, https://github.com/Francesco149/AnimuEyes (AnimuEyes.shader),
// public domain (UNLICENSE). Ported from Godot shading language to three.js GLSL; changes:
//   - one eye per material (no uvArea / dist / brow), UV flipped to Godot's y-down convention
//   - anti-aliasing from screen-space derivatives (fwidth) instead of the camera-distance dScale
//   - split into two layers: 0 = eyeball (white, iris, pupil, shading, highlights), 1 = lid (lash line + lower line)
//   - our own shape constants (19-year-old boy: flatter top lid, thick upper lash, short outer flick)
// NOTE: experimental, only used with ?eyes=shader. border() and the uB1/uB2 uniforms are dead code kept for reference.
import * as THREE from 'three';

const frag = /* glsl */ `
uniform float uLayer;      // 0 ball, 1 lid
uniform float uFlip;       // 1 or -1: mirrors the eye (outer corner side)
uniform float uOpen;       // 1 open, 0 closed
uniform vec2  uLook;       // iris offset in eye units (x toward picture right, y up)
uniform vec2  uCenter;     // eye centre in eye-local units
uniform float uScale;      // eye-local units per patch UV
uniform vec3  uIris;
uniform vec3  uWhite;
uniform vec3  uWhiteShade;
uniform vec3  uLine;
uniform vec4  uTop;        // top lid ellipse (cx, cy, rx, ry), y down
uniform vec4  uBottom;     // bottom lid ellipse
uniform vec4  uIrisE;
uniform vec4  uPupilE;
uniform vec4  uB1; uniform vec4 uB1Fall; uniform float uB1Thick; uniform float uB1Rot; uniform float uB1FallAmt;
uniform vec4  uB2; uniform vec4 uB2Fall; uniform float uB2Thick; uniform float uB2Rot; uniform float uB2FallAmt;
uniform vec4  uRim1; uniform vec4 uRim2;
uniform vec4  uHighlightE;
uniform vec4  uFlickE; uniform float uFlickRot; uniform float uSq;
varying vec2 vUv;

float ellipse(vec2 c, vec2 r, vec2 uv) {
  float s = min(r.x, r.y);
  return length((c - uv) / r) * s - s;
}
float ellipse4(vec4 cr, vec2 uv) { return ellipse(cr.xy, cr.zw, uv); }
float rect(vec2 c, vec2 r, vec2 uv) { return length(max(abs(uv - c) - r, 0.0)); }
float smin(float a, float b, float k) {
  float h = clamp(0.5 + 0.5 * (b - a) / k, 0., 1.);
  return mix(b, a, h) - k * h * (1.0 - h);
}
float squaredEllipse(vec4 cr, vec2 uv, float sq) {
  return smin(ellipse4(cr, uv), rect(cr.xy, cr.zw * sq, uv), .3);
}
float hardEdge(float d) { float w = max(fwidth(d), 1e-5); return 1.0 - smoothstep(-0.5 * w, 0.5 * w, d); }
mat2 rotM(float deg) { float r = radians(deg); float s = sin(r), c = cos(r); return mat2(c, -s, s, c); }
vec2 rot(vec2 uv, float deg, vec2 o) { return (uv - o) * rotM(deg) + o; }
vec4 openDelta(float o) { return -(uBottom - uTop) * vec4(0, 1. - o, 0, 0); }
float shape(vec2 uv, float sq, float o) {
  return max(squaredEllipse(uTop + openDelta(o), uv, sq), squaredEllipse(uBottom, uv, sq));
}
float border(vec2 uv, vec4 ps, float rotDeg, vec4 fallEl, float thick, float sq, float fall, float o) {
  vec2 buv = rot((uv + ps.xy) / ps.zw, rotDeg, vec2(.5));
  float dShape = shape(buv, sq, o);
  float dFall = ellipse4(fallEl + openDelta(o), buv);
  float fa = 1.0 - smoothstep(0., fall, dFall);
  float th = thick * fa;
  float dB = abs(dShape - th) - th;
  return hardEdge(dB) * (1.0 - step(fa, 0.001));
}

void main() {
  vec2 uv = vec2(vUv.x, 1.0 - vUv.y);          // Godot y-down
  uv = (uv - 0.5) * uScale;
  uv.x *= uFlip;
  uv += uCenter;
  float o = clamp(uOpen, 0.0, 1.0);
  vec4 col = vec4(0.0);
  if (uLayer < 0.5) {
    float sh = hardEdge(shape(uv, uSq, o));
    vec4 irisE = uIrisE; irisE.xy += vec2(uLook.x * uFlip, -uLook.y);
    float dIris = squaredEllipse(irisE, uv, .2);
    float irisEdge = hardEdge(dIris);
    // darker top band inside the iris (lid shadow) and lighter lower crescent
    float dTopBand = squaredEllipse(irisE, uv + vec2(0., -.05), .2);
    float topBand = (1.0 - smoothstep(-.001, -.04, dTopBand)) * irisEdge;
    vec4 pE = uPupilE; pE.xy += irisE.xy;
    float pupil = hardEdge(ellipse4(pE, uv));
    float glow = (1.0 - smoothstep(0.0, 0.07, ellipse4(vec4(irisE.x, irisE.y + irisE.w * .45, irisE.z * .7, irisE.w * .35), uv))) * irisEdge;
    // white: shaded band under the upper lid
    float whiteShade = 1.0 - smoothstep(-0.02, 0.02, ellipse4(uTop + openDelta(o) + vec4(0., .07, 0., 0.), uv));
    vec3 c = mix(uWhite, uWhiteShade, 1.0 - whiteShade);
    c = mix(c, uIris, irisEdge);
    c = mix(c, uIris * 1.25 + 0.06, glow * .55);
    c = mix(c, uIris * .38, topBand);
    c = mix(c, uIris * .12, pupil);
    float rimRing = hardEdge(abs(dIris + .006) - .006);
    c = mix(c, uIris * .25, rimRing * irisEdge);
    // highlights (not mirrored: light from picture right)
    vec4 r1 = uRim1, r2 = uRim2;
    r1.x *= uFlip; r2.x *= uFlip;
    r1.xy += irisE.xy; r2.xy += irisE.xy;
    float h1 = hardEdge(ellipse4(r1, rot(uv, 25. * uFlip, r1.xy)));
    float h2 = hardEdge(ellipse4(r2, uv));
    c = mix(c, vec3(1.0), max(h1, h2) * irisEdge);
    col = vec4(c, sh);
  } else {
    // Our own lash construction (AnimuEyes' border() kept above for reference but its falloff was hard to steer):
    // upper lash = band just outside the top-lid ellipse, thicker toward the outer corner;
    // lower line = thin band outside the bottom-lid ellipse, outer half only.
    vec4 topE = uTop + openDelta(o);
    float dTop = squaredEllipse(topE, uv, uSq);
    float dBot = squaredEllipse(uBottom, uv, uSq);
    float outer = smoothstep(0.86, 0.18, uv.x);               // 1 at the outer corner
    float th = mix(0.022, 0.075, outer) * (0.6 + 0.4 * o);
    float lash = hardEdge(abs(dTop - th * 0.5 + 0.004) - th * 0.5) * hardEdge(dBot - 0.012);
    lash *= hardEdge(uv.x - 0.87) * hardEdge(0.1 - uv.x);
    float lower = hardEdge(abs(dBot - 0.006) - 0.0055) * hardEdge(dTop + 0.02) * (1.0 - smoothstep(0.4, 0.62, uv.x)) * step(0.17, uv.x);
    float b1 = lash, b2 = lower;
    vec4 fe = uFlickE + openDelta(o) * 0.35;
    float fl = hardEdge(ellipse4(fe, rot(uv, uFlickRot, fe.xy)));
    col = vec4(uLine, max(max(b1, b2), fl));
  }
  if (col.a < 0.003) discard;
  gl_FragColor = col;
  #include <colorspace_fragment>
}`;

const vert = /* glsl */ `
varying vec2 vUv;
void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`;

// Shape constants (eye-local units, y down). Tuned by eye for our hero; AnimuEyes defaults in comments.
export const EYE_PARAMS = {
  top: [0.48, 0.72, 0.62, 0.52], // AnimuEyes .444,.598,.5,.4
  bottom: [0.5, 0.29, 0.34, 0.36], // .49,.297,.3,.33
  iris: [0.5, 0.405, 0.185, 0.26], // .53,.35,.17,.236
  pupil: [0, 0.02, 0.065, 0.095],
  b1: [0.02, 0.016, 1.08, 1.1], b1Fall: [0.36, 0.1, 0.34, 0.14], b1Thick: 0.045, b1Rot: -3, b1FallAmt: 0.3,
  b2: [-0.04, 0.05, 0.92, 1.0], b2Fall: [0.42, 0.86, 0.035, 0.05], b2Thick: 0.011, b2Rot: 0, b2FallAmt: 0.2,
  rim1: [0.07, -0.09, 0.065, 0.048], // big highlight, relative to iris centre
  rim2: [-0.08, 0.11, 0.028, 0.022],
  flick: [0.155, 0.3, 0.07, 0.022], flickRot: -12,
  sq: 0.35,
  center: [0.5, 0.44],
  scale: 1.25,
};

export function eyeMaterial({ iris, white, whiteShade, line, flip = 1, layer = 0, shared }) {
  const P = EYE_PARAMS;
  const v4 = (a) => new THREE.Vector4(...a);
  const u = {
    uLayer: { value: layer },
    uFlip: { value: flip },
    uOpen: shared.uOpen,
    uLook: shared.uLook,
    uCenter: { value: new THREE.Vector2(...P.center) },
    uScale: { value: P.scale },
    uIris: { value: new THREE.Color(iris) },
    uWhite: { value: new THREE.Color(white) },
    uWhiteShade: { value: new THREE.Color(whiteShade) },
    uLine: { value: new THREE.Color(line) },
    uTop: { value: v4(P.top) }, uBottom: { value: v4(P.bottom) },
    uIrisE: { value: v4(P.iris) }, uPupilE: { value: v4(P.pupil) },
    uB1: { value: v4(P.b1) }, uB1Fall: { value: v4(P.b1Fall) }, uB1Thick: { value: P.b1Thick }, uB1Rot: { value: P.b1Rot }, uB1FallAmt: { value: P.b1FallAmt },
    uB2: { value: v4(P.b2) }, uB2Fall: { value: v4(P.b2Fall) }, uB2Thick: { value: P.b2Thick }, uB2Rot: { value: P.b2Rot }, uB2FallAmt: { value: P.b2FallAmt },
    uRim1: { value: v4(P.rim1) }, uRim2: { value: v4(P.rim2) },
    uHighlightE: { value: new THREE.Vector4(0.6, 0.6, 0.4, 0.3) },
    uFlickE: { value: v4(P.flick) }, uFlickRot: { value: P.flickRot }, uSq: { value: P.sq },
  };
  return new THREE.ShaderMaterial({
    uniforms: u, vertexShader: vert, fragmentShader: frag,
    transparent: true, depthWrite: false,
    polygonOffset: true, polygonOffsetFactor: -2 - layer, polygonOffsetUnits: -2 - layer,
  });
}
