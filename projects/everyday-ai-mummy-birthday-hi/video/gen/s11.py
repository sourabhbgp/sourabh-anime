import re
from common import *
S = "11-chatgpt"; DUR = 3.968; BS = 33.738

LF = open("/Users/sourabh/Desktop/instagram-brand/projects/everyday-ai-mummy-birthday-hi/video/LIPFLAP.md").read()
def states(k):
    return re.search(r"`" + k + r"`: `(\[.*?\])`", LF).group(1)

def build():
    h = head(S)
    h += """        .s11-trick { position: absolute; left: 62px; top: 250px; width: 520px; height: 196px; flex-direction: column; align-items: flex-start; justify-content: center; padding: 0 0 0 26px;
          font-size: 48px; line-height: 56px; }
        .s11-trick .ln { display: block; padding-top: 4px; }
        .s11-trick em { font-style: normal; color: #D7263D; }
        .s11-card { position: absolute; left: 90px; top: 905px; width: 810px; height: 390px; border-radius: 36px; overflow: hidden; background: #FFFFFF; box-shadow: 0 30px 70px rgba(0,0,0,.5); }
        .s11-field { position: absolute; left: 24px; right: 24px; top: 96px; bottom: 22px; border-radius: 30px; background: #F4F4F4; border: 2px solid #E4E4E4; padding: 14px 24px 0;
          font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 40px; line-height: 47px; color: #161616; }
        .s11-caret { display: inline-block; width: 4px; height: 40px; margin-left: 3px; vertical-align: -6px; background: #161616; }
      </style>

      <div id="11-chatgpt-root" data-composition-id="11-chatgpt" data-width="1080" data-height="1920">
        <div class="mb-stage">
          <!-- S17 (0 to 3.662): p17, Beta asks ChatGPT, talking; his prompt types out in our chat card under him -->
          <div class="mb-shot" id="11-chatgpt-s17">
            <div class="mb-cam" id="11-chatgpt-cam">
              <img class="panel" src="assets/img/p17.png" alt="" />
""" + mouth_imgs(S, "p17", 390.0, 510.0, 330.0) + """
            </div>
            <div class="s11-card" id="11-chatgpt-card">
              <div class="ch-head"><b>ChatGPT</b></div>
              <div class="s11-field"><span id="11-chatgpt-typed"></span><i class="s11-caret" id="11-chatgpt-caret"></i></div>
            </div>
          </div>
          <div class="mb-stk s11-trick" id="11-chatgpt-trick">
            <span class="ln" id="11-chatgpt-tl1">Ghar mein kya hai</span>
            <span class="ln" id="11-chatgpt-tl2"><em>+</em> kitna time</span>
            <span class="ln" id="11-chatgpt-tl3"><em>+</em> step by step batao</span>
          </div>

          <!-- S18 starts (37.40, 0.46 s before the ChatGPT voice): CHAT C1, prompt sent, the answer arriving (continues in 12-step1) -->
""" + C1_HTML(S) + """
""" + CHIP_HTML.format(S=S) + """
        </div>
      </div>

"""
    h += script_open(S, DUR, BS)
    h += """
          const CUT = 37.40 - BS;  // 3.662
          // ---- S17: slow push 1.00 to 1.06 on his face, an eager little lean on "Step by step" ----
          shotOn("s17", 0, CUT);
          const cam = P("cam");
          gsap.set(cam, { transformOrigin: "555px 640px" });
          set0(cam, { scale: 1.0, y: 0 });
          tl.to(cam, { scale: 1.06, duration: CUT, ease: "sine.inOut" }, 0);
          tl.to(cam, { y: -8, duration: 0.25, ease: "power2.out" }, 36.55 - BS);
          tl.to(cam, { y: 0, duration: 0.45, ease: "sine.inOut" }, 36.80 - BS);
          lipflap(tl, [SID + "-m0", SID + "-m1", SID + "-m2", SID + "-m3"], """ + states("11-chatgpt") + """, 0);

          // our chat card rises under him at the start of his line; the REAL prompt 1 types out while he speaks (34.10 to 36.75)
          const card = P("card");
          set0(card, { autoAlpha: 0, y: 120, scale: 0.94, transformOrigin: "50% 100%" });
          tl.to(card, { autoAlpha: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(1.5)" }, 0.12);
          tl.to(card, { y: -10, duration: 2.6, ease: "sine.inOut" }, 0.42);
          const PR = """ + '"' + PROMPT1 + '"' + """;
          const typed = P("typed"), caret = P("caret");
          hook((t) => {
            const n = Math.round(clamp01((t - (34.10 - BS)) / (36.75 - 34.10)) * PR.length);
            const s = PR.slice(0, n); if (typed.__l !== s) { typed.textContent = s; typed.__l = s; }
            caret.style.opacity = (Math.floor(t * 4) % 2 === 0 || (t > 34.10 - BS && t < 36.75 - BS)) ? "1" : "0";
          });
          // sent: the card pulses as he taps send (36.85)
          tl.to(card, { scale: 1.03, duration: 0.08, ease: "power2.out" }, 36.85 - BS);
          tl.to(card, { scale: 1, duration: 0.25, ease: "back.out(2.5)" }, 36.93 - BS);

          // the copyable trick: built up line by line (on "ghar", "birthday card", "Step")
          const tr = P("trick");
          set0(tr, { autoAlpha: 0, scale: 0.6, rotation: -6, transformOrigin: "0% 50%" });
          tl.to(tr, { autoAlpha: 1, scale: 1, rotation: -2, duration: 0.3, ease: "back.out(1.7)" }, 0.62);
          tl.to(tr, { rotation: 0, y: -6, duration: 2.6, ease: "sine.inOut" }, 0.92);
          [["tl2", 35.10], ["tl3", 36.45]].forEach(([k, T]) => {
            set0(P(k), { autoAlpha: 0, x: -24 });
            tl.to(P(k), { autoAlpha: 1, x: 0, duration: 0.25, ease: "back.out(2)" }, T - BS);
          });
          tl.set(tr, { autoAlpha: 0 }, CUT);

          // ---- the chat opens at 37.40, the answer arriving ----
          shotOn("chat", CUT, DUR + 1);
""" + C1_JS + """
          set0(P("ccam"), { scale: 1 });
          chatWave([]);
"""
    h += SCRIPT_CLOSE
    return h

sfx = [
    {"t": 0.12, "name": "whoosh-short", "gain": 0.3},
    {"t": 0.62, "name": "pop", "gain": 0.45},
    {"t": 0.40, "name": "typing", "gain": 0.25},
    {"t": 1.70, "name": "typing", "gain": 0.22},
    {"t": 1.362, "name": "pop", "gain": 0.35},
    {"t": 2.712, "name": "pop", "gain": 0.4},
    {"t": 3.112, "name": "click-soft", "gain": 0.4},
    {"t": 3.662, "name": "whoosh-short", "gain": 0.5},
]
