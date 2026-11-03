// Cel shading with EXACT lit/shadow colours (one hard shadow tone) + ink outlines (inverted hull).
// Built on MeshToonMaterial so skinning and morph targets keep working in later phases.
import * as THREE from 'three';
import { COLORS, LINE } from './spec.js';

const lightDirWorld = new THREE.Vector3(0.45, 0.75, 0.6).normalize(); // key light: front, high, from picture right
const shared = { uLightDirView: { value: new THREE.Vector3() } };

// Call every frame before render.
export function updateToon(camera) {
  shared.uLightDirView.value.copy(lightDirWorld).transformDirection(camera.matrixWorldInverse);
}
export function setLightDir(x, y, z) { lightDirWorld.set(x, y, z).normalize(); }

/** Two-tone cel material. pair = [litHex, shadowHex]. threshold: higher = more shadow. */
export function toon(pair, { threshold = 0.18, side = THREE.FrontSide } = {}) {
  const [lit, shadow] = Array.isArray(pair) ? pair : [pair, pair];
  const m = new THREE.MeshToonMaterial({ color: lit, side });
  m.userData.uniforms = {
    uLit: { value: new THREE.Color(lit) },
    uShadow: { value: new THREE.Color(shadow) },
    uThresh: { value: threshold },
  };
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, m.userData.uniforms, shared);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>
        uniform vec3 uLit; uniform vec3 uShadow; uniform float uThresh; uniform vec3 uLightDirView;`)
      .replace('#include <opaque_fragment>', `
        float ndl = dot(normalize(normal), normalize(uLightDirView));
        float k = smoothstep(uThresh - 0.015, uThresh + 0.015, ndl);
        gl_FragColor = vec4(mix(uShadow, uLit, k), diffuseColor.a);`);
  };
  m.customProgramCacheKey = () => 'toon2';
  return m;
}

/** Flat colour, no shading (eyes, mouth interior, shines, decals). */
export function flat(hex, opts = {}) {
  return new THREE.MeshBasicMaterial({ color: hex, ...opts });
}

const outlineMats = new Map();
function outlineMat(thickness) {
  if (outlineMats.has(thickness)) return outlineMats.get(thickness);
  const m = new THREE.MeshBasicMaterial({ color: COLORS.line, side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uThick = { value: thickness };
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nuniform float uThick;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed += normalize(normal) * uThick; // phase 2 (skinning): switch to skinned normal');
  };
  m.customProgramCacheKey = () => 'outline' + thickness;
  outlineMats.set(thickness, m);
  return m;
}

/** Adds an ink outline shell to a mesh (same geometry, pushed out along normals, back faces only).
 *  Geometry needs smooth normals (merge vertices) or the shell cracks at hard edges. */
export function outline(mesh, thickness = LINE.body) {
  const shell = new THREE.Mesh(mesh.geometry, outlineMat(thickness));
  shell.name = (mesh.name || 'mesh') + ':outline';
  shell.renderOrder = mesh.renderOrder - 1;
  mesh.add(shell);
  return mesh;
}

/** Convenience: toon mesh with outline. */
export function inked(geometry, pair, thickness = LINE.body, matOpts) {
  const mesh = new THREE.Mesh(geometry, toon(pair, matOpts));
  return outline(mesh, thickness);
}
