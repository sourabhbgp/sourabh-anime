// S1-06 pilot: pure time -> state maths (no DOM), shared by the composition and tools/validate.mjs.
// A layer group with parallax factor f sees the mid camera's move f times as large, measured from its reference moment
// (C.ref: 0 = cut start, 0.5 = middle), where the layer sits exactly on the drawn picture.
function Core(C) {
  var EPS = 1e-3;
  var lerp = function (a, b, u) { return a + (b - a) * u; };
  // f = {x, y, z}: how much of the plate camera's sideways move, up-down move and push this layer takes
  function cam(u, f, ref) {
    ref = ref === undefined ? 0.5 : ref;
    u = u < 0 ? 0 : u > 1 ? 1 : u;
    var c = C.cam, zm = lerp(c.z[0], c.z[1], ref), cxm = lerp(c.cx[0], c.cx[1], ref), cym = lerp(c.cy[0], c.cy[1], ref);
    var z = lerp(c.z[0], c.z[1], u), cx = lerp(c.cx[0], c.cx[1], u), cy = lerp(c.cy[0], c.cy[1], u);
    return { z: zm * Math.pow(z / zm, f.z), cx: cxm + f.x * (cx - cxm), cy: cym + f.y * (cy - cym) };
  }
  function frame(t) { return Math.floor(t * C.fps + EPS); }
  function pick(list, fr) { var v = null; for (var i = 0; i < list.length; i++) if (fr >= list[i][0]) v = list[i][1]; return v; }
  function state(t) {
    var fr = frame(t), e = C.eyes, eye = null, eyeOp = 0;
    if (fr >= e.look) { eye = "look"; eyeOp = 1; } else if (fr === e.lookHalf) { eye = "half"; eyeOp = 1; }   // the eye move passes through one half-lid drawing
    for (var i = 0; i < e.blink.length; i++) if (fr === e.blink[i][0]) eye = e.blink[i][1];
    var b = C.breath, by = t > b.from ? -b.amp * (1 - Math.cos(2 * Math.PI * (t - b.from) / b.period)) : 0;
    return { fr: fr, amma: pick(C.amma, fr), eye: eye, eyeOp: eyeOp, hem: pick(C.hem, fr), breathY: by };
  }
  return { cam: cam, state: state, frame: frame, EPS: EPS };
}
if (typeof module !== "undefined") module.exports = Core;
