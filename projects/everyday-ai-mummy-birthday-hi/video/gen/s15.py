from common import *
S = "15-step3"; DUR = 5.966; BS = 48.086

PROMPT2 = "Message main khud likhunga, apni yaadon se. Bas batao andar kya aur kaise likhun, short mein."

def build():
    h = head(S)
    h += """        .s15-q { position: absolute; width: 130px; height: 160px; display: flex; align-items: center; justify-content: center; font-family: "Baloo 2", sans-serif; font-weight: 800;
          font-size: 150px; line-height: 1; color: #FFFFFF; -webkit-text-stroke: 7px #2A1810; paint-order: stroke fill; }
        .s15-ring { position: absolute; left: 500px; top: 610px; width: 600px; height: 460px; border-radius: 50%; border: 9px solid rgba(255,236,160,.95);
          box-shadow: 0 0 40px 10px rgba(255,214,110,.75), inset 0 0 40px 8px rgba(255,214,110,.55); }
        .s15-patch { position: absolute; left: 404px; top: 700px; width: 158px; height: 116px; border-radius: 34px; background: #F4BA84; box-shadow: 0 0 12px 9px #F4BA84; }
        .s15-wr { position: absolute; left: 410px; top: 705px; width: 152px; height: 90px; overflow: hidden; }
        .s15-cover { position: absolute; left: 0; top: 0; width: 160px; height: 90px; background: #F4BA84; }
        .s15-feet { position: absolute; top: 838px; width: 40px; height: 13px; border-radius: 50%; background: #120A08; filter: blur(2px); }
      </style>

      <div id="15-step3-root" data-composition-id="15-step3" data-width="1080" data-height="1920">
        <div class="mb-stage">
          <!-- S25 (0 to 1.864): CHAT C3, prompt 2, answer 2's last line highlighted -->
          <div class="ch-layer" id="15-step3-chat">
            <div class="ch-bg"><img id="15-step3-bgimg" src="assets/img/p17.png" alt="" /></div>
            <div class="ch-cam" id="15-step3-ccam">
              <div class="ch-panel" id="15-step3-panel" style="height:745px">
                <div class="ch-head"><b>ChatGPT</b>""" + WAVE_HTML.format(S=S) + """</div>
                <div class="ch-ub" id="15-step3-ub" style="top:100px; height:242px"><span id="15-step3-ubt"></span></div>
                <div class="ch-ans" id="15-step3-ans" style="top:368px">
                  <div class="ch-step" style="font-size:56px; line-height:70px">Bas. <span class="ch-hw" id="15-step3-hw1"><i class="ch-bar" id="15-step3-bar1"></i><span class="ch-t">Grammar, handwriting,</span></span></div>
                  <div class="ch-step" style="font-size:56px; line-height:70px"><span class="ch-hw" id="15-step3-hw2"><i class="ch-bar" id="15-step3-bar2"></i><span class="ch-t">decoration ki tension</span></span></div>
                  <div class="ch-step" style="font-size:56px; line-height:70px"><span class="ch-hw" id="15-step3-hw3"><i class="ch-bar" id="15-step3-bar3"></i><span class="ch-t">mat lena.</span></span></div>
                  <div class="ch-step" style="font-size:56px; line-height:70px"><span class="ch-hw" id="15-step3-hw4"><i class="ch-bar" id="15-step3-bar4"></i><span class="ch-t">Jo yaad aaye,</span></span></div>
                  <div class="ch-step" style="font-size:56px; line-height:70px"><span class="ch-hw" id="15-step3-hw5"><i class="ch-bar" id="15-step3-bar5"></i><span class="ch-t">waise hi likho.</span></span></div>
                </div>
              </div>
            </div>
          </div>

          <!-- S26 (1.864 to 3.064): p23, stuck, pen at his chin -->
          <div class="mb-shot" id="15-step3-s26">
            <div class="mb-cam" id="15-step3-cam26"><img class="panel" src="assets/img/p23.png" alt="" /></div>
            <div class="s15-q" id="15-step3-q1" style="left:420px; top:380px">?</div>
            <div class="s15-q" id="15-step3-q2" style="left:790px; top:440px">?</div>
          </div>

          <!-- S27 (3.064 to 4.164): p24, the crayon card in the drawer, a glow ring breathes round it -->
          <div class="mb-shot" id="15-step3-s27">
            <div class="mb-cam" id="15-step3-cam27">
              <img class="panel" src="assets/img/p24.png" alt="" />
              <div class="s15-ring" id="15-step3-ring"></div>
            </div>
          </div>

          <!-- S28 (4.164 to 5.064): p25, he writes; the art's scribble is covered, our stroke is an unreadable wave -->
          <div class="mb-shot" id="15-step3-s28">
            <div class="mb-cam" id="15-step3-cam28">
              <img class="panel" src="assets/img/p25.png" alt="" />
              <div class="s15-patch"></div>
              <div class="s15-wr">
                <svg viewBox="0 0 152 90" width="152" height="90" style="position:absolute; left:0; top:0">
                  <path d="M6 58 C14 30 22 30 28 52 S40 70 48 46 S60 26 68 50 S80 66 90 44 S104 30 112 50 S126 60 134 42 S146 36 150 40" fill="none" stroke="#24308F" stroke-width="6" stroke-linecap="round" />
                </svg>
                <div class="s15-cover" id="15-step3-cover"></div>
              </div>
            </div>
          </div>

          <!-- S29 (5.064 to end, beat 15 HOLD): p26, dark bedroom, feet shadows in the door light, the knock -->
          <div class="mb-shot" id="15-step3-s29">
            <div class="mb-cam" id="15-step3-cam29">
              <img class="panel" src="assets/img/p26.png" alt="" />
              <div class="s15-feet" id="15-step3-f1" style="left:838px"></div>
              <div class="s15-feet" id="15-step3-f2" style="left:892px"></div>
            </div>
          </div>

          <div class="mb-pill" id="15-step3-pill"><span>TIP</span></div>
          <div class="mb-stk" id="15-step3-msg" style="left:150px; top:1205px; width:700px; height:130px; font-size:62px; line-height:1"><span>Message khud likhunga</span></div>
""" + BAAD_HTML.format(S=S) + """
""" + CHIP_HTML.format(S=S) + """
        </div>
      </div>

"""
    h += script_open(S, DUR, BS)
    h += """
          const C26 = 49.95 - BS, C27 = 50.85 - BS, C28 = 51.65 - BS, C29 = 53.15 - BS;  // 1.864, 2.764, 3.564, 5.064
          // ---- S25: chat C3 ----
          shotOn("chat", 0, C26);
          tl.fromTo(P("bgimg"), { scale: 1.12 }, { scale: 1.15, duration: C26, ease: "sine.inOut", immediateRender: true }, 0);
          gsap.set(P("ccam"), { transformOrigin: "495px 1000px" });
          tl.fromTo(P("ccam"), { scale: 1 }, { scale: 1.04, duration: C26, ease: "sine.inOut", immediateRender: true }, 0);
          // prompt 2 types in fast (sent bubble), the answer's last paragraph right after
          const P2 = """ + repr(PROMPT2).replace("'", '"') + """;
          const ubt = P("ubt");
          hook((t) => { const n = Math.round(clamp01((t - 0.02) / 0.26) * P2.length); const s = P2.slice(0, n); if (ubt.__l !== s) { ubt.textContent = s; ubt.__l = s; } });
          set0(P("ub"), { autoAlpha: 0, scale: 0.92, transformOrigin: "100% 0" });
          tl.set(P("ub"), { autoAlpha: 1 }, 0.02);
          tl.to(P("ub"), { scale: 1, duration: 0.2, ease: "back.out(1.6)" }, 0);
          // prompt 2 is never spoken: a sticker says it
          const msg = P("msg");
          set0(msg, { autoAlpha: 0, scale: 0.5, rotation: 6 });
          tl.to(msg, { autoAlpha: 1, scale: 1, rotation: -2, duration: 0.26, ease: "back.out(1.8)" }, 0.08);
          tl.to(msg, { rotation: 1, y: -8, duration: 1.4, ease: "sine.inOut" }, 0.34);
          tl.set(msg, { autoAlpha: 0 }, C26);
          set0(P("ans"), { autoAlpha: 0, y: 30 });
          tl.to(P("ans"), { autoAlpha: 1, y: 0, duration: 0.16, ease: "power3.out" }, 0.2);
          const swipe = (k, t0, d) => {
            set0(P("bar" + k), { scaleX: 0 }); set0(P("hw" + k), { scale: 1 });
            tl.to(P("bar" + k), { scaleX: 1, duration: d, ease: "power2.inOut" }, t0);
            tl.to(P("hw" + k), { scale: 1.04, duration: 0.3, ease: "back.out(2)" }, t0 + 0.05);
          };
          swipe(1, 0.30, 0.34); swipe(2, 0.64, 0.30); swipe(3, 0.94, 0.16); swipe(4, 1.15, 0.28); swipe(5, 1.43, 0.32);
          chatWave([[48.39 - BS, 53.09 - BS]]);

          // "55 min baad..." (carried from 14) holds top-left clear of the chat, exits 49.30; then the TIP pill takes the slot
          const baad = P("baad");
          set0(baad, { autoAlpha: 1, scale: 1, rotation: -2, y: 0, transformOrigin: "30% 50%" });
          set0(P("bdm"), { rotation: 1050 }); set0(P("bdh"), { rotation: -32.5 });
          tl.to(P("bdm"), { rotation: 1056, duration: 0.05, ease: "none" }, 0.95);
          tl.to(baad, { rotation: 0, y: -4, duration: 1.0, ease: "sine.inOut" }, 0.05);
          tl.to(baad, { autoAlpha: 0, scale: 0.7, duration: 0.18, ease: "power2.in" }, 49.30 - BS - 0.1);
          set0(P("pill"), { autoAlpha: 0, scale: 0.4, rotation: -12, transformOrigin: "50% 50%" });
          tl.to(P("pill"), { autoAlpha: 1, scale: 1, rotation: -4, duration: 0.26, ease: "back.out(1.8)" }, 49.30 - BS + 0.05);
          tl.to(P("pill"), { rotation: 1, y: -6, duration: 0.5, ease: "sine.inOut" }, 49.30 - BS + 0.31);
          tl.set(P("pill"), { autoAlpha: 0 }, C26);

          // ---- S26: p23, stuck, two "?" pop (50.05, 50.50) ----
          shotOn("s26", C26, C27);
          const c26 = P("cam26");
          gsap.set(c26, { transformOrigin: "640px 760px" });
          set0(c26, { scale: 1.0 });
          tl.to(c26, { scale: 1.04, duration: C27 - C26, ease: "sine.inOut" }, C26);
          [["q1", 50.05, -14], ["q2", 50.45, 12]].forEach(([k, T, r]) => {
            set0(P(k), { autoAlpha: 0, scale: 0.2, rotation: 0, y: 0 });
            tl.to(P(k), { autoAlpha: 1, scale: 1, rotation: r, duration: 0.24, ease: "back.out(2.2)" }, T - BS);
            tl.to(P(k), { rotation: -r * 0.6, y: -14, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: 1 }, T - BS + 0.24);
          });

          // ---- S27: p24, push 1.00 to 1.08 toward the drawer, the glow ring breathes ----
          shotOn("s27", C27, C28);
          const c27 = P("cam27");
          gsap.set(c27, { transformOrigin: "780px 840px" });
          set0(c27, { scale: 1.0 });
          tl.to(c27, { scale: 1.08, duration: C28 - C27, ease: "sine.inOut" }, C27);
          const ring = P("ring");
          set0(ring, { autoAlpha: 0, scale: 0.9, rotation: -22, transformOrigin: "50% 50%" });
          tl.to(ring, { autoAlpha: 0.9, scale: 1, duration: 0.35, ease: "power2.out" }, C27 + 0.1);
          tl.to(ring, { autoAlpha: 0.5, scale: 1.04, duration: 0.17, ease: "sine.inOut", yoyo: true, repeat: 1 }, C27 + 0.45);

          // ---- S28: p25, 1.5 s of writing: push 1.02 to 1.07 following the hand 30 px, small pen strokes, our wave line draws to the pen; flip to 02:00 at 52.30 ----
          shotOn("s28", C28, C29);
          const c28 = P("cam28");
          gsap.set(c28, { transformOrigin: "560px 760px" });
          set0(c28, { scale: 1.02, x: 0, y: 0 });
          tl.to(c28, { scale: 1.07, x: -30, duration: C29 - C28, ease: "sine.inOut" }, C28);
          tl.fromTo(c28, { y: -2 }, { y: 2, duration: 0.09, ease: "sine.inOut", yoyo: true, repeat: 13, immediateRender: false }, C28 + 0.05);
          set0(P("cover"), { x: 0 });
          tl.to(P("cover"), { x: 160, duration: 1.3, ease: "none" }, C28 + 0.08);

          // ---- S29: p26, the dark bedroom; feet shadows slide into the door light (53.40); knock 53.60, 53.85 ----
          shotOn("s29", C29, DUR + 1);
          const c29 = P("cam29");
          gsap.set(c29, { transformOrigin: "560px 760px" });
          set0(c29, { scale: 1.0 });
          tl.to(c29, { scale: 1.03, duration: DUR - C29 - 0.01, ease: "sine.inOut" }, C29);
          [["f1", 0], ["f2", 0.06]].forEach(([k, d]) => {
            set0(P(k), { autoAlpha: 0, x: 40 });
            tl.to(P(k), { autoAlpha: 0.85, x: 0, duration: 0.3, ease: "power2.out" }, 53.40 - BS + d);
          });
          [53.60, 53.85].forEach((T) => {
            tl.to(c29, { x: 3, duration: 0.03, ease: "none" }, T - BS);
            tl.to(c29, { x: 0, duration: 0.08, ease: "power2.out" }, T - BS + 0.03);
          });
"""
    h += SCRIPT_CLOSE
    return h

sfx = [
    {"t": 0.0, "name": "whoosh-short", "gain": 0.45},
    {"t": 0.02, "name": "typing-short", "gain": 0.35},
    {"t": 0.08, "name": "pop", "gain": 0.45},
    {"t": 0.30, "name": "highlighter-swipe", "gain": 0.55},
    {"t": 1.15, "name": "highlighter-swipe", "gain": 0.55},
    {"t": 1.264, "name": "pop", "gain": 0.45},
    {"t": 1.964, "name": "pop-soft", "gain": 0.6},
    {"t": 2.364, "name": "pop-soft", "gain": 0.6},
    {"t": 3.60, "name": "marker-strokes-soft", "gain": 0.6},
    {"t": 4.214, "name": "clock-whir", "gain": 0.45},
    {"t": 4.35, "name": "marker-strokes-soft", "gain": 0.55},
    {"t": 5.014, "name": "music-drop", "d": 5.6},
    {"t": 5.014, "name": "amb-bedroom-dark", "gain": 0.5},
    {"t": 5.514, "name": "knock", "gain": 0.8},
    {"t": 5.764, "name": "knock", "gain": 0.8},
]
