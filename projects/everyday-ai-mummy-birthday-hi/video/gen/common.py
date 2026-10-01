FONTS = """        @font-face { font-family: "Baloo 2"; font-weight: 800; font-style: normal; src: url("assets/fonts/baloo2-latin-800.woff2") format("woff2"); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
        @font-face { font-family: "Baloo 2"; font-weight: 600; font-style: normal; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
"""

# ---------- shared CSS: shots, stickers, countdown chip, chat ----------
CSS = """        /* ==== mb shared look BEGIN (identical in 11-chatgpt, 12-step1, 13-tedha, 14-step2, 15-step3) ==== */
        .mb-stage, .mb-stage * { box-sizing: border-box; }
        .mb-stage { position: absolute; inset: 0; overflow: hidden; background: #1D140E; font-family: "Baloo 2", sans-serif; font-weight: 800; }
        .mb-shot { position: absolute; inset: 0; overflow: hidden; background: #1D140E; }
        .mb-cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
        .mb-cam img.panel { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }
        .mb-cam img.mouth { position: absolute; display: block; }
        /* stickers: Latin Hinglish, Baloo 2 800 */
        .mb-stk { position: absolute; display: flex; align-items: center; justify-content: center; white-space: nowrap;
          background: #FFFFFF; color: #2A1810; border: 7px solid #2A1810; border-radius: 30px; box-shadow: 10px 12px 0 #2A1810;
          font-family: "Baloo 2", sans-serif; font-weight: 800; }
        .mb-stk span { display: block; padding-top: 8px; }
        .mb-pill { position: absolute; left: 70px; top: 260px; width: 260px; height: 100px; display: flex; align-items: center; justify-content: center;
          background: #FFD23F; color: #2A1810; border: 7px solid #2A1810; border-radius: 50px; box-shadow: 8px 10px 0 #2A1810;
          font-family: "Baloo 2", sans-serif; font-weight: 800; font-size: 60px; line-height: 1; letter-spacing: 0.01em; white-space: nowrap; }
        .mb-pill span { display: block; padding-top: 9px; }
        /* countdown chip: x 640..920, y 255..395 (storyboard spec) */
        .cd-chip { position: absolute; left: 640px; top: 255px; width: 280px; height: 140px; border-radius: 28px; background: #D7263D; color: #FFFFFF;
          box-shadow: 0 10px 26px rgba(0,0,0,.42); font-family: "Baloo 2", sans-serif; font-weight: 800; text-align: center; transform-origin: 100% 0; }
        .cd-glow { position: absolute; left: -10px; top: -10px; right: -10px; bottom: -10px; border-radius: 36px; border: 6px solid rgba(255,90,100,.85); box-shadow: 0 0 28px rgba(255,40,60,.9); opacity: 0; }
        .cd-lbl { position: absolute; left: 0; right: 0; top: 16px; font-size: 36px; line-height: 1; letter-spacing: -0.02em; white-space: nowrap; }
        .cd-time { position: absolute; left: 0; right: 0; top: 54px; height: 76px; display: flex; justify-content: center; font-size: 62px; line-height: 76px; }
        .cd-time span { display: block; width: 37px; text-align: center; }
        .cd-time span.c { width: 18px; }
        /* chat: our own plain light UI, "ChatGPT" as plain grey text, no logo. Panel x 90..900, y 430..1440 */
        .ch-layer { position: absolute; inset: 0; overflow: hidden; }
        .ch-bg { position: absolute; inset: 0; overflow: hidden; }
        .ch-bg img { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; filter: blur(26px) saturate(1.05) brightness(0.55); }
        .ch-cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
        .ch-panel { position: absolute; left: 90px; top: 430px; width: 810px; height: 1010px; border-radius: 36px; overflow: hidden; background: #FFFFFF; box-shadow: 0 40px 90px rgba(0,0,0,.55); }
        .ch-head { position: absolute; z-index: 2; background: #FFFFFF; left: 0; right: 0; top: 0; height: 80px; border-bottom: 2px solid #EFEFEF; display: flex; align-items: center; justify-content: center; gap: 16px;
          font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 40px; line-height: 1; color: #7A7A7A; }
        .ch-head b { font-weight: 600; padding-top: 6px; }
        .ch-wave { display: flex; align-items: center; gap: 5px; height: 40px; }
        .ch-wave i { display: block; width: 9px; height: 40px; border-radius: 4px; background: #9A9A9A; transform: scaleY(0.25); }
        .ch-ub { position: absolute; right: 24px; top: 100px; width: 730px; padding: 14px 28px 8px; border-radius: 32px; background: #EFEFEF;
          font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 46px; line-height: 55px; color: #161616; }
        .ch-ans { position: absolute; left: 36px; width: 740px; font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 44px; line-height: 54px; color: #161616; }
        .ch-p { display: block; margin-bottom: 20px; }
        .ch-h { display: block; font-weight: 800; font-size: 46px; line-height: 58px; margin-bottom: 10px; color: #161616; }
        .ch-l { display: block; white-space: nowrap; }
        .ch-big { font-weight: 800; font-size: 54px; line-height: 70px; }
        .ch-fade { color: #8E8E8E; }
        .ch-dim { display: block; font-weight: 600; font-size: 36px; line-height: 46px; color: #A2A2A2; filter: blur(1.3px); white-space: nowrap; }
        .ch-step { display: block; font-weight: 800; font-size: 62px; line-height: 78px; color: #111111; white-space: nowrap; }
        .ch-hw { display: inline-block; position: relative; transform-origin: 0 60%; }
        .ch-bar { position: absolute; left: -8px; right: -8px; top: 5px; bottom: 1px; background: #FFE066; border-radius: 9px; transform-origin: 0 50%; transform: scaleX(0); }
        .ch-t { position: relative; }
        .ch-dots { position: absolute; left: 36px; width: 150px; height: 74px; border-radius: 37px; background: #F0F0F0; display: flex; align-items: center; justify-content: center; gap: 16px; }
        .ch-dots i { display: block; width: 20px; height: 20px; border-radius: 50%; background: #555555; }
        .ch-input { position: absolute; left: 28px; right: 28px; bottom: 26px; height: 84px; border-radius: 42px; background: #F4F4F4; border: 2px solid #E4E4E4; }
        /* ChatGPT's real time plan: a strip of its six time blocks, the active one gold, a red fill = time used (from the countdown) */
        .tp { position: absolute; left: 36px; width: 740px; height: 92px; }
        .tp-seg { position: absolute; top: 0; height: 92px; }
        .tp-seg b { position: absolute; left: 0; right: 0; top: 0; text-align: center; font-weight: 800; font-size: 32px; line-height: 40px; color: #9A9A9A; }
        .tp-seg i { position: absolute; left: 3px; right: 3px; top: 48px; height: 30px; border-radius: 15px; background: #ECECEC; }
        .tp-seg.on b { color: #2A1810; }
        .tp-seg.on i { background: #FFD23F; box-shadow: 0 0 0 3px #2A1810; }
        .tp-fill { position: absolute; left: 3px; top: 56px; height: 14px; width: 734px; border-radius: 7px; background: #D7263D; transform-origin: 0 50%; transform: scaleX(0.01); }
        .tp-pill { display: inline-block; padding: 10px 26px 4px; border-radius: 40px; background: #FFF1C2; border: 4px solid #2A1810; font-weight: 800; font-size: 50px; line-height: 62px; color: #2A1810; white-space: nowrap; transform-origin: 0 50%; }
        /* "55 min baad..." with a whipping clock (14-step2, 15-step3) */
        .bd-stk { left: 62px; top: 250px; width: 560px; height: 150px; justify-content: flex-start; gap: 14px; padding-left: 16px; font-size: 58px; line-height: 1; }
        .bd-clock { position: relative; flex: 0 0 108px; width: 108px; height: 108px; border-radius: 50%; background: #FFF4D6; border: 7px solid #2A1810; }
        .bd-clock i { position: absolute; display: block; border-radius: 4px; background: #2A1810; transform-origin: 50% 100%; }
        .bd-clock i.m { left: 43.5px; top: 8px; width: 7px; height: 39px; background: #D7263D; }
        .bd-clock i.h { left: 43px; top: 21px; width: 8px; height: 26px; }
        .bd-clock b { position: absolute; left: 41px; top: 41px; width: 12px; height: 12px; border-radius: 50%; background: #2A1810; }
        /* ==== mb shared look END ==== */
"""

