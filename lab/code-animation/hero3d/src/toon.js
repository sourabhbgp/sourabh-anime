// Cel shading with EXACT lit/shadow colours (one cel tone) + ink outlines (inverted hull).
// Built on MeshToonMaterial so skinning and morph targets keep working in later phases.
// Round 4 (line art + skin agent): per-material ink colour, ink width that stays steady on screen across shots,
// width variation (thinner toward the light, heavier on undersides), skin gets a slightly soft cel edge, one soft
// (round 5: forehead shade is a soft band along the hairline, plus outer-cheek shade and the head's shadow on the neck)
// side shade toward the silhouette and a hair shade on the forehead. Old calls (toon(pair), outline(mesh, t),
// inked(geo, pair, t, opts)) keep working unchanged.
import * as THREE from 'three';
import { COLORS, LINE, ANCHORS } from './spec.js';

const lightDirWorld = new THREE.Vector3(0.45, 0.75, 0.6).normalize(); // key light: front, high, from picture right
const shared = {
  uLightDirView: { value: new THREE.Vector3() },
  // world -> head-local (origin at ANCHORS.headCenter). Phase 2: call setHeadMatrix(skull.matrixWorld) per frame.
  uHeadInv: { value: new THREE.Matrix4().makeTranslation(-ANCHORS.headCenter[0], -ANCHORS.headCenter[1], -ANCHORS.headCenter[2]) },
};

// Call every frame before render.
export function updateToon(camera) {
  shared.uLightDirView.value.copy(lightDirWorld).transformDirection(camera.matrixWorldInverse);
}
export function setLightDir(x, y, z) { lightDirWorld.set(x, y, z).normalize(); }
/** Phase 2: pass the head's world matrix (origin at the skull centre) so the forehead hair shade follows the head. */
export function setHeadMatrix(m4) { shared.uHeadInv.value.copy(m4).invert(); }

const isSkinPair = (lit) => new THREE.Color(lit).getHex() === new THREE.Color(COLORS.skin[0]).getHex();

/** Two-tone cel material. pair = [litHex, shadowHex]. threshold: higher = more shadow.
 *  Optional: soft (cel edge half-width in N.L; skin default 0.028, others 0.015), side (0..1 soft shade toward the
 *  silhouette, skin default 1), hairShade (0..1 forehead shade under the fringe, skin default 1). */
