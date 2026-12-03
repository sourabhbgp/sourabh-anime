"""S2 and S8 Telugu text (roman Telugu, Sourabh 2026-12-03) for build_te.py.

Word and phrase times are scene times measured on the v2 Telugu beats (Whisper word stamps checked against the
loudness envelope): see words-v2.json, written by words.py. Each word shows 0.1 s before its onset, as in the Hindi.
"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PINK = "#E2457A"


def _sub(h, old, new, what):
    if h.count(old) != 1:
        raise SystemExit(f"text_te: {what}: found {h.count(old)} times")
    return h.replace(old, new)


def _line(h, pat, new, what):
    h2, n = re.subn(pat, lambda m: new, h, count=1)
    if n != 1:
        raise SystemExit(f"text_te: {what}: pattern not found")
    return h2


def _spans(prefix, words):
    return " ".join(f'<span class="w" id="b-s2-{prefix}{i}"' + (f' style="color:{PINK}"' if w.get("pink") else "") + f'>{w["w"]}</span>'
                    for i, w in enumerate(words))


def _times(ws):
    return "[" + ", ".join(f"{max(0.0, w['t'] - 0.1):.2f}" for w in ws) + "]"


def _bars(t0, t1, step, ids, lo, dur, stag):
    return t0, t1


def s2(h, changes, dub):
    W = json.loads((HERE / "s2-words.json").read_text())
    q, oq, fa, r, j = W["q"], W["oq"], W["fa"], W["r"], W["j"]
    # card 1: her first phrase
    old = re.search(r'<div class="qtext"><p><span class="w" id="b-s2-q0">.*?</p></div>', h).group(0)
    h = _sub(h, old, f'<div class="qtext"><p>{_spans("q", q)}</p></div>', "card1")
    changes.append(("b-s2", "card: Birla Mandir jaana hai.", "card: " + " ".join(w["w"] for w in q), "her words, typed on the Telugu voice"))
    h = _line(h, r"\[0\.34, 0\.40, 0\.66, 1\.01\]\.forEach\(\(t, i\) => \{ set0\(P\(\"q\" \+ i\)",
              _times(q) + '.forEach((t, i) => { set0(P("q" + i)', "card1 times")
    # over the shoulder: her second phrase
    old = re.search(r'<div class="qtext"><p><span class="w" id="b-s2-oq0">.*?</p></div>', h).group(0)
    h = _sub(h, old, f'<div class="qtext"><p>{_spans("oq", oq)}</p></div>', "ots card")
    changes.append(("b-s2", "card: Raaste mein mithai ki dukaan batao,", "card: " + " ".join(w["w"] for w in oq), "her words"))
    oqt = [max(W["T_OTS"], w["t"] - 0.1) for w in oq]
    h = _line(h, r"\[T_OTS, 2\.19, 2\.46, 2\.98, 3\.22, 3\.60\]\.forEach",
              "[" + ", ".join(f"{t:.2f}" for t in oqt) + "].forEach", "ots times")
    # her voice bars on the ots card follow her second phrase
    h = _line(h, r"for \(let t = 1\.78; t < 3\.9; t \+= 0\.24\)", f"for (let t = {W['oq_bars'][0]:.2f}; t < {W['oq_bars'][1]:.2f}; t += 0.24)", "ots bars")
    # full-frame: the quote of her third phrase
    h = _sub(h, '<div class="fs-q">...aur paidal kaise jaaun?</div>', f'<div class="fs-q">{W["fsq"]}</div>', "fs-q")
    changes.append(("b-s2", "quote: ...aur paidal kaise jaaun?", "quote: " + W["fsq"], ""))
    # full-frame answer, sentence 1
    old = re.search(r'<p><span class="w" id="b-s2-fa0">.*?</p>', h).group(0)
    h = _sub(h, old, f'<p>{_spans("fa", fa)}</p>', "fs answer")
    changes.append(("b-s2", "answer: Paidal lagbhag 21 minute lagenge.", "answer: " + " ".join(w["w"] for w in fa), "Ask Maps words"))
    h = _line(h, r"\[6\.11, 6\.50, 7\.09, 7\.46, 7\.76\]\.forEach", _times(fa) + ".forEach", "fa times")
    h = _line(h, r"for \(let t = 6\.21; t < 8\.3; t \+= 0\.22\)", f"for (let t = {W['fa_bars'][0]:.2f}; t < {W['fa_bars'][1]:.2f}; t += 0.22)", "fa bars")
    t21 = next(w["t"] for w in fa if w["w"].startswith("21"))
    h = _line(h, r'tl\.to\(P\("fB"\), \{ opacity: 1, y: 0, duration: 0\.3, ease: "power2\.out" \}, 6\.95\)',
              f'tl.to(P("fB"), {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {min(6.95, t21 - 0.24):.2f})', "fB")
    h = _line(h, r'tl\.to\(P\("fchip"\), \{ opacity: 1, y: 0, duration: 0\.3, ease: "power2\.out" \}, 7\.09\)',
              f'tl.to(P("fchip"), {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {t21 - 0.1:.2f})', "fchip")
    # card 2: sentence 2, the place
    old = re.search(r'<div class="rtxt"><p><span class="w" id="b-s2-r0">.*?</p></div>', h).group(0)
    h = _sub(h, old, f'<div class="rtxt"><p>{_spans("r", r)}</p></div>', "card2")
    changes.append(("b-s2", "card: Aapke raaste mein Gole Market padega,", "card: " + " ".join(w["w"] for w in r), "Ask Maps words"))
    h = _line(h, r"\[8\.70, 8\.93, 9\.44, 9\.68, 10\.03, 10\.42\]\.forEach", _times(r) + ".forEach", "r times")
    tplace = next(w["t"] for w in r if w.get("pink"))
    for a, b in (('tl.set(P("spin"), { opacity: 1 }, 9.68)', f'tl.set(P("spin"), {{ opacity: 1 }}, {tplace - 0.1:.2f})'),
                 ('"power2.out" }, 9.68);\n  set0(P("rG")', f'"power2.out" }}, {tplace - 0.1:.2f});\n  set0(P("rG")'),
                 ('duration: 0.3, ease: "power2.out" }, 9.70);', f'duration: 0.3, ease: "power2.out" }}, {tplace - 0.08:.2f});')):
        h = _sub(h, a, b, "place pin " + a[:20])
    for k, (a, b) in enumerate(zip(["8.70", "9.60", "10.30", "11.19"], W["sl"])):
        h = _line(h, r'tl\.to\(P\("sl' + str(k + 1) + r'"\), \{ scaleX: 1, duration: ([0-9.]+), ease: "none" \}, ' + re.escape(a) + r"\)",
                  f'tl.to(P("sl{k + 1}"), {{ scaleX: 1, duration: {b[1]:.2f}, ease: "none" }}, {b[0]:.2f})', f"sl{k + 1}")
    # card 3: sentence 3, the sweet shops
    old = re.search(r'<div class="rtxt" style="top:400px"><p><span class="w" id="b-s2-j0">.*?</p></div>', h).group(0)
    h = _sub(h, old, f'<div class="rtxt" style="top:400px"><p>{_spans("j", j)}</p></div>', "card3")
    changes.append(("b-s2", "card: jahan mithai ki dukaanein hain.", "card: " + " ".join(w["w"] for w in j), "Ask Maps words"))
    h = _line(h, r"\[11\.09, 11\.38, 11\.84, 12\.10, 12\.34\]\.forEach", _times(j) + ".forEach", "j times")
    tsw = next(w["t"] for w in j if w.get("pink")) - 0.1
    h = _sub(h, 'tl.to(P("sh2"), { opacity: 1, duration: 0.2 }, 11.38); tl.to(P("sh3"), { opacity: 1, duration: 0.2 }, 11.50);',
             f'tl.to(P("sh2"), {{ opacity: 1, duration: 0.2 }}, {tsw:.2f}); tl.to(P("sh3"), {{ opacity: 1, duration: 0.2 }}, {tsw + 0.12:.2f});', "sh2")
    h = _sub(h, 'tl.to(P("r2chip"), { opacity: 1, duration: 0.12, ease: "power1.out" }, 11.38);',
             f'tl.to(P("r2chip"), {{ opacity: 1, duration: 0.12, ease: "power1.out" }}, {tsw:.2f});', "r2chip")
    h = _sub(h, 'tl.to(P("r2chip"), { scale: 1.06, duration: 0.1, ease: "sine.out" }, 11.38); tl.to(P("r2chip"), { scale: 1.0, duration: 0.1, ease: "sine.in" }, 11.48);',
             f'tl.to(P("r2chip"), {{ scale: 1.06, duration: 0.1, ease: "sine.out" }}, {tsw:.2f}); tl.to(P("r2chip"), {{ scale: 1.0, duration: 0.1, ease: "sine.in" }}, {tsw + 0.1:.2f});', "r2chip pulse")
    # map labels in plain English (his words) and the route chip
    h = _sub(h, '<div class="lbl" id="b-s2-rG" style="left:430px;top:168px">Gole Market</div>',
             '<div class="lbl" id="b-s2-rG" style="left:430px;top:168px">Lakdikapul</div>', "rG")
    h = _sub(h, '<div class="lbl" id="b-s2-r2G" style="left:470px;top:24px">Gole Market</div>',
             '<div class="lbl" id="b-s2-r2G" style="left:470px;top:24px">Lakdikapul</div>', "r2G")
    changes.append(("b-s2", "map label: Gole Market (two cards)", "map label: Lakdikapul", ""))
    h = _sub(h, '>Mithai ki dukaanein</div>', '>Sweet shops</div>', "r2chip")
    changes.append(("b-s2", "map chip: Mithai ki dukaanein", "map chip: Sweet shops", ""))
    n = h.count(">21 min paidal</div>")
    if n != 2:
        raise SystemExit(f"21 min paidal found {n}")
    h = h.replace(">21 min paidal</div>", ">21 min walk</div>")
    changes.append(("b-s2", "route chip: 21 min paidal (two places)", "route chip: 21 min walk", ""))
    # sticker: two lines, "Ask Maps" in red on the second
    h = _sub(h, '<span>Maps kholo<s>&gt;</s><em>Ask Maps</em><s>&gt;</s><br />bolke poocho</span>',
             '<span>Maps open cheyyandi<s>&gt;</s><br /><em>Ask Maps</em><s>&gt;</s>maatlaadi adagandi</span>', "sticker")
    changes.append(("b-s2", "sticker: Maps kholo > Ask Maps > bolke poocho", "sticker: Maps open cheyyandi > Ask Maps > maatlaadi adagandi", "two lines, 58 px as before"))
    return h


def s8(h, changes, dub):
    W = json.loads((HERE / "s8-times.json").read_text())
    rep = [('<div class="card q" id="s8-q">Aap Sourabh hote<br />toh kya karte?</div>', f'<div class="card q" id="s8-q">{W["q_text"]}</div>',
            "Aap Sourabh hote / toh kya karte?"),
           ('</svg>Comment karo</div>', f'</svg>{W["cm_text"]}</div>', "Comment karo"),
           ('</svg>Us bhai ya behen ko bhejo</div>', f'</svg>{W["sh_text"]}</div>', "Us bhai ya behen ko bhejo"),
           ('<div class="card p2" id="s8-p2">Part 2 jald aa raha hai</div>', f'<div class="card p2" id="s8-p2">{W["p2_text"]}</div>', "Part 2 jald aa raha hai")]
    for a, b, old in rep:
        h = _sub(h, a, b, "s8 " + old)
        changes.append(("s8", "CTA: " + old, "CTA: " + re.sub(r"<br />", " / ", re.sub(r".*</svg>|<div[^>]*>|</div>", "", b)), ""))
    t = W["T"]
    h = _line(h, r"q: 8\.55, cm: 11\.00, sh: 14\.45, p2: 17\.15, fw: 18\.45",
              f"q: {t['q']:.2f}, cm: {t['cm']:.2f}, sh: {t['sh']:.2f}, p2: {t['p2']:.2f}, fw: {t['fw']:.2f}", "s8 T")
    return h