CHIP_HTML = """          <div class="cd-chip" id="{S}-cd"><div class="cd-glow" id="{S}-cdglow"></div><div class="cd-lbl">Birthday khatam</div><div class="cd-time"><span id="{S}-cd0">5</span><span id="{S}-cd1">9</span><span class="c">:</span><span id="{S}-cd2">0</span><span id="{S}-cd3">0</span></div></div>"""

BAAD_HTML = """          <div class="mb-stk bd-stk" id="{S}-baad"><div class="bd-clock"><i class="h" id="{S}-bdh"></i><i class="m" id="{S}-bdm"></i><b></b></div><span>55 min baad...</span></div>"""

WAVE_HTML = """<div class="ch-wave" id="{S}-wave"><i></i><i></i><i></i><i></i><i></i></div>"""

PROMPT1 = "Mummy ka birthday bhool gaya, ek ghanta hai, dukaanein band. Ghar mein purana shaadi card, gift paper, ribbon aur sketch pen hai. Card kaise banaun? Step by step batao."

# ---------- shared JS ----------
JS = """          /* BEGIN lipflap */
          function lipflap(tl, ids, states, t0) {  // ids: [m0,m1,m2,m3] element ids; t0: scene time the line starts
            const el = ids.map((i) => document.querySelector('[id="' + i + '"]'));
            el.forEach((e, k) => gsap.set(e, { opacity: k === 0 ? 1 : 0 }));
            let prev = 0;
            states.forEach((s, f) => {
              if (s === prev) return;
              el.forEach((e, k) => tl.set(e, { opacity: k === s ? 1 : 0 }, t0 + f / 30));
              prev = s;
            });
            el.forEach((e, k) => tl.set(e, { opacity: k === 0 ? 1 : 0 }, Math.min(t0 + states.length / 30, DUR - 0.002)));  // rest after (clamped to the scene)
          }
          /* END lipflap */

          /* BEGIN countdown (identical in every scene; T = reel time) */
          // 60:00 at reel 0.00, one tick per second; flip to 05:00 at 47.55 and to 02:00 at 52.30 (0.35 s roll); 01:59 at 53.30
          function cdSecs(T) {
            const roll = (t0, a, b) => { const p = Math.min(1, Math.max(0, (T - t0) / 0.35)); return Math.round(a + (b - a) * (1 - Math.pow(1 - p, 3))); };
            if (T < 47.55) return 3600 - Math.floor(Math.max(0, T - 19.7) + 1e-6);
            if (T < 47.90) return roll(47.55, 3600 - Math.floor(47.55 - 19.7 + 1e-6), 300);
            if (T < 52.30) return 300 - Math.floor(T - 47.55 + 1e-6);
            if (T < 52.65) return roll(52.30, 300 - Math.floor(52.30 - 47.55 + 1e-6), 120);
            return Math.max(0, 120 - Math.floor(T - 52.30 + 1e-6));
          }
          function cdDigits(T) {
            const s = cdSecs(T), m = Math.floor(s / 60), r = s % 60;
            return [Math.floor(m / 10), m % 10, Math.floor(r / 10), r % 10].map(String);
          }
          const cdEls = [0, 1, 2, 3].map((k) => P("cd" + k));
          hook((t) => { const d = cdDigits(BS + t); cdEls.forEach((e, k) => { if (e.__v !== d[k]) { e.textContent = d[k]; e.__v = d[k]; } }); });
          // flips: a quick bump; from 53.30 full red with a pulse every second
          function cdFlip(T) { const t = T - BS; if (t < 0 || t > DUR - 0.4) return;
            tl.to(P("cd"), { scale: 1.1, rotation: -3, duration: 0.08, ease: "power2.out" }, t);
            tl.to(P("cd"), { scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.4)" }, t + 0.35); }
          set0(P("cd"), { scale: 1, rotation: 0 });
          set0(P("cdglow"), { opacity: 0 });
          cdFlip(47.55); cdFlip(52.30);
          for (let T = 53.30; T < BS + DUR - 0.05; T += 1) {
            const t = T - BS; if (t < 0) continue;
            tl.to(P("cdglow"), { opacity: 1, duration: 0.08, ease: "none" }, t);
            tl.to(P("cd"), { scale: 1.04, duration: 0.18, ease: "power2.out" }, t);
            tl.to(P("cd"), { scale: 1, duration: 0.3, ease: "sine.inOut" }, t + 0.2);
            tl.to(P("cdglow"), { opacity: 0.45, duration: 0.4, ease: "sine.inOut" }, t + 0.2);
          }
          if (BS >= 53.30) set0(P("cdglow"), { opacity: 0.6 });
          // time-plan strip fill (if the scene has one): minutes used, mapped onto ChatGPT's six blocks
          const TPB = [0, 5, 15, 30, 40, 50, 60];
          function tpFrac(T) { const m = (3600 - cdSecs(T)) / 60; let k = 0; while (k < 5 && m >= TPB[k + 1]) k++;
            return Math.max(0.012, (k + Math.min(1, (m - TPB[k]) / (TPB[k + 1] - TPB[k]))) / 6); }
          if (P("tpfill")) hook((t) => { P("tpfill").style.transform = "scaleX(" + tpFrac(BS + t).toFixed(4) + ")"; });
          /* END countdown */

          /* BEGIN chat voice wave (bars bounce while the ChatGPT voice speaks) */
          function chatWave(spans) {
            const w = P("wave"); if (!w) return;
            const bars = Array.from(w.children);
            hook((t) => {
              const on = spans.some((s) => t >= s[0] && t <= s[1]);
              bars.forEach((b, i) => {
                const v = on ? 0.3 + 0.7 * Math.abs(Math.sin(t * (9 + i * 1.7) + i * 1.3)) : 0.22 + 0.04 * Math.sin(t * 3 + i);
                b.style.transform = "scaleY(" + v.toFixed(3) + ")";
                b.style.backgroundColor = on ? "#2A2A2A" : "#B4B4B4";
              });
            });
          }
          /* END chat voice wave */
"""

