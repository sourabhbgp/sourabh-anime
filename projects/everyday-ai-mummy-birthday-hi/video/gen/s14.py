from common import *
S = "14-step2"; DUR = 5.565; BS = 42.521

MUMMY_SVG = """<svg viewBox="0 0 620 180" width="620" height="180" style="position:absolute; left:0; top:0; overflow:visible">
                  <g fill="none" stroke="#141414" stroke-width="19" stroke-linecap="round" stroke-linejoin="round">
                    <path id="14-step2-L0" d="M14 150 L24 26 L66 108 L104 20 L112 152" />
                    <path id="14-step2-L1" d="M142 30 L138 112 Q144 158 180 154 Q214 150 214 104 L218 28" />
                    <path id="14-step2-L2" d="M248 154 L254 32 L292 114 L330 26 L342 150" />
                    <path id="14-step2-L3" d="M372 148 L384 22 L420 104 L462 30 L468 156" />
                    <path id="14-step2-L4" d="M496 24 L540 96 L590 18 M540 96 L534 160" />
                  </g>
                </svg>"""

def build():
    h = head(S)
    h += """        .s14-mm { position: absolute; left: 285px; top: 775px; width: 620px; height: 180px; }
        .s14-mm path { transform-box: fill-box; transform-origin: 50% 50%; }
      </style>

      <div id="14-step2-root" data-composition-id="14-step2" data-width="1080" data-height="1920">
        <div class="mb-stage">
          <!-- S21 (0 to 1.779): CHAT C2, prompt 1 stays full at the top, STEP 2 lines highlighted -->
          <div class="ch-layer" id="14-step2-chat">
            <div class="ch-bg"><img id="14-step2-bgimg" src="assets/img/p17.png" alt="" /></div>
            <div class="ch-cam" id="14-step2-ccam">
              <div class="ch-panel" id="14-step2-panel">
                <div class="ch-head"><b>ChatGPT</b>""" + WAVE_HTML.format(S=S) + """</div>
                <div id="14-step2-scroll" style="position:absolute; left:0; top:0; width:810px; height:1010px">
                <div class="ch-ub" id="14-step2-ub">""" + PROMPT1 + """</div>
                """ + TP_HTML(S, 478, 1) + """
                <div class="ch-ans" id="14-step2-ans" style="top:588px">
                  <div id="14-step2-a1" style="margin-bottom:8px"><span class="tp-pill" id="14-step2-pill2">5-15 min: Front cover</span></div>
                  <div class="ch-l" id="14-step2-a2" style="font-size:42px; line-height:54px; font-weight:600"><span class="ch-hw" id="14-step2-hwg"><i class="ch-bar" id="14-step2-barg"></i><span class="ch-t">Gift paper</span></span> se ek chhota rectangle</div>
                  <div class="ch-l" id="14-step2-a2b" style="font-size:42px; line-height:54px; font-weight:600">kaato aur</div>
                  <div class="ch-step" id="14-step2-a3"><span class="ch-hw" id="14-step2-hw1"><i class="ch-bar" id="14-step2-bar1"></i><span class="ch-t">front par chipkao.</span></span></div>
                  <div class="ch-l" id="14-step2-a4" style="font-size:42px; line-height:54px; font-weight:600; margin-top:6px"><span class="ch-hw" id="14-step2-hwu"><i class="ch-bar" id="14-step2-baru"></i><span class="ch-t">Uske upar</span></span> sketch pen se</div>
                  <div class="ch-step" id="14-step2-a5"><span class="ch-hw" id="14-step2-hw2"><i class="ch-bar" id="14-step2-bar2"></i><span class="ch-t">bada likho:</span></span> <span class="ch-t">"MUMMY"</span></div>
                </div>
                </div>
              </div>
            </div>
          </div>

          <!-- S22 (1.779 to 3.229): INS p20, gift paper pressed on, glue everywhere -->
          <div class="mb-shot" id="14-step2-s22">
            <div class="mb-cam" id="14-step2-cam22"><img class="panel" src="assets/img/p20.png" alt="" /></div>
          </div>

          <!-- S23 (3.229 to 4.629): p21, Beta lettering, tongue out -->
          <div class="mb-shot" id="14-step2-s23">
            <div class="mb-cam" id="14-step2-cam23"><div class="mb-cam" id="14-step2-jig23"><img class="panel" src="assets/img/p21.png" alt="" /></div></div>
          </div>

          <!-- S24 (4.629 to end): INS p22, the finished front, MUMMY stamps on -->
          <div class="mb-shot" id="14-step2-s24">
            <div class="mb-cam" id="14-step2-cam24">
              <img class="panel" src="assets/img/p22.png" alt="" />
              <div class="s14-mm" id="14-step2-mm">""" + MUMMY_SVG + """</div>
            </div>
          </div>

          <div class="mb-pill" id="14-step2-pill"><span>STEP 2</span></div>
""" + BAAD_HTML.format(S=S) + """
""" + CHIP_HTML.format(S=S) + """
        </div>
      </div>

"""
    h += script_open(S, DUR, BS)
    h += """
          const C22 = 43.95 - BS, CB = 45.00 - BS, C23 = 46.45 - BS, C24 = 47.15 - BS;  // 1.429, 2.479, 3.929, 4.629
          // ---- S21: chat C2 (0 to 1.429) and back to the chat (2.479 to 3.929) ----
          set0(P("chat"), { autoAlpha: 1 });
          tl.set(P("chat"), { autoAlpha: 0 }, C22); tl.set(P("chat"), { autoAlpha: 1 }, CB); tl.set(P("chat"), { autoAlpha: 0 }, C23);
          tl.fromTo(P("bgimg"), { scale: 1.12 }, { scale: 1.16, duration: C23, ease: "none", immediateRender: true }, 0);
          gsap.set(P("ccam"), { transformOrigin: "495px 900px" });
          set0(P("ccam"), { scale: 1 });
          tl.to(P("ccam"), { scale: 1.04, duration: C22, ease: "sine.inOut" }, 0);
          tl.set(P("ccam"), { scale: 1.0 }, CB);
          tl.to(P("ccam"), { scale: 1.04, duration: C23 - CB, ease: "sine.inOut" }, CB);
          // the answer arrives scrolled to the front-cover block
          set0(P("ans"), { y: 70 });
          tl.to(P("ans"), { y: 0, duration: 0.28, ease: "power3.out" }, 0);
          ["a1", "a2", "a2b", "a3", "a4", "a5"].forEach((k, i) => {
            set0(P(k), { autoAlpha: 0 });
            tl.to(P(k), { autoAlpha: 1, duration: 0.12, ease: "none" }, 0.02 + i * 0.03);
          });
          // back in the chat: it scrolls up to "Uske upar sketch pen se bada likho"
          set0(P("scroll"), { y: 0 });
          tl.fromTo(P("scroll"), { y: -60 }, { y: -300, duration: 0.3, ease: "power3.out", immediateRender: false }, CB);
          // highlights on the spoken words: "Gift paper" 42.62, "front par chipkao" 43.37 to 43.90, "Uske upar" 45.07, "bada likho" 45.87 to 46.30
          const swipe = (k, T0, d, g) => {
            set0(P("bar" + k), { scaleX: 0 }); set0(P("hw" + k), { scale: 1 });
            tl.to(P("bar" + k), { scaleX: 1, duration: d, ease: "power1.inOut" }, T0 - BS);
            tl.to(P("hw" + k), { scale: g, duration: 0.3, ease: "back.out(2)" }, T0 - BS + d * 0.6);
          };
          swipe("g", 42.60, 0.35, 1.04);
          swipe("1", 43.32, 0.6, 1.05);
          swipe("u", 45.05, 0.35, 1.04);
          swipe("2", 45.85, 0.48, 1.06);
          chatWave([[42.62 - BS, 47.82 - BS]]);
          // ChatGPT's time plan: the "5-15 min" block pops, its strip segment pulses
          set0(P("pill2"), { scale: 1 });
          tl.to(P("pill2"), { scale: 1.1, duration: 0.12, ease: "power2.out" }, 0.12);
          tl.to(P("pill2"), { scale: 1, duration: 0.3, ease: "back.out(2.5)" }, 0.24);
          set0(P("tps1"), { scale: 1, transformOrigin: "50% 70%" });
          tl.to(P("tps1"), { scale: 1.12, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0.1);

          // STEP 2 pill lands at the cut, exits with the first chat shot
          set0(P("pill"), { autoAlpha: 0, scale: 0.4, rotation: -12, transformOrigin: "50% 50%" });
          tl.to(P("pill"), { autoAlpha: 1, scale: 1, rotation: -4, duration: 0.26, ease: "back.out(1.8)" }, 0.02);
          tl.to(P("pill"), { rotation: 2, y: -8, duration: 1.1, ease: "sine.inOut" }, 0.3);
          tl.set(P("pill"), { autoAlpha: 0 }, C22);

          // ---- S22: p20, two press bobs (44.40, 44.90), push 1.03 to 1.08 ----
          shotOn("s22", C22, CB);
          const c22 = P("cam22");
          gsap.set(c22, { transformOrigin: "560px 900px" });
          set0(c22, { scale: 1.03, y: 0 });
          tl.to(c22, { scale: 1.08, duration: CB - C22, ease: "sine.out" }, C22);
          [44.40, 44.90].forEach((T) => {
            tl.to(c22, { y: 8, duration: 0.07, ease: "power2.out" }, T - BS);
            tl.to(c22, { y: 0, duration: 0.2, ease: "back.out(2.6)" }, T - BS + 0.07);
          });

          // ---- S23: p21, push 1.01 to 1.05, a 3 px effort jiggle at 5 Hz ----
          shotOn("s23", C23, C24);
          const c23 = P("cam23");
          gsap.set(c23, { transformOrigin: "640px 760px" });
          set0(c23, { scale: 1.01 });
          tl.to(c23, { scale: 1.05, duration: C24 - C23, ease: "sine.inOut" }, C23);
          set0(P("jig23"), { x: 0 });
          tl.fromTo(P("jig23"), { x: -3 }, { x: 3, duration: 0.1, ease: "sine.inOut", yoyo: true, repeat: 6, immediateRender: false }, C23);

          // ---- S24: p22, MUMMY stamps on (47.18), push 1.02 to 1.08; the countdown flips at 47.55 ----
          shotOn("s24", C24, DUR + 1);
          const c24 = P("cam24");
          gsap.set(c24, { transformOrigin: "600px 820px" });
          set0(c24, { scale: 1.02, y: 0 });
          tl.to(c24, { scale: 1.08, duration: DUR - C24 - 0.01, ease: "sine.out" }, C24);
          const mm = P("mm");
          set0(mm, { autoAlpha: 0, scale: 1.7, rotation: -20, transformOrigin: "50% 50%" });
          const TM = 47.18 - BS;
          tl.to(mm, { autoAlpha: 1, scale: 0.9, rotation: -9, duration: 0.16, ease: "back.out(1.5)" }, TM);
          tl.to(c24, { y: 7, duration: 0.05, ease: "power2.out" }, TM + 0.14);
          tl.to(c24, { y: 0, duration: 0.18, ease: "back.out(2.5)" }, TM + 0.19);
          tl.to(mm, { rotation: -8, scale: 0.92, duration: DUR - TM - 0.2, ease: "sine.inOut" }, TM + 0.16);
          // each letter wobbles a little (hand-made)
          [0, 1, 2, 3, 4].forEach((i) => {
            const L = P("L" + i);
            set0(L, { rotation: 0, y: 0 });
            tl.to(L, { rotation: [-5, 4, -3, 6, -4][i], y: [4, -5, 3, -4, 5][i], duration: 0.2, ease: "back.out(3)" }, TM + 0.1 + i * 0.03);
          });

          // "55 min baad..." with the flip (47.55): the clock hands whip round 55 minutes; carries into 15-step3
          const baad = P("baad");
          set0(baad, { autoAlpha: 0, scale: 0.5, rotation: -10, transformOrigin: "30% 50%" });
          set0(P("bdm"), { rotation: 0 }); set0(P("bdh"), { rotation: -60 });
          tl.to(baad, { autoAlpha: 1, scale: 1, rotation: -3, duration: 0.22, ease: "back.out(1.8)" }, 47.52 - BS);
          tl.to(P("bdm"), { rotation: 1050, duration: 0.42, ease: "power2.inOut" }, 47.55 - BS);
          tl.to(P("bdh"), { rotation: -32.5, duration: 0.42, ease: "power2.inOut" }, 47.55 - BS);
          tl.to(baad, { scale: 1.06, duration: 0.1, ease: "power2.out" }, 47.97 - BS);
          tl.to(baad, { scale: 1, rotation: -2, duration: DUR - (47.97 - BS) - 0.12, ease: "sine.out" }, 47.97 - BS + 0.1);
"""
    h += SCRIPT_CLOSE
    return h

sfx = [
    {"t": 0.0, "name": "whoosh-short", "gain": 0.45},
    {"t": 0.02, "name": "pop", "gain": 0.5},
    {"t": 0.80, "name": "highlighter-swipe", "gain": 0.55},
    {"t": 1.879, "name": "glue-squelch", "gain": 0.6},
    {"t": 2.30, "name": "paper-peel", "gain": 0.5},
    {"t": 2.379, "name": "glue-squelch", "gain": 0.35},
    {"t": 2.479, "name": "whoosh-short", "gain": 0.3},
    {"t": 3.329, "name": "highlighter-swipe", "gain": 0.55},
    {"t": 3.95, "name": "marker-strokes", "gain": 0.6},
    {"t": 4.659, "name": "stamp-thud", "gain": 0.45},
    {"t": 5.029, "name": "clock-whir", "gain": 0.6},
]
