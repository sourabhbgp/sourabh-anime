// chat-engine.js: deterministic helpers for the chat UI in chat-engine.css.
// Usage (inside a scene's single <script>, the runtime scopes each <script> separately,
// so paste this file above the scene code in the same block):
//   const tl = gsap.timeline({ paused: true });
//   const C = ChatEngine(tl, 3.637);             // scene duration from specs/<id>.json
//   C.typeText(el, "Hello", 0.3, 1.2);           // characters appear 0.3..1.2 s
//   C.streamWords(el, "A longer answer", 0.2, 0.9);
//   C.bubbleIn(el, 1.4);  C.tap(finger, ripple, x, y, 2.0);  C.dots([d1,d2,d3], 5, 6.6);
//   C.hl(span, 2.3, true);  C.hook(t => { ... pure function of time ... });
//   C.finish();                                  // adds the driver, renders t=0
//   register tl under the scene id on window.__timelines
// Every text state and hook is a pure function of timeline time, rendered by one driver
// tween spanning the whole scene, so any seek order gives the same frame.
function ChatEngine(tl, dur) {
  const GOLD = '#F2B33D', INK = '#EAF0F8';
  const texts = [], hooks = [];
  const E = { GOLD, INK };
  const clamp01 = v => Math.max(0, Math.min(1, v));
  E.clamp01 = clamp01;
  // state applied now and as a time-0 set (GSAP reverts zero-time sets on seek to 0)
  E.set0 = (el, v) => { gsap.set(el, v); tl.set(el, v, 0); };

  // text reveal: o.before shown before t0, o.clearAt/o.cleared swap the text out later
  E.typeText = (el, text, t0, t1, o = {}) => {
    texts.push({ el, text, t0, t1, mode: 'char', before: o.before || '', clearAt: o.clearAt, cleared: o.cleared || '' });
    return t1;
  };
  E.streamWords = (el, text, t0, t1, o = {}) => {
    texts.push({ el, text, words: text.split(' '), t0, t1, mode: 'word', before: o.before || '', clearAt: o.clearAt, cleared: o.cleared || '' });
    return t1;
  };
  E.hook = fn => hooks.push(fn);
  function render(t) {
    for (const s of texts) {
      let str;
      if (s.clearAt != null && t >= s.clearAt) str = s.cleared;
      else if (t < s.t0) str = s.before;
      else {
        const p = clamp01((t - s.t0) / (s.t1 - s.t0));
        str = s.mode === 'char' ? s.text.slice(0, Math.round(p * s.text.length))
                                : s.words.slice(0, Math.round(p * s.words.length)).join(' ');
      }
      if (s.el.__ceLast !== str) { s.el.textContent = str; s.el.__ceLast = str; }
    }
    for (const h of hooks) h(t);
  }
  E.finish = () => {
    const p = { t: 0 };
    tl.to(p, { t: dur - 0.005, duration: dur - 0.005, ease: 'none', onUpdate: () => render(p.t) }, 0);
    render(0);
  };

  // message entrance: rise + settle
  E.bubbleIn = (el, t, o = {}) => tl.fromTo(el,
    { autoAlpha: 0, y: o.y != null ? o.y : 60, scale: o.s != null ? o.s : 0.94 },
    { autoAlpha: 1, y: 0, scale: 1, duration: o.d || 0.5, ease: o.ease || 'expo.out',
      transformOrigin: o.origin || '50% 100%', immediateRender: o.ir != null ? o.ir : true }, t);

  // finger dot travels to (x,y) and presses at t, gold ripple from the contact point
  E.tap = (fg, rp, x, y, t, o = {}) => {
    const mv = o.move || 0.45;
    tl.to(fg, { x, y, duration: mv, ease: 'power3.inOut' }, t - mv - 0.03);
    tl.to(fg, { scale: 0.76, duration: 0.08, ease: 'power2.in' }, t - 0.06);
    tl.to(fg, { scale: 1, duration: 0.3, ease: 'back.out(2)' }, t + 0.04);
    tl.set(rp, { x, y }, t);
    tl.fromTo(rp, { scale: 0.35, opacity: 0.95 }, { scale: 2.5, opacity: 0, duration: 0.55, ease: 'power2.out', immediateRender: false }, t);
    return t;
  };

  // typing indicator: dots bounce with a finite, even number of half-cycles (ends at rest)
  E.dots = (els, t0, t1) => {
    els.forEach((el, i) => {
      const st = t0 + i * 0.12, span = t1 - st; if (span <= 0) return;
      const n = Math.max(1, Math.floor(span / 0.5)), d = Math.min(0.25, span / (2 * n));
      tl.to(el, { y: -12, opacity: 1, duration: d, ease: 'sine.inOut', yoyo: true, repeat: n * 2 - 1 }, st);
    });
  };

  // gold highlight on an inline span (colours only)
  E.hl = (el, t, on = true, d = 0.3) => tl.to(el, {
    color: on ? GOLD : INK, backgroundColor: on ? 'rgba(242,179,61,0.22)' : 'rgba(242,179,61,0)',
    duration: d, ease: 'power2.out' }, t);

  // caret blink as discrete sets between t0 and t1
  E.blink = (el, t0, t1, period = 0.5) => {
    for (let k = 0, t = t0; t < t1; k++, t = t0 + k * period / 2) tl.set(el, { opacity: k % 2 ? 1 : 0 }, t);
    tl.set(el, { opacity: 1 }, t1);
  };

  // slow hold drift
  E.drift = (el, t, d, v = {}) => tl.to(el, Object.assign({ scale: 1.02, duration: d, ease: 'sine.inOut' }, v), t);

  // square photo flight between two screen rects {x,y,w}; el is w0 x w0 at left/top 0
  E.fly = (el, a, b, t, d = 0.55) => {
    tl.set(el, { x: a.x, y: a.y, scale: 1, autoAlpha: 1 }, t);
    tl.to(el, { x: b.x, duration: d, ease: 'power2.inOut' }, t);
    tl.to(el, { y: b.y, duration: d, ease: 'back.in(1.4)' }, t);
    tl.to(el, { scale: b.w / a.w, duration: d, ease: 'power2.inOut' }, t);
    return t + d;
  };
  return E;
}