def head(sid):
    return f"""<!doctype html>
<html>
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>
{FONTS}        [id="{sid}-root"] {{ position: absolute; inset: 0; }}
{CSS}"""

def script_open(sid, dur, bs):
    return f"""      <script>
        window.__timelines = window.__timelines || {{}};
        (function () {{
          const SID = "{sid}", DUR = {dur}, BS = {bs};  // BS = beat start in reel time
          const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
          const tl = gsap.timeline({{ paused: true }});
          const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};
          const hooks = [];
          const hook = (fn) => hooks.push(fn);
          const clamp01 = (v) => Math.max(0, Math.min(1, v));
          function mouths(panel) {{ return [0, 1, 2, 3].map((k) => SID + "-m" + k); }}
          function shotOn(id, t0, t1) {{ set0(P(id), {{ autoAlpha: t0 <= 0 ? 1 : 0 }}); if (t0 > 0) tl.set(P(id), {{ autoAlpha: 1 }}, t0); if (t1 < DUR) tl.set(P(id), {{ autoAlpha: 0 }}, t1); }}
{JS}"""

SCRIPT_CLOSE = """
          const pr = { t: 0 };
          const render = (t) => hooks.forEach((h) => h(t));
          tl.to(pr, { t: DUR - 0.005, duration: DUR - 0.005, ease: "none", onUpdate: () => render(pr.t) }, 0);
          render(0);
          window.__timelines[SID] = tl;
        })();
      </script>
    </template>
  </body>
</html>
"""