export function toon(pair, { threshold = 0.18, side = THREE.FrontSide, soft, sideShade, hairShade } = {}) {
  const [lit, shadow] = Array.isArray(pair) ? pair : [pair, pair];
  const skin = isSkinPair(lit);
  const m = new THREE.MeshToonMaterial({ color: lit, side });
  m.userData.isSkin = skin;
  m.userData.uniforms = {
    uLit: { value: new THREE.Color(lit) },
    uShadow: { value: new THREE.Color(shadow) },
    uMid: { value: new THREE.Color(skin ? COLORS.skinMid : shadow) },
    uThresh: { value: threshold },
    uSoft: { value: soft ?? (skin ? 0.028 : 0.015) },
    uSide: { value: sideShade ?? (skin ? 1 : 0) },
    uHairShade: { value: hairShade ?? (skin ? 1 : 0) },
    uHairCol: { value: new THREE.Color(skin ? COLORS.skinHairShade : shadow) },
    uIsFace: { value: 0 },
  };
  m.onBeforeCompile = (sh) => {
    // applyFaceShadow() (faceShadow.js) swaps the cache key: that is how we know this material is the face
    m.userData.uniforms.uIsFace.value = skin && m.customProgramCacheKey() !== 'toon5' ? 1 : 0;
    Object.assign(sh.uniforms, m.userData.uniforms, shared);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nuniform mat4 uHeadInv;\nvarying vec3 vHeadPos;')
      .replace('#include <project_vertex>', '#include <project_vertex>\nvHeadPos = (uHeadInv * modelMatrix * vec4(transformed, 1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>
        uniform vec3 uLit; uniform vec3 uShadow; uniform vec3 uMid; uniform float uThresh; uniform float uSoft;
        uniform float uSide; uniform float uHairShade; uniform vec3 uHairCol; uniform vec3 uLightDirView;
        uniform float uIsFace; uniform mat4 uHeadInv;
        varying vec3 vHeadPos;
        // neck cross-section from the body agent (head-local y): halfW, halfD, centre x, centre z
        vec4 neckAt(float y) {
          vec4 r = vec4(0.090, 0.056, 0.002, -0.010);
          r = mix(r, vec4(0.077, 0.050, 0.0035, -0.009), smoothstep(-0.159, -0.149, y));
          r = mix(r, vec4(0.066, 0.046, 0.0045, -0.008), smoothstep(-0.149, -0.137, y));
          r = mix(r, vec4(0.059, 0.043, 0.0045, -0.006), smoothstep(-0.137, -0.120, y));
          r = mix(r, vec4(0.054, 0.041, 0.003, -0.005), smoothstep(-0.120, -0.095, y));
          r = mix(r, vec4(0.045, 0.036, 0.001, -0.005), smoothstep(-0.095, -0.065, y));
          return r;
        }`)
      // NOTE: the gl_FragColor line below is matched verbatim by parts/head/faceShadow.js. Do not reword it.
      .replace('#include <opaque_fragment>', `
        float ndl = dot(normalize(normal), normalize(uLightDirView));
        float k = smoothstep(uThresh - uSoft, uThresh + uSoft, ndl);
        gl_FragColor = vec4(mix(uShadow, uLit, k), diffuseColor.a);
        {
          vec3 Nv = normalize(normal), Vv = normalize(vViewPosition);
          float ndl2 = dot(Nv, normalize(uLightDirView));
          vec3 hp = vHeadPos;
          vec3 Nh = normalize(mat3(uHeadInv) * (vec4(Nv, 0.0) * viewMatrix).xyz); // normal in head space
          float fres = 1.0 - clamp(dot(Nv, Vv), 0.0, 1.0);
          // one soft side shade (limbs, neck): toward the silhouette, only on the side away from the key light
          float away = smoothstep(0.62, 0.05, ndl2);
          float s = uSide * smoothstep(0.45, 0.95, fres) * away;
          // outer cheeks and temples (face only, both sides, master: about 1 cm wide): needs the surface to point
          // sideways in HEAD space and to be near the silhouette, so the side view's profile and cheek stay clean.
          // Fades out on the lower jaw (the master has no shade on the face side of the jaw).
          float cheek = uIsFace * uSide * smoothstep(0.45, 0.85, fres) * smoothstep(0.3, 0.75, abs(Nh.x)) * smoothstep(-0.085, -0.045, hp.y);
          // front view only: the wider band the master has (about 25 px). Off in side and 3/4, where it left a smudge.
          vec3 Vh = normalize(mat3(uHeadInv) * (vec4(Vv, 0.0) * viewMatrix).xyz); // to-camera direction in head space
          float front = smoothstep(0.8, 0.97, Vh.z); // 1 near the front view, 0 by 3/4
          float cheekY = smoothstep(-0.085, -0.045, hp.y);
          float cheekW = uIsFace * uSide * front * smoothstep(0.2, 0.62, fres) * smoothstep(0.25, 0.7, abs(Nh.x)) * cheekY;
          s = max(s, max(cheek, 0.8 * cheekW));
          gl_FragColor.rgb = min(gl_FragColor.rgb, mix(gl_FragColor.rgb, uMid, s));
          // picture-left temple: the face map leaves a light stripe inside the shadow there. Fill to one soft-edged tone.
          float temple = uIsFace * front * smoothstep(0.066, 0.074, -hp.x) * smoothstep(-0.075, -0.04, hp.y);
          gl_FragColor.rgb = min(gl_FragColor.rgb, mix(gl_FragColor.rgb, uShadow, temple));
          // forehead hair shade (face only): one soft band that runs parallel to the hairline (high in the middle,
          // falling toward the temples). No hard edge: a hard one reads as a second hairline in 3/4.
          float hairline = max(0.03, min(0.095, 0.115 - 1.02 * abs(hp.x))); // our fringe edge, measured in the match frame
          float hs = uHairShade * uIsFace * smoothstep(0.0, 0.03, hp.z) * smoothstep(hairline - 0.016, hairline - 0.002, hp.y);
          gl_FragColor.rgb = min(gl_FragColor.rgb, mix(gl_FragColor.rgb, uHairCol, hs * 0.8));
          // shadow the head casts on the neck (neck only): a wide V under the jaw, covering the upper neck, soft
          // lower edge, fading lighter downward. Master: apex about 4 cm under the chin, rising to the neck sides.
          // V measured on the master: apex 8 mm right of centre. Left arm rises to the neck edge; in the front view
          // the right arm drops to the collar instead (master); 3/4 and side keep the plain V.
          float ax = hp.x - 0.008;
          float nb = -0.171 + 1.02 * abs(ax);
          if (ax > 0.0) nb = mix(nb, -0.171 - 4.0 * ax, front * smoothstep(0.0, 0.03, hp.z));
          vec4 nk = neckAt(hp.y); // halfW, halfD, centre x, centre z
          float q = length(vec2((hp.x - nk.z) / nk.x, (hp.z - nk.w) / nk.y));
          float neckR = 1.0 - smoothstep(1.05, 1.3, q);
          float ns = uSide * (1.0 - uIsFace) * neckR * step(-0.245, hp.y) * smoothstep(nb - 0.01, nb + 0.012, hp.y);
          float fade = mix(0.72, 1.0, smoothstep(-0.165, -0.13, hp.y));
          gl_FragColor.rgb = min(gl_FragColor.rgb, mix(gl_FragColor.rgb, uShadow, ns * fade));
        }`);
  };
  m.customProgramCacheKey = () => 'toon5';
  return m;
}

/** Flat colour, no shading (eyes, mouth interior, shines, decals). */
export function flat(hex, opts = {}) {
  return new THREE.MeshBasicMaterial({ color: hex, ...opts });
}

// ------------------------------------------------------------------ ink outline
// Shared uniforms and GLSL so other shells (head.js variableOutline) can use the same line regime.
export const outlineUniforms = {
  uLightDirView: shared.uLightDirView,
  uInkRefH: { value: LINE.refFrameH }, // frame height (m) at which the thickness is used as given
  uInkDist: { value: LINE.distExp },   // 0 = constant in metres, 1 = constant on screen
  uInkLight: { value: LINE.lightThin }, // thinning toward the light (0..1)
  uInkUnder: { value: LINE.underBoost }, // extra weight where the surface faces down (jaw, hair underside)
};
/** Vertex GLSL: declarations (insert after #include <common>). */
export const outlineVertexCommon = `
uniform vec3 uLightDirView; uniform float uInkRefH; uniform float uInkDist; uniform float uInkLight; uniform float uInkUnder;
float inkScale(vec3 objPos, vec3 objNormal) {
  vec4 mv = modelViewMatrix * vec4(objPos, 1.0);
  float frameH = isOrthographic ? 2.0 / projectionMatrix[1][1] : 2.0 * max(-mv.z, 0.01) / projectionMatrix[1][1];
  float dist = pow(frameH / uInkRefH, uInkDist);
  vec3 nv = normalize(normalMatrix * objNormal);
  float lit = smoothstep(0.1, 0.85, dot(nv, normalize(uLightDirView)));
  float under = smoothstep(0.0, 0.5, -nv.y); // reaches the jaw corners, not only the chin underside
  return dist * (1.0 - uInkLight * lit) * (1.0 + uInkUnder * under);
}`;
/** Vertex GLSL: offset expression; use as  transformed += outlineOffset(thicknessExpr);  after #include <begin_vertex>. */
export const outlineVertexOffset = (thick) => `transformed += normalize(normal) * (${thick}) * inkScale(position, normal);`;

const outlineMats = new Map();
function outlineMat(thickness, color) {
  const key = thickness + ':' + color;
  if (outlineMats.has(key)) return outlineMats.get(key);
  const m = new THREE.MeshBasicMaterial({ color, side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, outlineUniforms);
    sh.uniforms.uThick = { value: thickness };
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nuniform float uThick;' + outlineVertexCommon)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n' + outlineVertexOffset('uThick') + ' // phase 2 (skinning): switch to skinned normal');
  };
  m.customProgramCacheKey = () => 'outline4';
  outlineMats.set(key, m);
  return m;
}

/** Adds an ink outline shell to a mesh (same geometry, pushed out along normals, back faces only).
 *  Geometry needs smooth normals (merge vertices) or the shell cracks at hard edges.
 *  opts.color: ink colour; default COLORS.lineSkinOuter on skin toon materials, else COLORS.line. */
export function outline(mesh, thickness = LINE.body, { color } = {}) {
  const c = color ?? (mesh.material?.userData?.isSkin ? COLORS.lineSkinOuter : COLORS.line);
  const shell = new THREE.Mesh(mesh.geometry, outlineMat(thickness, new THREE.Color(c).getHex()));
  shell.name = (mesh.name || 'mesh') + ':outline';
  shell.renderOrder = mesh.renderOrder - 1;
  mesh.add(shell);
  return mesh;
}

/** Convenience: toon mesh with outline. matOpts go to toon(); matOpts.lineColor sets the ink colour. */
export function inked(geometry, pair, thickness = LINE.body, matOpts = {}) {
  const { lineColor, ...rest } = matOpts || {};
  const mesh = new THREE.Mesh(geometry, toon(pair, rest));
  return outline(mesh, thickness, { color: lineColor });
}
