// The photography pass of the shot: plate, shadow, cel, rim, grade, diffusion, grain. Works in display (sRGB) values, as a
// compositor would, on linear float targets.
import * as THREE from 'three';

const VERT = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
const SRGB = `vec3 toS(vec3 c){ c = max(c, 0.0); return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c)); }`;

export function makePost(renderer, S) {
  const W = S.w, H = S.h;
  const rt = (w, h, o = {}) => new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false, ...o });
  const bg = rt(W, H), chr = rt(W, H, { depthBuffer: true, samples: 4 }), sh = rt(W / 2, H / 2, { depthBuffer: false, samples: 4 });
  const shA = rt(W / 2, H / 2), shB = rt(W / 2, H / 2), comp = rt(W, H), blA = rt(W / 4, H / 4), blB = rt(W / 4, H / 4);
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2));
  quad.frustumCulled = false;
  const qs = new THREE.Scene(); qs.add(quad);
  const qc = new THREE.Camera();
  const pass = (mat, target) => { quad.material = mat; renderer.setRenderTarget(target); renderer.render(qs, qc); };
  const mat = (frag, uniforms) => new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: frag, uniforms, depthTest: false, depthWrite: false });

  const blur = mat(`uniform sampler2D t; uniform vec2 d; varying vec2 vUv;
    void main(){ vec4 c = texture2D(t, vUv) * 0.227027;
      c += (texture2D(t, vUv + d * 1.3846) + texture2D(t, vUv - d * 1.3846)) * 0.316216;
      c += (texture2D(t, vUv + d * 3.2308) + texture2D(t, vUv - d * 3.2308)) * 0.070270;
      gl_FragColor = c; }`, { t: { value: null }, d: { value: new THREE.Vector2() } });
  const doBlur = (src, a, b, px, w, h) => {
    blur.uniforms.t.value = src.texture; blur.uniforms.d.value.set(px / w, 0); pass(blur, a);
    blur.uniforms.t.value = a.texture; blur.uniforms.d.value.set(0, px / h); pass(blur, b);
  };

  const U = {
    tBg: { value: bg.texture }, tChar: { value: chr.texture }, tShadow: { value: shB.texture },
    uShadowCol: { value: new THREE.Vector3() }, uShadowAmt: { value: 0 }, uRimCol: { value: new THREE.Vector3() }, uRimAmt: { value: 0 },
    uRimDir: { value: new THREE.Vector2() }, uCharTint: { value: new THREE.Vector3() }, uChar: { value: 1 }, uBgSoft: { value: 0 },
    uDebug: { value: 0 }, uSoft: { value: 0 }, uContactAmt: { value: 0 }, uLift: { value: new THREE.Vector3() }, uLiftAmt: { value: 0 },
  };
  const compMat = mat(`${SRGB}
    uniform sampler2D tBg, tChar, tShadow; uniform vec3 uShadowCol, uRimCol, uCharTint, uLift; uniform float uShadowAmt, uRimAmt, uChar, uContactAmt, uLiftAmt, uDebug, uSoft; uniform vec2 uRimDir;
    varying vec2 vUv;
    void main(){
      vec3 b = toS(texture2D(tBg, vUv).rgb);
      vec2 so = vec2(1.0 / ${W}.0, 1.0 / ${H}.0) * uSoft; // his layer softened a touch, to the plate's edge width
      vec4 c = texture2D(tChar, vUv) * 0.36 + (texture2D(tChar, vUv + so) + texture2D(tChar, vUv - so) + texture2D(tChar, vUv + so * vec2(1.0, -1.0)) + texture2D(tChar, vUv + so * vec2(-1.0, 1.0))) * 0.16;
      float a = clamp(c.a, 0.0, 1.0) * uChar;
      // shadow: red = his cast shadow, mixed toward the plate's own violet shadow colour; green = the contact under a planted foot
      vec2 sg = clamp(texture2D(tShadow, vUv).rg, 0.0, 1.0) * uChar;
      b = mix(b, mix(uShadowCol, b * uShadowCol, 0.5), sg.r * uShadowAmt);
      b = mix(b, b * uShadowCol * 0.8, sg.g * uContactAmt);
      vec3 col = toS(c.rgb / max(c.a, 1e-4)) * uCharTint;
      col = mix(col, 1.0 - (1.0 - col) * (1.0 - uLift), uLiftAmt); // no near-black on the plate: his darks lift into its air
      // rim: the cel's edge on the light side, a thin hard band of the plate's light
      vec2 px = vec2(1.0 / ${W}.0, 1.0 / ${H}.0);
      float out1 = 1.0 - clamp(texture2D(tChar, vUv + uRimDir * px).a, 0.0, 1.0);
      float out2 = 1.0 - clamp(texture2D(tChar, vUv + uRimDir * px * 0.5).a, 0.0, 1.0);
      float rim = smoothstep(0.35, 0.65, max(out1, out2)) * uRimAmt;
      col = mix(col, uRimCol, rim);
      gl_FragColor = vec4(mix(b, col, a), 1.0);
      if (uDebug > 0.5) gl_FragColor = vec4(mix(vec3(sg, 0.0), vec3(1.0), a * 0.5), 1.0); // ?shadowview=1: the shadow matte
    }`, U);

  // Cast shadow, the way a TV compositor lays it in: his own silhouette laid over on the ground. A point H px above the
  // ground line lands H * shear px away (right and down, as the plate's painted shadows fall). Clean at any eye height:
  // a true ground projection seen from 1.4 m is a hairline.
  const shearMat = mat(`uniform sampler2D tChar; uniform vec2 uShear; uniform vec2 uAnchor; varying vec2 vUv; // uAnchor: ground line y = a + b * x (px, y up)
    void main(){
      vec2 p = vUv * vec2(${W}.0, ${H}.0); // px, y up
      float acc = 0.0;
      for (int i = 0; i < 6; i++) {
        float py = p.y + (float(i) - 2.5) / 6.0 * 2.0;
        float h = (uAnchor.x + uAnchor.y * p.x - py) / (uShear.y + uAnchor.y * uShear.x); // height above the ground line, px
        float sx = p.x - h * uShear.x;
        vec2 src = vec2(sx, uAnchor.x + uAnchor.y * sx + h);
        acc += h > 0.0 ? clamp(texture2D(tChar, src / vec2(${W}.0, ${H}.0)).a, 0.0, 1.0) : 0.0;
      }
      gl_FragColor = vec4(acc / 6.0, 0.0, 0.0, 1.0);
    }`, { tChar: { value: chr.texture }, uShear: { value: new THREE.Vector2() }, uAnchor: { value: new THREE.Vector2() } });

  const F = { t: { value: comp.texture }, tB: { value: blB.texture }, uDiff: { value: 0 }, uGrain: { value: 0 }, uVig: { value: 0 }, uSeed: { value: 0 }, uRaw: { value: 0 } };
  const finalMat = mat(`uniform sampler2D t, tB; uniform float uDiff, uGrain, uVig, uSeed, uRaw; varying vec2 vUv;
    float hash(vec2 p){ vec3 p3 = fract(vec3(p.xyx) * 0.1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
    void main(){
      vec3 c = texture2D(t, vUv).rgb;
      if (uRaw < 0.5) {
        vec3 g = texture2D(tB, vUv).rgb;
        vec3 scr = 1.0 - (1.0 - c) * (1.0 - g);      // diffusion: a soft copy screened over, lights bloom a little
        c = mix(c, scr, uDiff);
        c = mix(c, c * c * (3.0 - 2.0 * c), 0.35);    // hold the contrast the screen took away
        c = pow(c, vec3(1.0 + uDiff * 0.55));
        vec2 q = vUv - 0.5; c *= 1.0 - uVig * dot(q, q) * 2.2;
        vec2 gp = floor(gl_FragCoord.xy / 1.5);
        float n = hash(gp + uSeed * 17.0) + hash(gp * 1.7 + uSeed * 29.0) - 1.0;
        float l = dot(c, vec3(0.3, 0.59, 0.11));
        c += n * uGrain * (0.55 + 0.45 * (1.0 - l));
      }
      gl_FragColor = vec4(c, 1.0);
    }`, F);
  const copy = mat(`${SRGB} uniform sampler2D t; varying vec2 vUv; void main(){ gl_FragColor = vec4(toS(texture2D(t, vUv).rgb), 1.0); }`, { t: { value: bg.texture } });

  const clear = new THREE.Color(0, 0, 0);
  function render({ bgScene, bgCamera, frame, drawChar, drawContacts, anchor = [0, 0], raw = false, hideChar = false, debug = 0 }) {
    U.uDebug.value = debug;
    const old = renderer.getClearAlpha();
    renderer.setClearColor(clear, 0);
    renderer.setRenderTarget(bg); renderer.clear(); renderer.render(bgScene, bgCamera);
    const hasChar = !hideChar;
    if (hasChar) {
      renderer.setRenderTarget(chr); renderer.clear(); drawChar();
      shearMat.uniforms.uShear.value.set(...S.castShear); shearMat.uniforms.uAnchor.value.set(H - anchor[0], -anchor[1]); // anchor: y = a + b * x in px from the top
      pass(shearMat, sh);
      renderer.setRenderTarget(sh); drawContacts();
      doBlur(sh, shA, shB, S.shadowBlur ?? 1.0, W / 2, H / 2);
    }
    U.uChar.value = hasChar ? 1 : 0;
    U.uShadowCol.value.set(...S.shadowCol); U.uShadowAmt.value = S.shadowAmt;
    U.uRimCol.value.set(...S.rimCol); U.uRimAmt.value = raw ? 0 : S.rimAmt; U.uRimDir.value.set(...S.rimDir);
    U.uCharTint.value.set(...(raw ? [1, 1, 1] : S.charTint));
    U.uSoft.value = raw ? 0 : (S.charSoft ?? 0); U.uContactAmt.value = S.contactAmt ?? 0; U.uLift.value.set(...(S.charLift || [0, 0, 0])); U.uLiftAmt.value = raw ? 0 : (S.charLiftAmt ?? 0);
    pass(compMat, comp);
    doBlur(comp, blA, blB, 2.0, W / 4, H / 4);
    doBlur(blB, blA, blB, 2.0, W / 4, H / 4);
    F.uDiff.value = S.diffusion; F.uGrain.value = S.grain; F.uVig.value = S.vignette; F.uSeed.value = frame; F.uRaw.value = raw ? 1 : 0;
    pass(finalMat, null);
    renderer.setRenderTarget(null);
    renderer.setClearAlpha(old);
    void copy;
  }
  return { render, targets: { bg, chr, sh, comp } };
}