def mouth_imgs(sid, panel, left, top, size):
    return "\n".join(
        f'                <img class="mouth" id="{sid}-m{k}" src="assets/img/mouths/{panel}/mouth{k}.png" style="left:{left}px; top:{top}px; width:{size}px; height:{size}px; opacity:{1 if k == 0 else 0}" alt="" />'
        for k in range(4))

# ---------- chat C1 (shared by 11-chatgpt and 12-step1 so the cut is seamless) ----------
TP_SEGS = ["0-5", "5-15", "15-30", "30-40", "40-50", "50-60"]
def TP_HTML(S, top, on):
    segs = "".join(f'<div class="tp-seg{" on" if k == on else ""}" id="{S}-tps{k}" style="left:{k * 740 / 6:.1f}px; width:{740 / 6:.1f}px"><b>{t}</b><i></i></div>' for k, t in enumerate(TP_SEGS))
    return f'<div class="tp" id="{S}-tp" style="top:{top}px">{segs}<div class="tp-fill" id="{S}-tpfill"></div></div>'

def C1_HTML(S):
    return f"""          <div class="ch-layer" id="{S}-chat">
            <div class="ch-bg"><img id="{S}-bgimg" src="assets/img/p17.png" alt="" /></div>
            <div class="ch-cam" id="{S}-ccam">
              <div class="ch-panel" id="{S}-panel">
                <div class="ch-head"><b>ChatGPT</b>{WAVE_HTML.format(S=S)}</div>
                <div class="ch-ub" id="{S}-ub">{PROMPT1}</div>
                {TP_HTML(S, 478, 0)}
                <div class="ch-ans" id="{S}-ans" style="top:588px">
                  <div id="{S}-a1" style="margin-bottom:8px"><span class="tp-pill" id="{S}-pill1">0-5 min: Card ka base</span></div>
                  <div class="ch-step" id="{S}-a2"><span class="ch-hw" id="{S}-hw1"><i class="ch-bar" id="{S}-bar1"></i><span class="ch-t">1. Purana shaadi</span></span></div>
                  <div class="ch-step" id="{S}-a3"><span class="ch-hw" id="{S}-hw2"><i class="ch-bar" id="{S}-bar2"></i><span class="ch-t">card kholo.</span></span></div>
                  <div class="ch-dim" id="{S}-a4" style="white-space:normal">Card ko beech se fold karke proper greeting-card shape de do.</div>
                </div>
              </div>
            </div>
          </div>"""

