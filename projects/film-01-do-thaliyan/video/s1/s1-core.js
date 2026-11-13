// Scene 1 picture cut: pure time -> state maths (no DOM). Shared by the composition (inlined by build_s1.py)
// and by tools/validate.mjs, so what is checked is exactly what is rendered.
// state(t) returns, per shot: op (0..1 opacity) and cam {cx, cy, z, r, s} (window centre in image fractions,
// zoom over cover-fit, turn in degrees, s = CSS scale of the layout box).
function S1Core(DATA) {
  var EPS = 1e-4; // frame times arrive as floats: run a hair ahead so a cut at frame n shows on frame n
  var clamp = function (v) { return v < 0 ? 0 : v > 1 ? 1 : v; };
  var lerp = function (a, b, u) { return a + (b - a) * u; };
  var sineIO = function (u) { return 0.5 - 0.5 * Math.cos(Math.PI * u); };
  function shotState(sh, t0) {
    var t = t0 + EPS, op;
    if (t < sh.in0 || t >= sh.hide) op = 0;
    else op = sh.in1 > sh.in0 ? clamp((t - sh.in0) / (sh.in1 - sh.in0)) : 1;
    var u = clamp((t - sh.cam0) / (sh.cam1 - sh.cam0));
    var a = sh.from, b = sh.to;
    // position: linear, or (tilt) eased over the first posFrac of the shot, then settled; zoom and turn always linear
    var up = sh.posEase === "sineIO" ? sineIO(clamp(u / sh.posFrac)) : u;
    var z = lerp(a.z, b.z, u);
    return { op: op, cx: lerp(a.cx, b.cx, up), cy: lerp(a.cy, b.cy, up), z: z, r: lerp(a.r || 0, b.r || 0, u), s: z / sh.M };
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
if (typeof module !== "undefined") module.exports = S1Core;
