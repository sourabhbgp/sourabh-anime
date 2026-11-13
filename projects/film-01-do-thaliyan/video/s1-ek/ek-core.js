// Scene 1 e-konte animatic: pure time -> state maths (no DOM). Shared by the composition (inlined by build_ek.py)
// and by tools/validate.mjs, so what is checked is exactly what is rendered.
// A "shot" here is one PANEL of a cut. All panels of a cut share the cut's camera (same keyframes, same span),
// so the move continues across the panel dissolves.
// shotState(sh, t): op (0..1 opacity), cx, cy (window centre in image fractions), z (zoom over cover-fit),
// r (turn in degrees), s (CSS scale of the layout box).
function EkCore(DATA) {
  var EPS = 1e-4; // frame times arrive as floats: run a hair ahead so a cut at frame n shows on frame n
  var clamp = function (v) { return v < 0 ? 0 : v > 1 ? 1 : v; };
  var lerp = function (a, b, u) { return a + (b - a) * u; };
  function shotState(sh, t0) {
    var t = t0 + EPS, op;
    if (t < sh.in0 || t >= sh.hide) op = 0;
    else op = sh.in1 > sh.in0 ? clamp((t - sh.in0) / (sh.in1 - sh.in0)) : 1;
    var u = clamp((t - sh.cam0) / (sh.cam1 - sh.cam0)), kf = sh.kf, i = 0;
    while (i < kf.length - 2 && u > kf[i + 1].u) i++;
    var a = kf[i], b = kf[i + 1], v = clamp((u - a.u) / (b.u - a.u));
    var z = lerp(a.z, b.z, v);
    return { op: op, cx: lerp(a.cx, b.cx, v), cy: lerp(a.cy, b.cy, v), z: z, r: lerp(a.r, b.r, v), s: z / sh.M };
  }
  // image-layout coordinates (px in the Wl x Hl box) seen at the four screen corners
  function corners(sh, st) {
    var rad = -st.r * Math.PI / 180, c = Math.cos(rad), s = Math.sin(rad), out = [];
    [[-960, -540], [960, -540], [960, 540], [-960, 540]].forEach(function (p) {
      var x = (p[0] * c - p[1] * s) / st.s, y = (p[0] * s + p[1] * c) / st.s;
      out.push([st.cx * sh.Wl + x, st.cy * sh.Hl + y]);
    });
    return out;
  }
  return { shotState: shotState, corners: corners, EPS: EPS };
}
if (typeof module !== "undefined") module.exports = EkCore;
