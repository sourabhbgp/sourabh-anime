// SDF-style face shadow map ("Genshin face shadow") for the skull's face region.
// Shader logic adapted from "Anime Style Face Shader" by Evident (evident0), Godot Shaders,
// https://godotshaders.com/shader/anime-style-face-shader/ (demo: github.com/evident0/Face_Toon_Shader), MIT licence.
// Same idea as NoiRC256/URPSimpleGenshinShaders (MIT). Changes: three.js GLSL injected into our toon material,
// light direction recovered from toon.js's view-space uniform, threshold map drawn in code (no painted masks),
// face mask per vertex so the face map fades into normal-based cel shading at the face edges.
//
// How it works: the face ignores its normals. A greyscale threshold map stores, per texel, how far around the
// head the key light may go before that texel turns dark. Each frame: head forward/right and the light are
// projected on the horizontal plane; RdotL picks the side (u is flipped so one half-face map serves both sides);
// the light angle becomes a 0..1 threshold; texel is lit when map > threshold. Light behind the face = all shadow.
import * as THREE from 'three';

/** Threshold map, u = 0 on the LIT side of the face, 1 on the far side. v = 0 chin, 1 forehead.
 *  Designed so the default key light (about 37 deg off the nose) shadows only the far cheek edge, a side light
 *  moves the terminator to the nose line, and a small nose-side shadow appears once the light passes ~45 deg. */
export function makeFaceShadowMap(W = 256, H = 128) {
  const cv = document.createElement('canvas');
  cv.width = W; cv.height = H;
  const ctx = cv.getContext('2d');
  const img = ctx.createImageData(W, H);
  for (let j = 0; j < H; j++) {
    const v = 1 - j / (H - 1);
    for (let i = 0; i < W; i++) {
      const u = i / (W - 1);
      let m = 1 - Math.pow(u, 14); // round 5b: a narrow side shade along the far face edge (master)
      // terminator bends toward the far side under the eye (lit cheek triangle), back in at the jaw
      m += 0.05 * Math.exp(-((v - 0.48) ** 2) / 0.02) * (u > 0.5 ? 1 : 0);
      // nose-side shadow: just past the nose on the far side, around nose height
      const dn = ((u - 0.56) / 0.035) ** 2 + ((v - 0.42) / 0.07) ** 2;
      m -= 0.42 * Math.exp(-dn);
      m = Math.min(1, Math.max(0, m));
      const k = (j * W + i) * 4;
      img.data[k] = img.data[k + 1] = img.data[k + 2] = Math.round(m * 255);
      img.data[k + 3] = 255;
    }
  }
  ctx.putImageData(img, 0, 0);
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.NoColorSpace;
  tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping;
  return tex;
}

/** Turns a toon() material into a face-map material. Geometry needs aFaceUV (vec2) and aFaceMask (float). */
export function applyFaceShadow(mat, mesh) {
  const u = {
    uFaceMap: { value: makeFaceShadowMap() },
    uHeadFwd: { value: new THREE.Vector3(0, 0, 1) },
    uHeadRight: { value: new THREE.Vector3(1, 0, 0) },
  };
  const orig = mat.onBeforeCompile;
  mat.onBeforeCompile = (sh, r) => {
    orig(sh, r);
    Object.assign(sh.uniforms, u);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nattribute vec2 aFaceUV; attribute float aFaceMask;\nvarying vec2 vFaceUV; varying float vFaceMask;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvFaceUV = aFaceUV; vFaceMask = aFaceMask;');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>\nuniform sampler2D uFaceMap; uniform vec3 uHeadFwd; uniform vec3 uHeadRight;\nvarying vec2 vFaceUV; varying float vFaceMask;')
      .replace('gl_FragColor = vec4(mix(uShadow, uLit, k), diffuseColor.a);', `
        vec3 Lw = normalize((vec4(uLightDirView, 0.0) * viewMatrix).xyz); // view -> world (toward the light)
        vec2 F2 = normalize(uHeadFwd.xz), R2 = normalize(uHeadRight.xz), L2 = normalize(Lw.xz + 1e-5);
        float FdotL = dot(F2, L2), RdotL = dot(R2, L2);
        vec2 fuv = RdotL > 0.0 ? vec2(1.0 - vFaceUV.x, vFaceUV.y) : vFaceUV;
        float ang = acos(clamp(RdotL, -1.0, 1.0)) / PI * 2.0;
        float thr = RdotL > 0.0 ? 1.0 - ang : ang - 1.0;
        float mv = texture2D(uFaceMap, fuv).r;
        float kf = smoothstep(thr - 0.07, thr + 0.07, mv) * step(0.0, FdotL); // soft edge
        float kk = smoothstep(0.42, 0.58, mix(k, kf, vFaceMask)); // two-tone, edge softened to match the skin (round 4b)
        // round 5b: with the key light near the front the face band is only a light side shade (master #ce895b),
        // not the full shadow tone; a side or back light still gives the full shadow
        kk = max(kk, 0.75 * vFaceMask * step(0.0, FdotL) * (1.0 - smoothstep(0.5, 0.8, thr)));
        gl_FragColor = vec4(mix(uShadow, uLit, kk), diffuseColor.a);`);
  };
  mat.customProgramCacheKey = () => 'toonFaceMap';
  const q = new THREE.Quaternion();
  mesh.onBeforeRender = () => {
    mesh.getWorldQuaternion(q);
    u.uHeadFwd.value.set(0, 0, 1).applyQuaternion(q);
    u.uHeadRight.value.set(1, 0, 0).applyQuaternion(q);
  };
  return u;
}
