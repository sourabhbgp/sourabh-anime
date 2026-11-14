from common import *
S = "12-step1"; DUR = 1.951; BS = 37.706

def build():
    h = head(S)
    h += """      </style>

      <div id="12-step1-root" data-composition-id="12-step1" data-width="1080" data-height="1920">
        <div class="mb-stage">
          <!-- S18 (0 to 1.504): CHAT C1 (opened in 11 at 37.40), STEP 1 highlighted as ChatGPT reads it, landing on "kholo" -->
""" + C1_HTML(S) + """

          <!-- S19 (1.504 to end): INS p18, his hands open the shaadi card -->
          <div class="mb-shot" id="12-step1-s19">
            <div class="mb-cam" id="12-step1-cam19"><img class="panel" src="assets/img/p18.png" alt="" /></div>
          </div>

          <div class="mb-pill" id="12-step1-pill"><span>STEP 1</span></div>
""" + CHIP_HTML.format(S=S) + """
        </div>
      </div>

"""
    h += script_open(S, DUR, BS)
    h += C1_JS + """
          const CUT = 39.21 - BS;  // 1.504, just after "kholo" (39.05)
          shotOn("chat", 0, CUT);
          tl.to(P("bgimg"), { scale: 1.15, duration: CUT, ease: "sine.inOut" }, 0);
          gsap.set(P("ccam"), { transformOrigin: "495px 1150px" });
          set0(P("ccam"), { scale: 1 });
          tl.to(P("ccam"), { scale: 1.05, duration: CUT, ease: "sine.inOut" }, 0);
          // the highlight follows the voice: "Purana shaadi" 37.86 to 38.62, "card kholo." 38.70 to 39.08 (lands on "kholo")
          tl.to(P("bar1"), { scaleX: 1, duration: 0.76, ease: "none" }, 37.86 - BS);
          tl.to(P("hw1"), { scale: 1.04, duration: 0.3, ease: "back.out(2)" }, 37.90 - BS);
          tl.to(P("bar2"), { scaleX: 1, duration: 0.38, ease: "power1.inOut" }, 38.70 - BS);
          tl.to(P("hw2"), { scale: 1.1, duration: 0.14, ease: "power2.out" }, 39.00 - BS);
          tl.to(P("hw2"), { scale: 1.05, duration: 0.25, ease: "back.out(2.5)" }, 39.14 - BS);
          chatWave([[37.86 - BS, 39.46 - BS]]);
          // ChatGPT's time plan: the "0-5 min" block pops with STEP 1, its strip segment pulses
          set0(P("pill1"), { scale: 1 });
          tl.to(P("pill1"), { scale: 1.1, duration: 0.12, ease: "power2.out" }, 0.05);
          tl.to(P("pill1"), { scale: 1, duration: 0.3, ease: "back.out(2.5)" }, 0.17);
          set0(P("tps0"), { scale: 1, transformOrigin: "50% 70%" });
          tl.to(P("tps0"), { scale: 1.12, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0.05);

          // STEP 1 pill lands 37.75, exits with the shot
          set0(P("pill"), { autoAlpha: 0, scale: 0.4, rotation: -12, transformOrigin: "50% 50%" });
          tl.to(P("pill"), { autoAlpha: 1, scale: 1, rotation: -4, duration: 0.26, ease: "back.out(1.8)" }, 37.75 - BS);
          tl.to(P("pill"), { rotation: 1, y: -8, duration: 1.1, ease: "sine.inOut" }, 37.75 - BS + 0.26);
          tl.set(P("pill"), { autoAlpha: 0 }, CUT);

          // ---- S19: p18, an "open" jolt on the cut, push 1.03 to 1.08, the fold crease at 39.55 ----
          shotOn("s19", CUT, DUR + 1);
          const c19 = P("cam19");
          gsap.set(c19, { transformOrigin: "640px 1000px" });
          set0(c19, { scale: 1.03, y: 0, rotation: 0 });
          tl.to(c19, { scale: 1.08, duration: DUR - CUT - 0.01, ease: "sine.out" }, CUT);
          tl.fromTo(c19, { y: -10 }, { y: 0, duration: 0.2, ease: "back.out(2.5)", immediateRender: false }, CUT);
          tl.to(c19, { rotation: 0.6, duration: 0.1, ease: "power2.out" }, 39.55 - BS);
          tl.to(c19, { rotation: 0.3, duration: 0.1, ease: "sine.inOut" }, 39.55 - BS + 0.1);
"""
    h += SCRIPT_CLOSE
    return h

sfx = [
    {"t": 0.044, "name": "pop", "gain": 0.5},
    {"t": 0.154, "name": "highlighter-swipe", "gain": 0.5},
    {"t": 0.994, "name": "highlighter-swipe", "gain": 0.55},
    {"t": 1.504, "name": "paper-open", "gain": 0.7},
    {"t": 1.844, "name": "paper-fold-crease", "gain": 0.65},
]
