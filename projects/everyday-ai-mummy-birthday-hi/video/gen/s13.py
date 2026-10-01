from common import *
from s11 import states
S = "13-tedha"; DUR = 2.864; BS = 39.657

def build():
    h = head(S)
    h += """      </style>

      <div id="13-tedha-root" data-composition-id="13-tedha" data-width="1080" data-height="1920">
        <div class="mb-stage">
          <!-- S20: p19, Beta holds up the crooked fold, sheepish, talking -->
          <div class="mb-shot" id="13-tedha-s20">
            <div class="mb-cam" id="13-tedha-cam">
              <div class="mb-cam" id="13-tedha-nod">
                <img class="panel" src="assets/img/p19.png" alt="" />
                <!-- plain shaadi card cover over the art's gift paper (it goes on in step 2), back half sticking out: the crooked fold -->
                <img id="13-tedha-plain" src="assets/img/p19-plaincard.png" style="position:absolute; left:736px; top:455px; width:256px; height:363px" alt="" />
""" + mouth_imgs(S, "p19", 333.8, 409.5, 367.5) + """
              </div>
            </div>
          </div>
          <div class="mb-stk" id="13-tedha-stk" style="left:80px; top:262px; width:520px; height:140px; font-size:60px; line-height:1; gap:14px"><svg viewBox="0 0 100 110" width="92" height="101" style="flex:0 0 92px">
            <g stroke="#2A1810" stroke-width="5" stroke-linejoin="round"><rect x="26" y="6" width="56" height="84" rx="4" fill="#F4DDBF" transform="rotate(12 54 48)" /><rect x="14" y="16" width="56" height="84" rx="4" fill="#8C1F22" transform="rotate(-8 42 58)" /></g>
            <rect x="22" y="24" width="40" height="68" rx="2" fill="none" stroke="#F2B33D" stroke-width="3" transform="rotate(-8 42 58)" />
            <path d="M18 104 Q44 96 76 106" fill="none" stroke="#D7263D" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 9" />
          </svg><span>Tedha-medha</span></div>
""" + CHIP_HTML.format(S=S) + """
        </div>
      </div>

"""
    h += script_open(S, DUR, BS)
    h += """
          // push 1.06 to 1.09; the frame tilts to -1.5 deg on "tedha" (40.35) and stays
          const cam = P("cam");
          gsap.set(cam, { transformOrigin: "520px 760px" });
          set0(cam, { scale: 1.06, rotation: 0 });
          tl.to(cam, { scale: 1.09, duration: DUR - 0.01, ease: "sine.inOut" }, 0);
          tl.to(cam, { rotation: -1.5, duration: 0.22, ease: "back.out(2.2)" }, 40.35 - BS);
          // two little nods on "chalega, chalega" (41.56, 42.00)
          const nod = P("nod");
          set0(nod, { y: 0 });
          [41.56, 42.00].forEach((T) => {
            tl.to(nod, { y: 7, duration: 0.09, ease: "power2.out" }, T - BS - 0.04);
            tl.to(nod, { y: 0, duration: 0.2, ease: "sine.out" }, T - BS + 0.05);
          });
          lipflap(tl, [SID + "-m0", SID + "-m1", SID + "-m2", SID + "-m3"], """ + states("13-tedha") + """, 0);

          // "Tedha-medha" lands 40.30, tilted -8 deg; bounces on the boing (41.60)
          const stk = P("stk");
          set0(stk, { autoAlpha: 0, scale: 0.4, rotation: 10, transformOrigin: "50% 50%" });
          tl.to(stk, { autoAlpha: 1, scale: 1, rotation: -8, duration: 0.28, ease: "back.out(1.8)" }, 40.30 - BS);
          tl.to(stk, { rotation: -6, y: -6, duration: 0.9, ease: "sine.inOut" }, 40.30 - BS + 0.28);
          tl.to(stk, { scaleY: 0.86, scaleX: 1.08, duration: 0.07, ease: "power2.out" }, 41.60 - BS);
          tl.to(stk, { scaleY: 1, scaleX: 1, rotation: -9, duration: 0.4, ease: "elastic.out(1.2, 0.4)" }, 41.60 - BS + 0.07);
          tl.to(stk, { rotation: -7, y: 0, duration: DUR - (41.60 - BS) - 0.5, ease: "sine.inOut" }, 41.60 - BS + 0.47);
"""
    h += SCRIPT_CLOSE
    return h

sfx = [
    {"t": 0.643, "name": "pop", "gain": 0.5},
    {"t": 1.943, "name": "boing-small", "gain": 0.4},
]