# chat C1 timeline in REEL time: panel in 37.40, answer lines 37.42 to 37.68 (all landed before 12-step1 starts at 37.706)
C1_JS = """
          // ---- chat C1 (reel times; shared by 11 and 12) ----
          const C1IN = 37.40;
          const c1 = (T) => T - BS;  // reel time to scene time
          tl.set(P("bgimg"), { scale: 1.12 }, 0); gsap.set(P("bgimg"), { scale: 1.12 });
          const c1Lines = ["tp", "a1", "a2", "a3", "a4"];
          if (BS < C1IN) {
            set0(P("panel"), { y: 70, scale: 0.95, autoAlpha: 0, transformOrigin: "50% 30%" });
            tl.to(P("panel"), { y: 0, scale: 1, autoAlpha: 1, duration: 0.13, ease: "power3.out" }, c1(C1IN));
            c1Lines.forEach((k, i) => { set0(P(k), { autoAlpha: 0, y: 24 }); tl.to(P(k), { autoAlpha: 1, y: 0, duration: 0.1, ease: "power3.out" }, c1(37.42 + i * 0.04)); });
          } else {
            set0(P("panel"), { y: 0, scale: 1, autoAlpha: 1 });
            c1Lines.forEach((k) => set0(P(k), { autoAlpha: 1, y: 0 }));
          }
          set0(P("bar1"), { scaleX: 0 }); set0(P("bar2"), { scaleX: 0 });
          set0(P("hw1"), { scale: 1 }); set0(P("hw2"), { scale: 1 });
"""
