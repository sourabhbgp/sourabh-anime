"""Measure word start/end times on a DRY voice clip (no reverb, no music).

align(x, sr, words) -> [{"w", "s", "e"}] in seconds from the clip start.
  x: mono float array (the exact clip placed on the timeline), words: the script words of that line.
Method: Whisper (large-v3-turbo, word timestamps, Hindi, the line as prompt) gives rough word boundaries; the
script words are mapped onto Whisper's by character alignment; then every boundary is snapped to the voice
itself (10 ms energy frames): the first start to the first voiced frame, the last end to the last voiced frame,
and inner boundaries into a silent gap if one is within reach, else to the energy dip near Whisper's boundary.
"""
import difflib, tempfile, unicodedata
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

FR = 0.01  # energy frame (s)


def bare(t):
    return "".join(c for c in t.lower() if unicodedata.category(c)[0] not in "PSZ")


def energy_db(x, sr):
    n = int(FR * sr); m = len(x) // n
    return 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-12)


def whisper_words(x, sr, prompt):
    import mlx_whisper
    pad = np.zeros(int(0.3 * 16000))
    y = np.concatenate([pad, resample_poly(x, 1, sr // 16000), pad])
    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        sf.write(f.name, y, 16000)
        r = mlx_whisper.transcribe(f.name, language="hi", word_timestamps=True, initial_prompt=prompt,
                                   condition_on_previous_text=False, path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
    return [{"w": w["word"].strip(), "s": w["start"] - 0.3, "e": w["end"] - 0.3} for s in r["segments"] for w in s.get("words", [])]


def map_words(script, heard):
    """script word -> (s, e) from Whisper's words via character alignment; unmatched words interpolated"""
    if len(heard) == len(script):
        return [(h["s"], h["e"]) for h in heard]
    sc, sidx = "", []
    for i, w in enumerate(script):
        b = bare(w); sc += b; sidx += [i] * len(b)
    hc, ht = "", []
    for h in heard:
        b = bare(h["w"]); hc += b
        ht += list(np.linspace(h["s"], h["e"], len(b) + 1)[:-1]) if b else []
    got = [[] for _ in script]
    for a, b, n in difflib.SequenceMatcher(None, sc, hc, autojunk=False).get_matching_blocks():
        for k in range(n):
            got[sidx[a + k]].append(ht[b + k])
    out = [(min(g), max(g) + 0.06) if g else None for g in got]
    # interpolate the unmatched (e.g. a Latin-script word Whisper wrote in Devanagari)
    t0, t1 = heard[0]["s"], heard[-1]["e"]
    for i, v in enumerate(out):
        if v is None:
            prev = next((out[j][1] for j in range(i - 1, -1, -1) if out[j]), t0)
            nxt = next((out[j][0] for j in range(i + 1, len(out)) if out[j]), t1)
            out[i] = (prev, nxt)
    return out


def align(x, sr, words, prompt=None):
    e = energy_db(x, sr)
    voiced = e > e.max() - 32  # the voice, not the room under it
    # a short faint blip between pauses is a breath or a click, not a word
    segs, k = [], 0
    while k < len(voiced):
        if voiced[k]:
            j = k
            while j < len(voiced) and voiced[j]: j += 1
            segs.append((k, j)); k = j
        else:
            k += 1
    for k, j in segs[1:-1]:  # inner only: the first and last are the line's own onset and release
        if j - k < 8 and e[k:j].max() < e.max() - 20: voiced[k:j] = False
    vi = np.where(voiced)[0]
    on, off = vi[0] * FR, (vi[-1] + 1) * FR
    heard = whisper_words(x, sr, prompt or " ".join(words))
    se = map_words(words, heard) if heard else [(on + (off - on) * k / len(words), on + (off - on) * (k + 1) / len(words)) for k in range(len(words))]
    # silent gaps (>= 50 ms unvoiced) inside the line
    gaps, k = [], vi[0]
    while k < vi[-1]:
        if not voiced[k]:
            j = k
            while j < vi[-1] and not voiced[j]: j += 1
            if j - k >= 5: gaps.append((k * FR, j * FR))
            k = j
        else:
            k += 1
    times = [[s, e_] for s, e_ in se]
    times[0][0] = on; times[-1][1] = off
    used = set()
    for i in range(len(times) - 1):
        b = 0.5 * (times[i][1] + times[i + 1][0])  # Whisper's boundary
        near = [g for g in gaps if g not in used and g[0] - 0.15 <= b <= g[1] + 0.15]
        if near:
            g = min(near, key=lambda g: abs(0.5 * (g[0] + g[1]) - b)); used.add(g)
            times[i][1], times[i + 1][0] = g[0], g[1]
        else:  # no pause between the words: the energy dip within 80 ms
            a, z = int((b - 0.08) / FR), int((b + 0.08) / FR) + 1
            a, z = max(a, vi[0] + 1), min(z, vi[-1])
            c = (a + int(np.argmin(e[a:z]))) * FR if z > a else b
            times[i][1] = times[i + 1][0] = c
    # keep order and a minimum length
    for i in range(len(times)):
        times[i][0] = max(times[i][0], times[i - 1][1] if i else 0)
        times[i][1] = max(times[i][1], times[i][0] + 0.04)
    return [{"w": w, "s": round(s, 3), "e": round(e_, 3)} for w, (s, e_) in zip(words, times)], heard
